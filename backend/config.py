import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "trekmate-secret-key")
    
    SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "trekmate.db")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    JWT_ACCESS_TOKEN_EXPIRES_HOURS = 24
    
    ADMIN_EMAIL = "admin@trekmate.com"
    ADMIN_PASSWORD = "Admin@123"
    ADMIN_NAME = "TrekMate Admin"