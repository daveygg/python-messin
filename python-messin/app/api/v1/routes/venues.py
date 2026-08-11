from fastapi import APIRouter

from app.models import Venue
from app.services.venue_service import get_venues

router = APIRouter(prefix="/venues", tags=["Venues"])


@router.get("/", response_model=list[Venue])
def venues():
    return get_venues()