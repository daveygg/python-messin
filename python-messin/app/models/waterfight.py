from pydantic import BaseModel, ConfigDict

from app.models.user import User
from app.models.venue import Venue


class Waterfight(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    venue: Venue
    users: list[User] = []

