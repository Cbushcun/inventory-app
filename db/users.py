import os
import sqlite3
import sys
from contextlib import closing
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from logger import get_logger


logger = get_logger(__name__)

DATABASE_DIRECTORY = Path(__file__).resolve().parent
DATABASE_FILENAME = Path(os.getenv("DB_FILENAME", "inventory.db"))
DATABASE_PATH = (
    DATABASE_FILENAME
    if DATABASE_FILENAME.is_absolute()
    else DATABASE_DIRECTORY / DATABASE_FILENAME
)


def create_users_table(database_path: Path = DATABASE_PATH) -> None:
    logger.debug("Ensuring users table exists in %s", database_path)
    with closing(sqlite3.connect(database_path)) as connection:
        with connection:
            connection.execute(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL UNIQUE,
                    email TEXT NOT NULL UNIQUE,
                    password_hash TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
                """
            )
    logger.info("Users table is ready")


if __name__ == "__main__":
    create_users_table()
