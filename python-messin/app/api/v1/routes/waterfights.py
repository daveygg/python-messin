from fastapi import APIRouter

from app.models import Waterfight
from app.services.waterfight_service import get_waterfights

router = APIRouter(prefix="/waterfights", tags=["WaterFights"])


@router.get("/", response_model=list[Waterfight])
def waterfights():
    return get_waterfights()