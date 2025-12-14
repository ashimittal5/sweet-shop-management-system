from fastapi import FastAPI
from app.database import Base, engine
from app.routes import auth, protected, sweets

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Sweet Shop Management System")

app.include_router(auth.router)
app.include_router(protected.router)
app.include_router(sweets.router)

@app.get("/")
def root():
    return {"message": "Sweet Shop API is running"}
