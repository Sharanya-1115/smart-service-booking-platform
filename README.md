# Smart Service Booking Platform

A full-stack service marketplace where users can find and book trusted local providers such as electricians, plumbers, tutors, and pet care professionals.

## Stack
- **Backend:** Django, Django REST Framework, Simple JWT
- **Frontend:** React + Vite
- **Database:** SQLite (default, easy to switch to PostgreSQL)

## Features
- JWT authentication
- User / provider roles
- Provider onboarding and service listing
- Real-time-ready booking workflow with status tracking
- Ratings and reviews
- Dashboard endpoints and frontend views

## Project Structure
```
smart-service-booking-platform/
├── backend/
└── frontend/
```

## Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## Default URLs
- Frontend: `http://localhost:5173`
- Backend API: `http://127.0.0.1:8000/api/`
- Django admin: `http://127.0.0.1:8000/admin/`

## Main API Routes
- `POST /api/auth/register/`
- `POST /api/auth/token/`
- `POST /api/auth/token/refresh/`
- `GET /api/services/`
- `POST /api/services/`
- `GET /api/bookings/`
- `POST /api/bookings/`
- `PATCH /api/bookings/<id>/status/`
- `POST /api/reviews/`
- `GET /api/dashboard/summary/`

## Notes
- The project is built as a solid starter template you can extend with payments, chat, notifications, websockets, maps, or provider verification uploads.
