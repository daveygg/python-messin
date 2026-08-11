from datetime import date

from sqlalchemy import Date, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.schemas.base import Base


class Venue(Base):
    __tablename__ = "venues"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    address: Mapped[str] = mapped_column(String(255), nullable=False)
    previous_waterfights: Mapped[list["PreviousWaterfight"]] = relationship(
        back_populates="venue",
        cascade="all, delete-orphan",
    )
    waterfights: Mapped[list["Waterfight"]] = relationship(back_populates="venue")


class PreviousWaterfight(Base):
    __tablename__ = "previous_waterfights"

    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[date] = mapped_column(Date, nullable=False)
    venue_id: Mapped[int] = mapped_column(ForeignKey("venues.id"), nullable=False)
    venue: Mapped[Venue] = relationship(back_populates="previous_waterfights")
