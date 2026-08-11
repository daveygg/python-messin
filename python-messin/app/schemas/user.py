from sqlalchemy import Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.schemas.association import waterfight_users
from app.schemas.base import Base


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    rank: Mapped[int] = mapped_column(Integer, nullable=False)
    waterfights: Mapped[list["Waterfight"]] = relationship(
        secondary=waterfight_users,
        back_populates="users",
    )
