from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from extensions import db
from models.user import User

# Auth routes
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()                                          # get data from frontend Data: {name, email, password, phone}

    # check if all required fields are present
    if not data or not data.get("name") or not data.get("email") or not data.get("password"):
        return jsonify({"message": "Name, email and password are required"}), 400

    # check if email already exists
    existing_user = User.query.filter_by(email=data["email"]).first()
    if existing_user:
        return jsonify({"message": "Email already registered"}), 409

    # Create new user : trekker by default
    new_user = User(
        name=data["name"],
        email=data["email"],
        role="trekker",
        phone=data.get("phone"),
    )

    new_user.set_password(data["password"])

    db.session.add(new_user)
    db.session.commit()

    return jsonify({"message": "Account created successfully", "user": new_user.to_dict()}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    # get login details
    data = request.get_json()

    if not data or not data.get("email") or not data.get("password"):
        return jsonify({"message": "Email and password are required"}), 400

    # find user using email
    user = User.query.filter_by(email=data["email"]).first()

    # check email and password
    if not user or not user.check_password(data["password"]):
        return jsonify({"message": "Invalid email or password"}), 401

    # check if user is active
    if not user.is_active:
        return jsonify({"message": "Your account has been deactivated"}), 403

    # create access token
    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "user": user.to_dict()
    }), 200


@auth_bp.route("/me", methods=["GET"])
@jwt_required()
def get_current_user():
    # get user id from jwt token
    current_user_id = get_jwt_identity()

    # find current userhn
    user = User.query.get(int(current_user_id))

    if not user:
        return jsonify({"message": "User not found"}), 404
    if not user.is_active:
        return jsonify({"message": "Your account has been deactivated"}), 403

    return jsonify({"user": user.to_dict()}), 200