import os

from sqlalchemy import URL, create_engine
from sqlalchemy.engine import Engine


def create_database_engine() -> Engine:
    url = URL.create(
        "postgresql+psycopg",
        username=os.getenv("POSTGRES_USER", "nocturna"),
        password=os.environ["POSTGRES_PASSWORD"],
        host=os.getenv("POSTGRES_HOST", "127.0.0.1"),
        port=int(os.getenv("POSTGRES_PORT", "5433")),
        database=os.getenv("POSTGRES_DB", "nocturna_shop"),
    )
    return create_engine(url)
