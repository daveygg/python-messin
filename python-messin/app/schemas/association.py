from sqlalchemy import Column, ForeignKey, Table

from app.schemas.base import Base


waterfight_users = Table(
    "waterfight_users",
    Base.metadata,
    Column("waterfight_id", ForeignKey("waterfights.id"), primary_key=True),
    Column("user_id", ForeignKey("users.id"), primary_key=True),
)
