import logging
from datetime import date

from sqlalchemy.orm import Session

from app.schemas import PreviousWaterfight, User, Venue, Waterfight

logger = logging.getLogger(__name__)


def seed(db: Session) -> None:
    logger.info("Checking whether the database requires seeding.")

    if db.query(User).first() is not None:
        logger.info("Database already contains users; skipping seed.")
        return

    logger.info("Creating seed users.")
    david = User(name="David", rank=50)
    bob = User(name="Bob", rank=40)
    alice = User(name="Alice", rank=75)

    logger.info("Creating seed venues and previous waterfights.")
    sunny_park = Venue(
        name="Sunny Park",
        address="123 Sunshine Ave",
        previous_waterfights=[
            PreviousWaterfight(date=date(2025, 7, 4)),
            PreviousWaterfight(date=date(2025, 8, 15)),
        ],
    )
    riverside = Venue(
        name="Riverside Field",
        address="456 River Rd",
        previous_waterfights=[
            PreviousWaterfight(date=date(2024, 6, 21)),
        ],
    )
    beach_cove = Venue(
        name="Beach Cove",
        address="789 Ocean Blvd",
        previous_waterfights=[],
    )

    logger.info("Creating seed waterfight.")
    waterfight = Waterfight(venue=sunny_park, users=[david, bob, alice])

    db.add_all([david, bob, alice, sunny_park, riverside, beach_cove, waterfight])
    db.commit()

    logger.info(
        "Database seeding completed: %d users, %d venues, and %d waterfight.",
        3,
        3,
        1,
    )