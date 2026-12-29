import os
import sqlite3
from contextlib import closing
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env.development")

DATABASE_DIRECTORY = Path(__file__).resolve().parent
DATABASE_FILENAME = Path(os.getenv("DB_FILENAME", "inventory.db"))
DATABASE_PATH = (
    DATABASE_FILENAME
    if DATABASE_FILENAME.is_absolute()
    else DATABASE_DIRECTORY / DATABASE_FILENAME
)


def create_users_table(database_path: Path = DATABASE_PATH) -> None:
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


if __name__ == "__main__":
    create_users_table()
