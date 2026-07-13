from extensions import db
from datetime import datetime, timezone


class StaffProfile(db.Model):
    __tablename__ = "staff_profiles"

    id = db.Column(db.Integer, primary_key=True)

    # Link this profile to one user
    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False,
        unique=True
    )

    # Staff details
    experience = db.Column(db.String(100))
    specialization = db.Column(db.String(200))
    status = db.Column(db.String(20), default="active", nullable=False)

    # Timestamp
    created_at = db.Column( db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False )

    # Relationships
    user = db.relationship("User", back_populates="staff_profile" )

    # One staff can manage multiple treks
    assigned_treks = db.relationship( "Trek", back_populates="assigned_staff", lazy="dynamic")

    # Convert object into dictionary for API responses
    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "name": self.user.name if self.user else None,
            "email": self.user.email if self.user else None,
            "phone": self.user.phone if self.user else None,
            "experience": self.experience,
            "specialization": self.specialization,
            "status": "active" if (self.user.is_active if self.user else True) else "blacklisted",
        }

    def __repr__(self):
        return f"<StaffProfile {self.user_id}>"