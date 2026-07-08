from datetime import timedelta
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


class Config:
    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "trekmate_super_secret_key_2026_appdev2"
    )

    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "trekmate.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # JWT token validity
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)

    # Redis and Celery configuration
    REDIS_URL = "redis://localhost:6379/0"


    # Email configuration (Gmail SMTP)
    MAIL_SERVER = "smtp.gmail.com"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USERNAME = os.environ.get("MAIL_USERNAME", "your_email@gmail.com")
    MAIL_PASSWORD = os.environ.get("MAIL_PASSWORD", "your_app_password")
    MAIL_DEFAULT_SENDER = os.environ.get(
        "MAIL_USERNAME",
        "your_email@gmail.com"
    )

    # Default admin account
    ADMIN_EMAIL = "admin@trekmate.com"
    ADMIN_PASSWORD = "Admin@123"
    ADMIN_NAME = "TrekMate Admin"