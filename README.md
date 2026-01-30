# SIT Hub — Course Material Exchange & Notes Hub (Siddaganga Institute of Technology)

A secure platform for sharing notes, textbooks, and study guides with version control, collaborative note editing, material ratings, plagiarism checking, and download tracking.

## Features
- Secure uploads with version history (textbooks, notes, study guides)
- Collaborative notes (real-time ready, initial version provided)
- Material ratings and reviews
- Basic plagiarism similarity check against existing notes/materials
- Download tracking and analytics
- College-specific theming for Siddaganga Institute of Technology (SIT)

## Tech Stack
- Frontend: React + TypeScript + Vite + TailwindCSS + Lucide icons
- Backend: Django + Django REST Framework + SimpleJWT
- Database: PostgreSQL (SQLite fallback for local development)
- Storage: AWS S3 via django-storages (local storage fallback)

## Quickstart (Windows PowerShell)

1) Clone and open this folder in your IDE.

2) Backend setup
```
# From project root
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r backend/requirements.txt
copy backend\env.sample backend\env
# Edit backend/env with your values (DB and AWS)
python backend/manage.py migrate
python backend/manage.py createsuperuser
python backend/manage.py runserver 0.0.0.0:8000
```
Backend runs at http://localhost:8000. API base path is `/api`.

3) Frontend setup
```
# From project root
cd frontend
npm install
# Set API base URL if needed
copy env.sample .env
npm run dev
```
Frontend runs at http://localhost:5173 (by default).

## Environment variables

Backend (`backend/env`):
```
# Django
DJANGO_SECRET_KEY=change-me
DJANGO_DEBUG=True
ALLOWED_HOSTS=*

# Database (PostgreSQL) — falls back to SQLite when DB_NAME is empty
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_HOST=localhost
DB_PORT=5432

# AWS S3 (set USE_S3=True to enable)
USE_S3=False
AWS_ACCESS_KEY_ID=
AWS_SECRET_ACCESS_KEY=
AWS_STORAGE_BUCKET_NAME=
AWS_S3_REGION_NAME=ap-south-1
```

Frontend (`frontend/.env`):
```
VITE_API_BASE_URL=http://localhost:8000/api
```

## Developer tips
- First run can be on SQLite; switch to PostgreSQL later by updating `.env` and migrating.
- For S3, ensure the bucket exists and the credentials have s3:PutObject, s3:GetObject, s3:ListBucket.
- API docs are available at `/api/docs/` when the backend is running.

## License
Educational use for SIT project work.

# http://localhost:5173 open this link directly in backend env just click the link 