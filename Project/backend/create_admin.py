from app.database import SessionLocal
from app.models.user import User
from app.auth.security import hash_password

db = SessionLocal()

# check if admin already exists
admin = db.query(User).filter(User.username == "admin").first()

if not admin:
    admin = User(
        username="admin",
        password=hash_password("admin123"),
        is_admin=True
    )
    db.add(admin)
    db.commit()
    print("✅ Admin user created")
else:
    print("⚠ Admin already exists")

db.close()
