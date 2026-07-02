from sqlalchemy import create_engine

from GoogleAdsTracker.database.schema import metadata, seed_default_data
from GoogleAdsTracker.utils.paths import DATABASE_DIR, DATABASE_PATH


def get_engine():
    DATABASE_DIR.mkdir(parents=True, exist_ok=True)
    return create_engine(f"sqlite:///{DATABASE_PATH}", future=True)


def initialize_database() -> None:
    engine = get_engine()
    metadata.create_all(engine)
    seed_default_data(engine)
