from fastapi import APIRouter, Depends
from app.auth.security import get_current_user

router = APIRouter(
    prefix="/api/protected",
    tags=["Protected"]
)

@router.get("/me")
def read_me(current_user: str = Depends(get_current_user)):
    return {"username": current_user}
