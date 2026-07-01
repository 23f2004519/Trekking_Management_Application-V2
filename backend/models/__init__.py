"""
Import all database models here so SQLAlchemy 
can detect and create the corresponding tables.
"""
from models.user import User
from models.staff import StaffProfile
from models.trek import Trek
from models.booking import Booking