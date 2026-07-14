# TrekMate – Trekking Management Application V2

## Overview

TrekMate is a web-based Trekking Management System developed as part of the **Modern Application Development II (MAD-II)** course at IIT Madras.

The application helps manage trekking activities by providing separate portals for administrators, trekking staff, and trekkers. It allows administrators to manage treks and users, staff members to manage assigned treks, and trekkers to browse and book trekking trips.

The project follows a REST API architecture using Flask for the backend and Vue.js for the frontend.

---

# Features

## Authentication

- JWT-based Authentication
- Role-Based Access Control
- Trekker Registration
- Secure Login for Admin, Staff and Trekker

---

## Admin Features

- Dashboard with overall statistics
- Create, update and delete treks
- Manage trekking staff
- Assign staff to treks
- View all bookings
- View registered users
- Activate/Blacklist users
- Generate monthly activity reports

---

## Trek Staff Features

- View assigned treks
- Update trek status
- Update available slots
- Manage participants
- View participant details
- Update personal profile

---

## Trekker Features

- Register and login
- Browse available treks
- Search and filter treks
- Book trekking slots
- Cancel bookings
- View booking history
- Update profile
- Export booking history as CSV

---

## Background Jobs

Celery and Redis are used to execute background tasks asynchronously.

Implemented background jobs include:

- Daily trek reminders
- Monthly activity report generation
- Booking history CSV export

---

## API Caching

Redis is used to cache frequently accessed APIs including:

- Open Trek Listings
- Trekker Booking History
- Admin Dashboard Statistics

Cache is automatically refreshed whenever related data changes.

---

# Technology Stack

| Technology | Purpose |
|------------|---------|
| Flask | Backend REST API |
| Vue.js 3 | Frontend |
| Bootstrap 5 | Responsive UI |
| SQLite | Database |
| SQLAlchemy | ORM |
| Flask-JWT-Extended | Authentication |
| Flask-Bcrypt | Password Hashing |
| Flask-CORS | Cross-Origin Support |
| Redis | API Caching & Celery Broker |
| Celery | Background Jobs |
| Flask-Mail | Email Services |

---

# Project Structure

```
Trekking_Management_Application-V2/

│
├── backend/
│   ├── models/
│   ├── routes/
│   ├── tasks.py
│   ├── celery_worker.py
│   ├── create_db.py
│   ├── app.py
│   └── config.py
│
├── frontend/
│   ├── src/
│   ├── components/
│   ├── views/
│   └── router/
│
├── README.md
├── api.yaml
└── requirements.txt
```

---

# Installation

## Clone Repository

```bash
git clone <repository-url>
cd Trekking_Management_Application-V2
```

---

## Backend Setup

```bash
python3 -m venv .venv

source .venv/bin/activate

pip install -r requirements.txt

cd backend

python create_db.py

python app.py
```

Backend runs on

```
http://127.0.0.1:5000
```

---

## Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend runs on

```
http://localhost:5173
```

---

## Redis

Start Redis server.

```bash
redis-server
```

---

## Celery Worker

```bash
cd backend

celery -A celery_worker.celery worker --loglevel=info
```

---

## Celery Beat

```bash
cd backend

celery -A celery_worker.celery beat --loglevel=info
```

---

# Default Admin Credentials

```
Email:
admin@trekmate.com

Password:
Admin@123
```

---

# API Documentation

The complete REST API documentation is available in the **api.yaml** file included with this project.

The specification follows the **OpenAPI 3.0.3** standard and can be viewed using Swagger Editor.

---

# Dashboard & Schema

## Database ER Diagram
![Database ER Diagram](./frontend/src/assets/images/image.png)

---

## Admin Dashboard
![Admin Dashboard](./frontend/src/assets/images/image-1.png)

---

## Staff Dashboard
![Staff Dashboard](./frontend/src/assets/images/image-2.png)

---

## Trekker Dashboard
![Trekker Dashboard](./frontend/src/assets/images/image-3.png)

---

# Future Improvements

Some additional features that can be implemented in future versions include:

- Online payment gateway integration
- Email verification and password reset
- Interactive analytics dashboard
- Trek ratings and feedback system
- Google Maps integration
- Push notifications
- SMS notifications
- Cloud deployment using Docker

---

# Author

**Rizwana Firdoushi**

BS Degree in Data Science and Applications

Indian Institute of Technology Madras(IITM)

Roll Number: **23f2004519**

Email: **23f2004519@ds.study.iitm.ac.in**
