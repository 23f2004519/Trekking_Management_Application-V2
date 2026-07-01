from app import create_app
from extensions import db
from models import User, StaffProfile, Trek, Booking
from config import Config


def init_database():
    app = create_app()

    with app.app_context():

        # Create all database tables
        db.create_all()
        print("All tables created successfully.")

        # check if admin already exists
        existing_admin = User.query.filter_by(email=Config.ADMIN_EMAIL).first()

        if existing_admin:
            print(f"Admin already exists")
        else:
            # Create admin
            admin = User(
                name=Config.ADMIN_NAME,
                email=Config.ADMIN_EMAIL,
                role="admin",
                is_active=True,
            )

            admin.set_password(Config.ADMIN_PASSWORD)

            # Save admin in database
            db.session.add(admin)
            db.session.commit()

            print("Default admin account created successfully.")


if __name__ == "__main__":
    init_database()