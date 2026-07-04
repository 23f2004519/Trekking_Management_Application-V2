import os
from datetime import timedelta
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "trekmate_super_secret_key_2026_appdev2")
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "trekmate.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)
    
    ADMIN_EMAIL = "admin@trekmate.com"
    ADMIN_PASSWORD = "Admin@123"
    ADMIN_NAME = "TrekMate Admin"