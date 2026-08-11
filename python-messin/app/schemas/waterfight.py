from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.schemas.association import waterfight_users
from app.schemas.base import Base


class Waterfight(Base):
    __tablename__ = "waterfights"

    id: Mapped[int] = mapped_column(primary_key=True)
    venue_id: Mapped[int] = mapped_column(ForeignKey("venues.id"), nullable=False)
    venue: Mapped["Venue"] = relationship(back_populates="waterfights")
    users: Mapped[list["User"]] = relationship(
        secondary=waterfight_users,
        back_populates="waterfights",
    )
