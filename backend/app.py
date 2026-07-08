from flask import Flask
from config import Config
from extensions import db, bcrypt, jwt, cors, mail
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.staff import staff_bp
from routes.trekker import trekker_bp
from celery_config import make_celery

# Global Celery instance
celery = None


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Initialize Flask extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})
    mail.init_app(app)

    # Import models so SQLAlchemy can register them
    with app.app_context():
        from models import User, StaffProfile, Trek, Booking

    # Register application routes
    app.register_blueprint(auth_bp, url_prefix="/api/auth")
    app.register_blueprint(admin_bp, url_prefix="/api/admin")
    app.register_blueprint(staff_bp, url_prefix="/api/staff")
    app.register_blueprint(trekker_bp, url_prefix="/api/trekker")

    # Create Celery application
    global celery
    celery = make_celery(app)

    # Register Celery tasks
    from tasks import register_tasks
    register_tasks(celery, app)

    # Health check endpoint
    @app.route("/api/health")
    def health_check():
        return {
            "status": "ok",
            "message": "TrekMate API is running!"
        }, 200

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)