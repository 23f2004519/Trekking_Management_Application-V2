from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from extensions import db
from models.user import User
from models.trek import Trek
from models.booking import Booking

trekker_bp = Blueprint("trekker", __name__)


def get_trekker():
    """Fetch current logged-in trekker"""
    current_user_id = get_jwt_identity()
    user = User.query.get(int(current_user_id))
    if not user or user.role != "trekker" or not user.is_active:
        return None
    return user


@trekker_bp.route("/treks", methods=["GET"])
@jwt_required()
def get_available_treks():
    import json
    from extensions import redis_client

    search = request.args.get("search", "")
    difficulty = request.args.get("difficulty", "")
    location = request.args.get("location", "")

    # Create a unique cache key based on search and filter values  // alag alag filterrs ke liye alag chache entries rhege
    cache_key = (
        f"treks:open:search={search}:difficulty={difficulty}:location={location}"
    )

    # Check whether data is already available in Redis
    cached_data = redis_client.get(cache_key)
    if cached_data:
        # Cache Hit -return cached data without querying the database
        return jsonify({
            "treks": json.loads(cached_data),
            "source": "cache"
        }), 200

    # Cache not found, fetch data from the database
    query = Trek.query.filter_by(status="open")

    if search:
        query = query.filter(
            Trek.name.ilike(f"%{search}%") |
            Trek.location.ilike(f"%{search}%")
        )

    if difficulty:
        query = query.filter_by(difficulty=difficulty)

    if location:
        query = query.filter(
            Trek.location.ilike(f"%{location}%")
        )

    treks = query.all()
    treks_data = [trek.to_dict() for trek in treks]

    # Store the response in Redis for 5 minutes
    redis_client.setex(
        cache_key,
        300,   # 5 minutes 
        json.dumps(treks_data)
    )

    return jsonify({
        "treks": treks_data,
        "source": "database"
    }), 200

@trekker_bp.route("/bookings", methods=["GET"])
@jwt_required()
def get_my_bookings():
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403
    

    import json
    from extensions import redis_client

    cache_key = f"trekker:bookings:user_id={user.id}"
    cached_data = redis_client.get(cache_key)
    if cached_data:
        return jsonify({
            "bookings": json.loads(cached_data),
            "source": "cache"
        }), 200


    bookings = Booking.query.filter_by(user_id=user.id).order_by(
        Booking.booking_date.desc()
    ).all()

    bookings_data = [b.to_dict() for b in bookings]

    # Cache user bookings for 5 minutes
    redis_client.setex(cache_key, 300, json.dumps(bookings_data))

    return jsonify({"bookings": bookings_data, "source": "database"}), 200


@trekker_bp.route("/bookings", methods=["POST"])
@jwt_required()
def book_trek():
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403

    data = request.get_json()
    trek_id = data.get("trek_id")
    num_people_val = data.get("num_people", 1)

    try:
        num_people = int(num_people_val)
    except (ValueError, TypeError):
        return jsonify({"message": "Number of people must be an integer"}), 400

    if num_people <= 0:
        return jsonify({"message": "Number of people must be at least 1"}), 400

    if not trek_id:
        return jsonify({"message": "Trek ID is required"}), 400

    trek = Trek.query.get(trek_id)
    if not trek:
        return jsonify({"message": "Trek not found"}), 404
    
    if trek.status != "open":
        return jsonify({"message": "This trek is not open for booking"}), 400
   
    existing_booking = Booking.query.filter_by(
        user_id=user.id, trek_id=trek_id
    ).first()
    if existing_booking:
        if existing_booking.booking_status == "booked":        
            return jsonify({"message": "You have already booked this trek"}), 409

        
        # If cancelled, allow re-activation
        if trek.available_slots < num_people:
            return jsonify({"message": "Not enough slots available"}), 400

        existing_booking.booking_status = "booked"
        existing_booking.num_people = num_people
        existing_booking.total_amount = trek.price * num_people
        
        # Reduce available slots after successful booking
        trek.available_slots -= num_people
        db.session.commit()

        # Cache Invalidation on booking change
        from extensions import redis_client
        redis_client.delete(f"trekker:bookings:user_id={user.id}")
        redis_client.delete("admin:dashboard")
        for key in redis_client.scan_iter("treks:open:*"):
            redis_client.delete(key)

        return jsonify({"message": "Trek booked successfully!", "booking": existing_booking.to_dict()}), 201

    if trek.available_slots < num_people:
        return jsonify({"message": "Not enough slots available"}), 400


    total_amount = trek.price * num_people

    booking = Booking(
        user_id=user.id,
        trek_id=trek_id,
        num_people=num_people,
        total_amount=total_amount,
        booking_status="booked",
        payment_status="pending",
    )

    # Reduce available slots after successful booking
    trek.available_slots -= num_people

    db.session.add(booking)
    db.session.commit()

    # Cache Invalidation on booking change
    from extensions import redis_client
    redis_client.delete(f"trekker:bookings:user_id={user.id}")
    redis_client.delete("admin:dashboard")
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)


    return jsonify({"message": "Trek booked successfully!", "booking": booking.to_dict()}), 201


@trekker_bp.route("/bookings/<int:booking_id>/cancel", methods=["PUT"])
@jwt_required()
def cancel_booking(booking_id):
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403

    booking = Booking.query.filter_by(id=booking_id, user_id=user.id).first()
    if not booking:
        return jsonify({"message": "Booking not found"}), 404

    if booking.booking_status == "cancelled":
        return jsonify({"message": "Booking is already cancelled"}), 400

    # Increase available slots safely without exceeding total slots
    booking.booking_status = "cancelled"
    new_slots = booking.trek.available_slots + booking.num_people
    if new_slots > booking.trek.total_slots:
        booking.trek.available_slots = booking.trek.total_slots
    else:
        booking.trek.available_slots = new_slots

    db.session.commit()

    # Cache Invalidation on booking change
    from extensions import redis_client
    redis_client.delete(f"trekker:bookings:user_id={user.id}")
    redis_client.delete("admin:dashboard")
    for key in redis_client.scan_iter("treks:open:*"):
        redis_client.delete(key)


    return jsonify({"message": "Booking cancelled successfully"}), 200


@trekker_bp.route("/profile", methods=["GET"])
@jwt_required()
def get_profile():
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403
    return jsonify({"user": user.to_dict()}), 200


@trekker_bp.route("/profile", methods=["PUT"])
@jwt_required()
def update_profile():
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403

    data = request.get_json()

    # Update user profile
    if data.get("name"):
        user.name = data["name"]
    if data.get("phone"):
        user.phone = data["phone"]

    db.session.commit()
    # Clear cached dashboard and bookings to reflect profile changes
    from extensions import redis_client
    redis_client.delete("admin:dashboard")
    for key in redis_client.scan_iter("trekker:bookings:user_id=*"):
        redis_client.delete(key)

    return jsonify({"message": "Profile updated successfully", "user": user.to_dict()}), 200

@trekker_bp.route("/export-csv", methods=["POST"])
@jwt_required()
def export_csv():
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403

    # celery_worker se celery object lo — wahan properly initialized hai
    from celery_worker import celery as celery_app

    task = celery_app.send_task("tasks.export_booking_csv", args=[user.id])

    return jsonify({
        "message": "CSV export started! You will receive an email shortly.",
        "task_id": task.id
    }), 202

@trekker_bp.route("/export-status", methods=["GET"])
@jwt_required()
def export_status():
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403

    import os
    cwd = os.getcwd()
    exports_dir = "exports" if (cwd.endswith("backend") or "/backend" in cwd) else "backend/exports"
    file_path = os.path.join(exports_dir, f"booking_history_{user.id}.csv")
    if os.path.exists(file_path):
        return jsonify({"status": "ready"}), 200
    return jsonify({"status": "pending"}), 200


@trekker_bp.route("/download-csv", methods=["GET"])
@jwt_required()
def download_csv():
    user = get_trekker()
    if not user:
        return jsonify({"message": "Trekker access required"}), 403

    import os
    from flask import send_file
    cwd = os.getcwd()
    exports_dir = "exports" if (cwd.endswith("backend") or "/backend" in cwd) else "backend/exports"
    file_path = os.path.join(exports_dir, f"booking_history_{user.id}.csv")
    if os.path.exists(file_path):
        return send_file(
            os.path.abspath(file_path),
            mimetype="text/csv",
            as_attachment=True,
            download_name="booking_history.csv"
        )
    return jsonify({"message": "CSV file not ready or not found"}), 404