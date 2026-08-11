from fastapi import APIRouter

from app.api.v1.routes import users, venues, waterfights

api_router = APIRouter()

api_router.include_router(users.router)
api_router.include_router(venues.router)
api_router.include_router(waterfights.router)