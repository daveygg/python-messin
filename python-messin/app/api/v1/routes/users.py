from fastapi import APIRouter

from app.models import User
from app.services.user_service import get_users

router = APIRouter(prefix="/users", tags=["Users"])


@router.get("/", response_model=list[User])
def users():
    return get_users()