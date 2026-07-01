from extensions import db, bcrypt
from datetime import datetime, timezone


class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    # Basic user information
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(15))

    # Authentication
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="trekker")

    # Soft delete / blacklist support
    is_active = db.Column(db.Boolean, default=True, nullable=False)    # True: Active, False: Inactive(Blacklisted) here admin can deactivate user  

    # Timestamps
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    updated_at = db.Column( db.DateTime,default=lambda: datetime.now(timezone.utc),onupdate=lambda: datetime.now(timezone.utc),nullable=False)

    # One user can have multiple bookings
    bookings = db.relationship( "Booking", back_populates="user", lazy="dynamic")

    # Only staff users will have a profile
    staff_profile = db.relationship("StaffProfile", back_populates="user", uselist=False )

    # Hash the password before storing it
    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    # Verify password during login
    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

    # Convert object to dictionary for API responses
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "role": self.role,
            "phone": self.phone,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat(),
        }

    def __repr__(self):
        return f"<User {self.email}>"