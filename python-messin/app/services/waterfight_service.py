from sqlalchemy import select
from sqlalchemy.orm import selectinload

from app.db.session import session_scope
from app.models import Waterfight
from app.schemas import Venue as VenueORM
from app.schemas import Waterfight as WaterfightORM


def get_waterfights() -> list[Waterfight]:
    with session_scope() as db:
        waterfights = db.scalars(
            select(WaterfightORM).options(
                selectinload(WaterfightORM.users),
                selectinload(WaterfightORM.venue).selectinload(
                    VenueORM.previous_waterfights
                ),
            )
        ).all()
        return [Waterfight.model_validate(w) for w in waterfights]