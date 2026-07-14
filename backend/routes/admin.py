
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db, redis_client
from models.user import User
from models.trek import Trek
from models.booking import Booking
from models.staff import StaffProfile


admin_bp = Blueprint("admin", __name__)


def admin_required():

    current_user_id = get_jwt_identity()                                    # current user id from jwt token
    user = User.query.get(int(current_user_id))                             # find user in database
    if not user or user.role != "admin" or not user.is_active:
        return None, jsonify({"message": "Admin access required"}), 403
    return user, None, None


@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def get_dashboard():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    import json
    from extensions import redis_client

    cache_key = "admin:dashboard"
    cached_data = redis_client.get(cache_key)
    if cached_data:
        return jsonify(json.loads(cached_data)), 200


    # Count records in database for dashboard cards
    total_treks = Trek.query.count()
    total_users = User.query.filter_by(role="trekker").count()
    total_staff = User.query.filter_by(role="staff").count()
    total_bookings = Booking.query.count()

    # Recent 5 bookings
    recent_bookings = Booking.query.order_by(Booking.booking_date.desc()).limit(5).all()

    response_data ={
        "total_treks": total_treks,
        "total_users": total_users,
        "total_staff": total_staff,
        "total_bookings": total_bookings,
        "recent_bookings": [b.to_dict() for b in recent_bookings],
    }
    # Cache for 5 minutes
    redis_client.setex(cache_key, 300, json.dumps(response_data))

    return jsonify(response_data), 200


@admin_bp.route("/treks", methods=["GET"])
@jwt_required()
def get_all_treks():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    treks = Trek.query.all()
    return jsonify({"treks": [t.to_dict() for t in treks]}), 200           # convert trek objects to dict json


@admin_bp.route("/treks", methods=["POST"])
@jwt_required()
def create_trek():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    data = request.get_json()

    # check if all required fields are present
    if not data.get("name") or not data.get("location") or not data.get("duration_days"):
        return jsonify({"message": "Name, location and duration are required"}), 400


    from datetime import datetime
    start_date = None
    if data.get("start_date"):
        try:
            start_date = datetime.strptime(data["start_date"], "%Y-%m-%d").date()
        except Exception:
            pass

    end_date = None
    if data.get("end_date"):
        try:
            end_date = datetime.strptime(data["end_date"], "%Y-%m-%d").date()
        except Exception:
            pass
    try:
        total_slots = int(data.get("total_slots", 20))
    except (ValueError, TypeError):
        return jsonify({"message": "Total slots must be an integer"}), 400

    if total_slots < 0:
        return jsonify({"message": "Total slots cannot be negative"}), 400


    trek = Trek(
        name=data["name"],
        location=data["location"],
        description=data.get("description"),
        difficulty=data.get("difficulty", "Moderate"),
        duration_days=data["duration_days"],
        price=data.get("price", 0.0),
        total_slots=total_slots,
        available_slots=total_slots,
        start_date=start_date,
        end_date=end_date,
        status="pending",
    )

    db.session.add(trek)
    db.session.commit()

    # Clear all cached trek listings and dashboard stats
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)
    redis_client.delete("admin:dashboard")       
    return jsonify({"message": "Trek created successfully", "trek": trek.to_dict()}), 201


@admin_bp.route("/treks/<int:trek_id>", methods=["PUT"])
@jwt_required()
def update_trek(trek_id):
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404

    data = request.get_json()

    # update only the fields that are present
    trek.name = data.get("name", trek.name)
    trek.location = data.get("location", trek.location)
    trek.description = data.get("description", trek.description)
    trek.difficulty = data.get("difficulty", trek.difficulty)
    trek.duration_days = data.get("duration_days", trek.duration_days)
    trek.price = data.get("price", trek.price)
    trek.status = data.get("status", trek.status)
    trek.assigned_staff_id = data.get("assigned_staff_id", trek.assigned_staff_id)

    old_total_slots = trek.total_slots
    old_available_slots = trek.available_slots
    booked_slots = old_total_slots - old_available_slots

    if "total_slots" in data:
        try:
            new_total_slots = int(data["total_slots"])
        except (ValueError, TypeError):
            return jsonify({"message": "Total slots must be an integer"}), 400

        if new_total_slots < 0:
            return jsonify({"message": "Total slots cannot be negative"}), 400
        if new_total_slots < booked_slots:
            return jsonify({"message": f"Cannot reduce total slots below currently booked slots ({booked_slots})"}), 400
        
        trek.total_slots = new_total_slots
        trek.available_slots = new_total_slots - booked_slots

    if "available_slots" in data:
        try:
            new_available_slots = int(data["available_slots"])
        except (ValueError, TypeError):
            return jsonify({"message": "Available slots must be an integer"}), 400

        if new_available_slots < 0:
            return jsonify({"message": "Available slots cannot be negative"}), 400
        if new_available_slots > trek.total_slots:
            return jsonify({"message": "Available slots cannot exceed total slots"}), 400
        trek.available_slots = new_available_slots

    from datetime import datetime
    if "start_date" in data:
        if data["start_date"]:
            try:
                trek.start_date = datetime.strptime(data["start_date"], "%Y-%m-%d").date()
            except Exception:
                pass
        else:
            trek.start_date = None

    if "end_date" in data:
        if data["end_date"]:
            try:
                trek.end_date = datetime.strptime(data["end_date"], "%Y-%m-%d").date()
            except Exception:
                pass
        else:
            trek.end_date = None


    db.session.commit()

    # Clear all cached trek listings and dashboard stats
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)
    for key in redis_client.scan_iter("trekker:bookings:user_id=*"):        
        redis_client.delete(key)
    redis_client.delete("admin:dashboard")

    return jsonify({"message": "Trek updated successfully", "trek": trek.to_dict()}), 200


@admin_bp.route("/treks/<int:trek_id>", methods=["DELETE"])
@jwt_required()
def delete_trek(trek_id):
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404
    # Prevent deletion if bookings or participants exist
    if trek.bookings.count() > 0:
        return jsonify({"message": "Cannot delete trek because there are active or cancelled bookings associated with it."}), 400

    db.session.delete(trek)
    db.session.commit()

    # Clear all cached trek listings and dashboard stats
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)
    for key in redis_client.scan_iter("trekker:bookings:user_id=*"):        
        redis_client.delete(key)
    redis_client.delete("admin:dashboard")
    return jsonify({"message": "Trek deleted successfully"}), 200


@admin_bp.route("/users", methods=["GET"])
@jwt_required()
def get_all_users():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    users = User.query.filter_by(role="trekker").all()
    return jsonify({"users": [u.to_dict() for u in users]}), 200


@admin_bp.route("/users/<int:user_id>/toggle-active", methods=["PUT"])
@jwt_required()
def toggle_user_active(user_id):
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    target_user = User.query.get(user_id)
    if not target_user:
        return jsonify({"message": "User not found"}), 404

    # Active → Inactive or Inactive → Active
    target_user.is_active = not target_user.is_active
    # If the user is staff, update their staff profile status as well
    if target_user.role == "staff" and target_user.staff_profile:
        target_user.staff_profile.status = "active" if target_user.is_active else "blacklisted"

    db.session.commit()

    # Clear cached dashboard and trekker bookings since active users count or status changed
    for key in redis_client.scan_iter("trekker:bookings:user_id=*"):
        redis_client.delete(key)
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)
    redis_client.delete("admin:dashboard")

    # Status message     
    status_text = "activated" if target_user.is_active else "blacklisted"
    return jsonify({"message": f"User {status_text} successfully", "user": target_user.to_dict()}), 200


@admin_bp.route("/staff", methods=["GET"])
@jwt_required()
def get_all_staff():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    staff_list = StaffProfile.query.all()
    return jsonify({"staff": [s.to_dict() for s in staff_list]}), 200


@admin_bp.route("/staff", methods=["POST"])
@jwt_required()
def create_staff():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    data = request.get_json()

    if not data.get("name") or not data.get("email") or not data.get("password"):
        return jsonify({"message": "Name, email and password are required"}), 400

    
    existing = User.query.filter_by(email=data["email"]).first()
    if existing:
        return jsonify({"message": "Email already registered"}), 409

    # create login account for staff
    new_user = User(
        name=data["name"],
        email=data["email"],
        role="staff",
        phone=data.get("phone"),
        is_active=True,
    )
    new_user.set_password(data["password"])
    db.session.add(new_user)
    db.session.flush()                       # ID generate karne ke liye before creating staff_profile commit se pehle

    # StaffProfile 
    staff_profile = StaffProfile(
        user_id=new_user.id,
        experience=data.get("experience"),
        specialization=data.get("specialization"),
        status="active",
    )
    db.session.add(staff_profile)
    db.session.commit()

        # Invalidate dashboard, open treks, and trekker bookings cache
    from extensions import redis_client
    redis_client.delete("admin:dashboard")
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)
    for key in redis_client.scan_iter("trekker:bookings:user_id=*"):
        redis_client.delete(key)

    return jsonify({"message": "Staff created successfully", "staff": staff_profile.to_dict()}), 201


@admin_bp.route("/treks/<int:trek_id>/assign-staff", methods=["PUT"])
@jwt_required()
def assign_staff_to_trek(trek_id):
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404

    data = request.get_json()

    
    trek.assigned_staff_id = data.get("staff_profile_id")
    db.session.commit()

        # Invalidate dashboard cache
    from extensions import redis_client
    redis_client.delete("admin:dashboard")

    return jsonify({"message": "Staff assigned successfully", "trek": trek.to_dict()}), 200

@admin_bp.route("/bookings", methods=["GET"])
@jwt_required()
def get_all_bookings():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    bookings = Booking.query.order_by(Booking.booking_date.desc()).all()
    return jsonify({"bookings": [b.to_dict() for b in bookings]}), 200


@admin_bp.route("/reports", methods=["GET"])
@jwt_required()
def get_reports_list():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    import os
    cwd = os.getcwd()
    reports_dir = "reports" if (cwd.endswith("backend") or "/backend" in cwd) else "backend/reports"
    os.makedirs(reports_dir, exist_ok=True)
    files = sorted(os.listdir(reports_dir), reverse=True)
    return jsonify({"reports": files}), 200


@admin_bp.route("/reports/latest", methods=["GET"])
@jwt_required()
def get_latest_report():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status
    
    from models.trek import Trek
    from models.booking import Booking
    from models.user import User
    from extensions import db
    import os
    from datetime import datetime, timezone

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
        .metric-label {{ font-size: 14px; color: #6c757d; margin-top: 5px; font-weight: 500; }}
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

    cwd = os.getcwd()
    reports_dir = "reports" if (cwd.endswith("backend") or "/backend" in cwd) else "backend/reports"
    os.makedirs(reports_dir, exist_ok=True)
    report_path = os.path.join(reports_dir, f"monthly_report_{now.strftime('%Y_%m')}.html")
    with open(report_path, "w", encoding="utf-8") as f:
        f.write(html_report)

    # Return HTML directly so they can view it in the browser
    from flask import Response
    return Response(html_report, mimetype="text/html"), 200