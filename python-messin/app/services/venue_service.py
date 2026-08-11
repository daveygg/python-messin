from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db.session import session_scope
from app.models import Venue
from app.schemas import Venue as VenueORM


def get_venues() -> list[Venue]:
    with session_scope() as db:
        venues = db.scalars(
            select(VenueORM).options(selectinload(VenueORM.previous_waterfights))
        ).all()
        return [Venue.model_validate(v) for v in venues]
