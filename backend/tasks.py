from datetime import datetime, timezone, timedelta


def register_tasks(celery, app):
    """
    Register all Celery background tasks for the application.
    Tasks run inside the Flask application context.
    """

    @celery.task(name="tasks.send_daily_reminders")
    def send_daily_reminders():
        """
        Send reminder emails to users whose trek starts the next day.
        Celery Beat isse har roz subah 8 baje automatically chal jayega 
        """
        import requests
        from models.booking import Booking
        from models.trek import Trek
        from datetime import datetime, timezone, timedelta
        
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
        requests.post(GCHAT_WEBHOOK_URL, json=test_message)
        return f"Reminders sent: {reminders_sent}"

    @celery.task(name="tasks.send_monthly_report")
    def send_monthly_report():
        """
        Send monthly activity report to admin 
        this task will run on the 1st day of every month
        """
        from models.trek import Trek
        from models.booking import Booking
        from models.user import User
        from extensions import mail
        from flask_mail import Message
        from config import Config

        now = datetime.now(timezone.utc)
        last_month = now.month - 1 if now.month > 1 else 12
        last_month_year = now.year if now.month > 1 else now.year - 1

        # collect overall app stats
        total_bookings = Booking.query.count()
        total_treks = Trek.query.count()
        total_users = User.query.filter_by(role="trekker").count()

        # popular treks based on booking count 
        popular_treks = Trek.query.all()
        popular_treks_html = ""
        for trek in popular_treks:
            booking_count = trek.bookings.count()
            popular_treks_html += f"<tr><td>{trek.name}</td><td>{trek.location}</td><td>{booking_count}</td></tr>"

        html_report = f"""
        <html>
        <body>
            <h1>TrekMate Monthly Activity Report</h1>
            <p>Generated on: {now.strftime('%d %B %Y')}</p>
            <hr>
            <h2>Summary</h2>
            <table border="1" cellpadding="8">
                <tr><th>Metric</th><th>Value</th></tr>
                <tr><td>Total Treks</td><td>{total_treks}</td></tr>
                <tr><td>Total Users</td><td>{total_users}</td></tr>
                <tr><td>Total Bookings</td><td>{total_bookings}</td></tr>
            </table>
            <h2>Trek Popularity</h2>
            <table border="1" cellpadding="8">
                <tr><th>Trek Name</th><th>Location</th><th>Total Bookings</th></tr>
                {popular_treks_html}
            </table>
            <p>This is an automated report from TrekMate.</p>
        </body>
        </html>
        """

        try:
            msg = Message(
                subject=f"TrekMate Monthly Report — {now.strftime('%B %Y')}",
                recipients=[Config.ADMIN_EMAIL],
                html=html_report,
            )
            mail.send(msg)
            return "Monthly report sent successfully"
        except Exception as e:
            return f"Failed to send report: {e}"

    @celery.task(name="tasks.export_booking_csv")
    def export_booking_csv(user_id):
        """
        Export the user's booking history as a CSV file
        and send it by email.
        """
    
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

        # # Create CSV content in memory
        output = io.StringIO()
        writer = csv.writer(output)

        # write csv header
        writer.writerow(["Booking ID", "Trek Name", "Location", "People", "Amount", "Booking Date", "Status"])

        # write booking records
        for booking in bookings:
            writer.writerow([
                booking.id,
                booking.trek.name if booking.trek else "",
                booking.trek.location if booking.trek else "",
                booking.num_people,
                booking.total_amount,
                booking.booking_date.strftime("%Y-%m-%d"),
                booking.booking_status,
            ])

        csv_content = output.getvalue()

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
            return f"Failed to send CSV: {e}"

    return send_daily_reminders, send_monthly_report, export_booking_csv