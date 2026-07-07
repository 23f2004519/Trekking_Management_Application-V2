from extensions import db
from datetime import datetime, timezone

class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    
    trek_id = db.Column(db.Integer, db.ForeignKey("treks.id"), nullable=False)

    num_people = db.Column(db.Integer, nullable=False, default=1)   # Number of people (for group booking)
    total_amount = db.Column(db.Float, nullable=False, default=0.0)   # Total amount = num_people * trek.price

    booking_date = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), nullable=False)
    booking_status = db.Column(db.String(20), nullable=False, default="booked")  # booked, cancelled
    payment_status = db.Column(db.String(20), nullable=False, default="pending")
    updated_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc), onupdate=lambda: datetime.now(timezone.utc), nullable=False)  # Updated timestamp

    # DATABASE LEVEL check — same user same trek dobara book na kar sake
    __table_args__ = (
        db.UniqueConstraint("user_id", "trek_id", name="unique_user_trek_booking"),
    )

    # Relationship
    user = db.relationship("User", back_populates="bookings")
    trek = db.relationship("Trek", back_populates="bookings")

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "user_name": self.user.name if self.user else None,
            "user_email": self.user.email if self.user else None,
            "trek_id": self.trek_id,
            "trek_name": self.trek.name if self.trek else None,
            "num_people": self.num_people,
            "total_amount": self.total_amount,
            "booking_date": self.booking_date.isoformat(),
            "booking_status": self.booking_status,
            "payment_status": self.payment_status,
            "trek_location": self.trek.location if self.trek else None,
        }

    def __repr__(self):
        return f"<Booking user={self.user_id} trek={self.trek_id} [{self.booking_status}]>"