from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models.user import User
from models.trek import Trek
from models.booking import Booking
from models.staff import StaffProfile

staff_bp = Blueprint("staff", __name__)


# Get current logged-in staff profile
def get_staff_profile():
    current_user_id = get_jwt_identity()

    user = User.query.get(int(current_user_id))

    # Only staff members are allowed and must be active
    if not user or user.role != "staff" or not user.is_active:
        return None, None

    # Fetch staff profile linked with current user
    staff = StaffProfile.query.filter_by(user_id=user.id).first()

    return user, staff


@staff_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def get_dashboard():

    user, staff = get_staff_profile()

    if not staff:
        return jsonify({"message": "Staff access required"}), 403

    # Fetch only the treks assigned to this staff
    assigned_treks = Trek.query.filter_by(assigned_staff_id=staff.id).all()

    # Count total booked participants from assigned treks
    total_participants = 0
    for trek in assigned_treks:
        total_participants += db.session.query(db.func.sum(Booking.num_people)).filter(
            Booking.trek_id == trek.id,
            Booking.booking_status == "booked"
        ).scalar() or 0

    # Find currently open treks
    ongoing_treks = [
        t for t in assigned_treks
        if t.status == "open"
    ]

    return jsonify({
        "staff_name": user.name,
        "assigned_treks_count": len(assigned_treks),
        "total_participants": total_participants,
        "ongoing_treks_count": len(ongoing_treks),
        "assigned_treks": [t.to_dict() for t in assigned_treks],
    }), 200


@staff_bp.route("/treks/<int:trek_id>", methods=["GET"])
@jwt_required()
def get_trek_details(trek_id):

    user, staff = get_staff_profile()

    if not staff:
        return jsonify({"message": "Staff access required"}), 403

    trek = Trek.query.get(trek_id)

    if not trek:
        return jsonify({"message": "Trek not found"}), 404

    # Staff can view only the trek assigned to them
    if trek.assigned_staff_id != staff.id:
        return jsonify({"message": "You are not assigned to this trek"}), 403

    # Get all booked participants for this trek
    participants = trek.bookings.filter_by(
        booking_status="booked"
    ).all()

    return jsonify({
        "trek": trek.to_dict(),
        "participants": [b.to_dict() for b in participants],
    }), 200


@staff_bp.route("/treks/<int:trek_id>", methods=["PUT"])
@jwt_required()
def update_trek(trek_id):

    user, staff = get_staff_profile()

    if not staff:
        return jsonify({"message": "Staff access required"}), 403

    trek = Trek.query.get(trek_id)

    if not trek:
        return jsonify({"message": "Trek not found"}), 404

    # Prevent staff from updating someone else's trek
    if trek.assigned_staff_id != staff.id:
        return jsonify({"message": "You are not assigned to this trek"}), 403

    data = request.get_json()

    # Staff is allowed to update only trek status and available slots
    if "status" in data:
        trek.status = data["status"]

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

    db.session.commit()


        # Clear all cached trek listings, dashboard statistics, and bookings
    from extensions import redis_client
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)
    for key in redis_client.scan_iter("trekker:bookings:user_id=*"):        
        redis_client.delete(key)
    redis_client.delete("admin:dashboard")


    return jsonify({
        "message": "Trek updated successfully",
        "trek": trek.to_dict()
    }), 200


@staff_bp.route("/profile", methods=["PUT"])
@jwt_required()
def update_profile():
    user, staff = get_staff_profile()
    if not staff:
        return jsonify({"message": "Staff access required"}), 403

    data = request.get_json()
    if not data:
        return jsonify({"message": "Invalid data"}), 400

    if "name" in data:
        user.name = data["name"]
    if "phone" in data:
        user.phone = data["phone"]

    db.session.commit()

    return jsonify({
        "message": "Profile updated successfully",
        "user": user.to_dict()
    }), 200