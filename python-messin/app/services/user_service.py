from sqlalchemy import select

from app.db.session import session_scope
from app.models import User
from app.schemas import User as UserORM


def get_users() -> list[User]:
    with session_scope() as db:
        users = db.scalars(select(UserORM)).all()
        return [User.model_validate(u) for u in users]