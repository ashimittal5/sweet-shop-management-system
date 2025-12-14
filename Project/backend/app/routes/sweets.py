from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.auth.permissions import admin_required

router = APIRouter(
    prefix="/api/sweets",
    tags=["Sweets"]
)

@router.post("/")
def add_sweet(
    name: str,
    price: float,
    db: Session = Depends(get_db),
    admin=Depends(admin_required)
):
    return {
        "message": "Sweet added successfully",
        "name": name,
        "price": price
    }
