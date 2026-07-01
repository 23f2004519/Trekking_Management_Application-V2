from datetime import datetime, timezone

from extensions import db


class Trek(db.Model):
    __tablename__ = "treks"

    id = db.Column(db.Integer, primary_key=True)

    # Basic trek details
    name = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)

    difficulty = db.Column( db.String(20), nullable=False, default="Moderate" )   # "Easy", "Moderate", "Difficult"

    duration_days = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False, default=0.0)

    start_date = db.Column(db.Date)
    end_date = db.Column(db.Date)

    total_slots = db.Column( db.Integer, nullable=False, default=20 )
    available_slots = db.Column( db.Integer, nullable=False, default=20 )

    # Trek image path/URL
    image_url = db.Column(db.String(500))

    # Current trek status
    status = db.Column(db.String(20),nullable=False,default="pending")  # "pending", "approved" "open", "closed", "completed"

    created_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    updated_at = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
        nullable=False
    )

    # Staff assignment
    assigned_staff_id = db.Column( db.Integer, db.ForeignKey("staff_profiles.id") )

    assigned_staff = db.relationship( "StaffProfile",back_populates="assigned_treks")

    # One trek can have multiple bookings
    bookings = db.relationship( "Booking", back_populates="trek", lazy="dynamic" )  # lazy="dynamic" => lazy loading 

    # Business rule:
    # Trek can be booked only if it is open and seats are available.
    @property
    def is_bookable(self):
        return self.status == "open" and self.available_slots > 0

    # Convert object into dictionary for API responses
    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "location": self.location,
            "description": self.description,
            "difficulty": self.difficulty,
            "duration_days": self.duration_days,
            "price": self.price,
            "start_date": self.start_date.isoformat() if self.start_date else None,
            "end_date": self.end_date.isoformat() if self.end_date else None,
            "total_slots": self.total_slots,
            "available_slots": self.available_slots,
            "image_url": self.image_url,
            "status": self.status,
            "assigned_staff_id": self.assigned_staff_id,
            "assigned_staff_name": self.assigned_staff.user.name if self.assigned_staff else None,
            "is_bookable": self.is_bookable,
        }

    def __repr__(self):
        return f"<Trek {self.name} ({self.status})>"