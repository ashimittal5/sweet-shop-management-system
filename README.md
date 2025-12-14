A full-stack web application built using FastAPI (Backend) and HTML/CSS/JavaScript (Frontend) with JWT authentication, role-based access (Admin/User), and SQLite database.

📌 Features
🔐 Authentication

User Registration

User Login

JWT Token based authentication

Protected routes

👤 Roles

User

Login

View sweets

Admin

Login

Add sweets

Update sweets

Delete sweets

🗄 Database

SQLite (sweetshop.db)

SQLAlchemy ORM

🧱 Project Structure
Project/
│
├── backend/
│   ├── app/
│   │   ├── auth/
│   │   │   ├── security.py
│   │   │   └── permissions.py
│   │   ├── database.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── sweet.py
│   │   │   └── __init__.py
│   │   ├── routes/
│   │   │   ├── auth.py
│   │   │   ├── protected.py
│   │   │   ├── sweets.py
│   │   │   └── __init__.py
│   │   ├── main.py
│   │   └── __init__.py
│   ├── sweetshop.db
│   └── .venv/
│
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── style.css
│
└── README.md

⚙️ Backend Setup (FastAPI)
✅ Step 1: Go to backend folder
cd C:\Users\ashim\Downloads\Project\backend

✅ Step 2: Activate virtual environment
.venv\Scripts\activate

✅ Step 3: Install dependencies
pip install fastapi uvicorn sqlalchemy passlib[bcrypt] python-jose python-multipart httpx pytest

✅ Step 4: Create database tables
python -c "from app.database import Base, engine; import app.models; Base.metadata.create_all(bind=engine)"

✅ Step 5: Run backend server
uvicorn app.main:app --reload


📌 Backend runs at:

http://127.0.0.1:8000


📘 Swagger Docs:

http://127.0.0.1:8000/docs

👑 Create Admin User (One Time)

Run this from backend folder:

python -c "from app.database import SessionLocal; from app.models.user import User; from app.auth.security import hash_password; db=SessionLocal(); user=User(username='admin', password=hash_password('admin123'), is_admin=True); db.add(user); db.commit(); print('ADMIN CREATED')"


Login credentials:

username: admin
password: admin123

🖥 Frontend Setup
📂 Go to frontend folder
cd C:\Users\ashim\Downloads\Project\frontend

▶️ Run frontend (Simple Method)

Just double-click:

index.html


⚠️ No uvicorn is needed for frontend
⚠️ Frontend is NOT a FastAPI app

🔑 Login Flow (Important)

Backend must be running

Login using frontend form

Token is stored in browser

Admin can add sweets

User can view sweets

🧪 API Endpoints
Auth
Method	Endpoint	Description
POST	/api/auth/register	Register user
POST	/api/auth/login	Login user
Protected

| GET | /api/protected/me | Current user |

Sweets (Admin only)

| POST | /api/sweets | Add sweet |

🛠 Common Errors & Fixes
❌ No module named app

✔ Always run backend commands inside backend folder

❌ python-multipart not installed
python -m pip install python-multipart

❌ Frontend login invalid

✔ Backend must be running
✔ Correct username/password
✔ Check browser console

🎓 Skills Demonstrated

FastAPI

JWT Authentication

OAuth2 Password Flow

SQLAlchemy ORM

Role Based Access Control

REST API

Frontend ↔ Backend integration

🚀 Future Enhancements

Sweet categories

Order management

Admin dashboard

Deployment (Render / Railway)
