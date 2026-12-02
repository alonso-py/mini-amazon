from sqlalchemy import text

from backend.database import create_database_engine


def test_postgres_connection() -> None:
    engine = create_database_engine()
    try:
        with engine.connect() as connection:
            assert connection.execute(text("SELECT 1")).scalar_one() == 1
    finally:
        engine.dispose()
