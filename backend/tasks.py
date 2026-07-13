from datetime import datetime, timezone, timedelta
import os

# Helper for robust paths
def get_path(sub_path):
    cwd = os.getcwd()
    if cwd.endswith("backend") or "/backend" in cwd:
        if sub_path.startswith("backend/"):
            return sub_path[len("backend/"):]
        return sub_path
    else:
        if not sub_path.startswith("backend/"):
            return os.path.join("backend", sub_path)
        return sub_path

# Helper to ensure Flask app context is pushed if executing manually/directly
def ensure_app_context():
    from flask import has_app_context
    if not has_app_context():
        from app import create_app
        _app = create_app()
        ctx = _app.app_context()
        ctx.push()
        return ctx
    return None

def log_fallback(message):
    os.makedirs(get_path("backend/logs"), exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(os.path.join(get_path("backend/logs"), "task_fallback.log"), "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {message}\n")


# 1. Daily Reminders Task
def send_daily_reminders():
    """
    Send reminder emails to users whose trek starts the next day.
    Celery Beat isse har roz subah 8 baje automatically chal jayega 
    """
    ctx = ensure_app_context()
    try:
        import requests
        from models.booking import Booking
        from models.trek import Trek
        
        GCHAT_WEBHOOK_URL = "https://chat.googleapis.com/v1/spaces/AAQATgk-JkM/messages?key=AIzaSyDdI0hCZtE6vySjMm-WEfRq3CPzqKqqsHI&token=NHauczvqkOFXc8LwJRsSyrK7PWxIcaAxswRMmU6bXEM"

        tomorrow = (datetime.now(timezone.utc) + timedelta(days=1)).date()

        # find upcoming treks which starts tomorrow
        upcoming_treks = Trek.query.filter_by(status="open").all()
        reminders_sent = 0

        for trek in upcoming_treks:
            if trek.start_date == tomorrow:
                # find all users who have booked this trek and send them an email
                bookings = trek.bookings.filter_by(booking_status="booked").all()
                for booking in bookings:
                    message = {
                        "text": f"Trek Reminder! Dear {booking.user.name}, your trek '{trek.name}' starts tomorrow! Location: {trek.location}. Have a great trek! - TrekMate"
                    }
                    try:
                        requests.post(GCHAT_WEBHOOK_URL, json=message)
                        reminders_sent += 1
                    except Exception as e:
                        print(f"Failed to send reminder: {e}")

        # Test message bhi bhejo — confirm karne ke liye
        test_message = {
            "text": f"TrekMate Daily Reminder Job ran successfully! {reminders_sent} reminders sent."
        }
        try:
            requests.post(GCHAT_WEBHOOK_URL, json=test_message)
        except Exception:
            pass
        return f"Reminders sent: {reminders_sent}"
    finally:
        if ctx:
            ctx.pop()


# 2. Monthly Report Task
def send_monthly_report():
    """
    Send monthly activity report to admin 
    this task will run on the 1st day of every month
    """
    ctx = ensure_app_context()
    try:
        from models.trek import Trek
        from models.booking import Booking
        from models.user import User
        from extensions import mail, db
        from flask_mail import Message
        from config import Config

        now = datetime.now(timezone.utc)

        # collect overall app stats
        total_bookings = Booking.query.count()
        total_treks = Trek.query.count()
        completed_treks = Trek.query.filter_by(status="completed").count()
        total_users = User.query.filter_by(role="trekker").count()

        total_participants = db.session.query(db.func.sum(Booking.num_people)).filter(
            Booking.booking_status.in_(["booked", "completed"])
        ).scalar() or 0

        booked_count = Booking.query.filter_by(booking_status="booked").count()
        completed_count = Booking.query.filter_by(booking_status="completed").count()
        cancelled_count = Booking.query.filter_by(booking_status="cancelled").count()

        # popular treks based on booking count 
        all_treks = Trek.query.all()
        sorted_treks = sorted(all_treks, key=lambda t: t.bookings.count(), reverse=True)

        popular_treks_html = ""
        for trek in sorted_treks:
            b_count = trek.bookings.count()
            p_count = db.session.query(db.func.sum(Booking.num_people)).filter(
                Booking.trek_id == trek.id,
                Booking.booking_status.in_(["booked", "completed"])
            ).scalar() or 0
            popular_treks_html += f"""
            <tr>
                <td>{trek.name}</td>
                <td>{trek.location}</td>
                <td>{trek.status}</td>
                <td>{b_count}</td>
                <td>{p_count}</td>
            </tr>
            """

        html_report = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>TrekMate Monthly Activity Report</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; color: #333; margin: 40px; background-color: #f8f9fa; }}
        .container {{ background: #ffffff; padding: 30px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); border: 1px solid #e9ecef; }}
        h1 {{ color: #198754; border-bottom: 2px solid #198754; padding-bottom: 10px; margin-top: 0; }}
        h2 {{ color: #495057; margin-top: 30px; border-bottom: 1px solid #dee2e6; padding-bottom: 5px; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 15px; margin-bottom: 30px; }}
        th, td {{ border: 1px solid #dee2e6; padding: 12px; text-align: left; }}
        th {{ background-color: #f1f3f5; font-weight: bold; color: #495057; }}
        .metric-cards {{ display: flex; justify-content: space-between; margin-bottom: 20px; flex-wrap: wrap; gap: 15px; }}
        .metric-card {{ flex: 1; min-width: 200px; background: #f8f9fa; border: 1px solid #dee2e6; padding: 20px; border-radius: 6px; text-align: center; }}
        .metric-value {{ font-size: 28px; font-weight: bold; color: #198754; margin-top: 5px; }}
        .metric-label {{ font-size: 14px; color: #6c757d; margin-top: 5px; text-uppercase: true; font-weight: 500; }}
        .footer {{ font-size: 12px; color: #6c757d; margin-top: 50px; text-align: center; border-top: 1px solid #dee2e6; padding-top: 15px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>TrekMate Monthly Activity Report</h1>
        <p><strong>Generated on:</strong> {now.strftime('%d %B %Y, %I:%M %p UTC')}</p>
        
        <h2>Overall Summary</h2>
        <div class="metric-cards">
            <div class="metric-card">
                <div class="metric-value">{total_treks}</div>
                <div class="metric-label">Total Treks ({completed_treks} Completed)</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{total_participants}</div>
                <div class="metric-label">Total Participants</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{total_bookings}</div>
                <div class="metric-label">Total Bookings</div>
            </div>
            <div class="metric-card">
                <div class="metric-value">{booked_count}</div>
                <div class="metric-label">Active Bookings</div>
            </div>
        </div>
        
        <h2>Booking Statistics</h2>
        <table>
            <thead>
                <tr>
                    <th>Booking Status</th>
                    <th>Count</th>
                </tr>
            </thead>
            <tbody>
                <tr>
                    <td>Booked (Active)</td>
                    <td>{booked_count}</td>
                </tr>
                <tr>
                    <td>Completed</td>
                    <td>{completed_count}</td>
                </tr>
                <tr>
                    <td>Cancelled</td>
                    <td>{cancelled_count}</td>
                </tr>
                <tr style="font-weight: bold; background-color: #f1f3f5;">
                    <td>Total Bookings (All-time)</td>
                    <td>{total_bookings}</td>
                </tr>
            </tbody>
        </table>
        
        <h2>Trek Popularity</h2>
        <table>
            <thead>
                <tr>
                    <th>Trek Name</th>
                    <th>Location</th>
                    <th>Status</th>
                    <th>Total Bookings</th>
                    <th>Total Participants</th>
                </tr>
            </thead>
            <tbody>
                {popular_treks_html}
            </tbody>
        </table>
        
        <div class="footer">
            This is an automated monthly report from the TrekMate Platform.
        </div>
    </div>
</body>
</html>
"""

        # ALWAYS save the report inside backend/reports/
        os.makedirs(get_path("backend/reports"), exist_ok=True)
        report_path = os.path.join(get_path("backend/reports"), f"monthly_report_{now.strftime('%Y_%m')}.html")
        with open(report_path, "w", encoding="utf-8") as f:
            f.write(html_report)

        try:
            msg = Message(
                subject=f"TrekMate Monthly Report — {now.strftime('%B %Y')}",
                recipients=[Config.ADMIN_EMAIL],
                html=html_report,
            )
            mail.send(msg)
            return "Monthly report sent successfully"
        except Exception as e:
            # SMTP failed, save in backend/logs/
            os.makedirs(get_path("backend/logs"), exist_ok=True)
            fallback_report_path = os.path.join(get_path("backend/logs"), f"monthly_report_{now.strftime('%Y_%m')}.html")
            with open(fallback_report_path, "w", encoding="utf-8") as f:
                f.write(html_report)
            log_fallback(f"send_monthly_report failed to send email: {e}. Saved report to {fallback_report_path}")
            return f"SMTP failed. Monthly report saved as fallback inside backend/logs/: {e}"
    finally:
        if ctx:
            ctx.pop()


# 3. CSV Export Task
def export_booking_csv(user_id):
    """
    Export the user's booking history as a CSV file
    and send it by email.
    """
    ctx = ensure_app_context()
    try:
        import csv
        import io
        from models.booking import Booking
        from models.user import User
        from extensions import mail
        from flask_mail import Message

        user = User.query.get(user_id)
        if not user:
            return "User not found"

        bookings = Booking.query.filter_by(user_id=user_id).all()

        # Create CSV content in memory
        output = io.StringIO()
        writer = csv.writer(output)

        # write csv header
        writer.writerow(["User ID", "Booking ID", "Trek Name", "Location", "People", "Amount", "Booking Date", "Status"])

        # write booking records
        for booking in bookings:
            writer.writerow([
                booking.user_id,
                booking.id,
                booking.trek.name if booking.trek else "",
                booking.trek.location if booking.trek else "",
                booking.num_people,
                booking.total_amount,
                booking.booking_date.strftime("%Y-%m-%d"),
                booking.booking_status,
            ])

        csv_content = output.getvalue()

        # ALWAYS save the generated CSV inside backend/exports/
        os.makedirs(get_path("backend/exports"), exist_ok=True)
        csv_export_path = os.path.join(get_path("backend/exports"), f"booking_history_{user_id}.csv")
        with open(csv_export_path, "w", newline="", encoding="utf-8") as f:
            f.write(csv_content)

        # Send CSV by email
        try:
            msg = Message(
                subject="TrekMate — Your Booking History Export",
                recipients=[user.email],
                body="Please find your booking history CSV attached.",
            )
            msg.attach(
                filename="booking_history.csv",
                content_type="text/csv",
                data=csv_content,
            )
            mail.send(msg)
            return f"CSV exported and sent to {user.email}"
        except Exception as e:
            # SMTP failed, save in backend/logs/
            os.makedirs(get_path("backend/logs"), exist_ok=True)
            fallback_csv_path = os.path.join(get_path("backend/logs"), f"booking_history_{user_id}.csv")
            with open(fallback_csv_path, "w", newline="", encoding="utf-8") as f:
                f.write(csv_content)
            log_fallback(f"export_booking_csv failed to send email to {user.email}: {e}. Saved CSV to {fallback_csv_path} and {csv_export_path}")
            return f"SMTP failed. CSV saved as fallback: {e}"
    finally:
        if ctx:
            ctx.pop()


# Task Registration Interface for Flask initialization flow
def register_tasks(celery, app):
    """
    Register all Celery background tasks for the application.
    Tasks run inside the Flask application context.
    """
    global send_daily_reminders, send_monthly_report, export_booking_csv

    send_daily_reminders = celery.task(name="tasks.send_daily_reminders")(send_daily_reminders)
    send_monthly_report = celery.task(name="tasks.send_monthly_report")(send_monthly_report)
    export_booking_csv = celery.task(name="tasks.export_booking_csv")(export_booking_csv)

    return send_daily_reminders, send_monthly_report, export_booking_csv
