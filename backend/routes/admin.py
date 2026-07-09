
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
    if not user or user.role != "admin":
        return None, jsonify({"message": "Admin access required"}), 403
    return user, None, None


@admin_bp.route("/dashboard", methods=["GET"])
@jwt_required()
def get_dashboard():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    # Count records in database for dashboard cards
    total_treks = Trek.query.count()
    total_users = User.query.filter_by(role="trekker").count()
    total_staff = User.query.filter_by(role="staff").count()
    total_bookings = Booking.query.count()

    # Recent 5 bookings
    recent_bookings = Booking.query.order_by(Booking.booking_date.desc()).limit(5).all()

    return jsonify({
        "total_treks": total_treks,
        "total_users": total_users,
        "total_staff": total_staff,
        "total_bookings": total_bookings,
        "recent_bookings": [b.to_dict() for b in recent_bookings],
    }), 200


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

    trek = Trek(
        name=data["name"],
        location=data["location"],
        description=data.get("description"),
        difficulty=data.get("difficulty", "Moderate"),
        duration_days=data["duration_days"],
        price=data.get("price", 0.0),
        total_slots=data.get("total_slots", 20),
        available_slots=data.get("total_slots", 20),
        status="pending",
    )

    db.session.add(trek)
    db.session.commit()

    # Clear all cached trek listings
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)
        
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
    trek.total_slots = data.get("total_slots", trek.total_slots)
    trek.status = data.get("status", trek.status)
    trek.assigned_staff_id = data.get("assigned_staff_id", trek.assigned_staff_id)

    db.session.commit()

    # Clear all cached trek listings
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)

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

    db.session.delete(trek)
    db.session.commit()

    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)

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
    db.session.commit()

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

    return jsonify({"message": "Staff assigned successfully", "trek": trek.to_dict()}), 200

@admin_bp.route("/bookings", methods=["GET"])
@jwt_required()
def get_all_bookings():
    user, error_response, status = admin_required()
    if error_response:
        return error_response, status

    bookings = Booking.query.order_by(Booking.booking_date.desc()).all()
    return jsonify({"bookings": [b.to_dict() for b in bookings]}), 200