from flask import Flask
from config import Config
from extensions import db, bcrypt, jwt, cors
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.staff import staff_bp
from routes.trekker import trekker_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)                               # loads all application configurations from config.py

    # initialize flask extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})   # allow frontend to access backend API

    # Import all models so SQLAlchemy can detect them
    with app.app_context():
        from models import User, StaffProfile, Trek, Booking

    # Register authentication routes
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(staff_bp, url_prefix="/api/staff")
    app.register_blueprint(trekker_bp, url_prefix="/api/trekker")

    # for checking 
    @app.route("/api/health")
    def health_check():
        return {"status": "ok", "message": "TrekMate API is running!"}, 200

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)