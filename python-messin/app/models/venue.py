from datetime import date

from pydantic import BaseModel, ConfigDict


class PreviousWaterfight(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    date: date


class Venue(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    address: str
    previous_waterfights: list[PreviousWaterfight] = []

