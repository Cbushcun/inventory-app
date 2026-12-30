import os
import sqlite3
import sys
from contextlib import closing
from pathlib import Path
from logger import get_logger


# For running this script directly, ensure the parent directory is in the system path. Remove or comment out if it is not needed to test this file anymore.
if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

logger = get_logger(__name__)

# Obtain the database filepath by building the file's parent directory and pulling the filename from environment variables.
DATABASE_DIRECTORY = Path(__file__).resolve().parent
DATABASE_FILENAME = Path(os.getenv("DB_FILENAME", "inventory.db"))
DATABASE_PATH = (
    DATABASE_FILENAME
    if DATABASE_FILENAME.is_absolute()
    else DATABASE_DIRECTORY / DATABASE_FILENAME
)

# Opens a connection to the database and creates the users table if it does not exist already and closes the connection.
def create_users_table(database_path: Path = DATABASE_PATH) -> None:
    logger.debug(f"Ensuring users table exists in {database_path}")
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
    logger.info("Users table ready")


def create_user(
    username: str,
    email: str,
    password_hash: str,
    database_path: Path = DATABASE_PATH,
) -> dict[str, object]:
    logger.debug(f"Creating user {username}")
    with closing(sqlite3.connect(database_path)) as connection:
        connection.row_factory = sqlite3.Row
        with connection:
            cursor = connection.execute(
                """
                INSERT INTO users (username, email, password_hash)
                VALUES (?, ?, ?)
                """,
                (username, email, password_hash),
            )
            user = connection.execute(
                "SELECT * FROM users WHERE id = ?", (cursor.lastrowid,)
            ).fetchone()
    logger.info(f"Created user {username}")
    return dict(user)


def get_user(
    user_id: int, database_path: Path = DATABASE_PATH
) -> dict[str, object] | None:
    with closing(sqlite3.connect(database_path)) as connection:
        connection.row_factory = sqlite3.Row
        user = connection.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        ).fetchone()
    return dict(user) if user is not None else None


def get_all_users(database_path: Path = DATABASE_PATH) -> list[dict[str, object]]:
    with closing(sqlite3.connect(database_path)) as connection:
        connection.row_factory = sqlite3.Row
        users = connection.execute("SELECT * FROM users ORDER BY id").fetchall()
    return [dict(user) for user in users]


def update_user(
    user_id: int,
    username: str | None = None,
    email: str | None = None,
    password_hash: str | None = None,
    database_path: Path = DATABASE_PATH,
) -> dict[str, object] | None:
    updates = {
        "username": username,
        "email": email,
        "password_hash": password_hash,
    }
    updates = {column: value for column, value in updates.items() if value is not None}
    if not updates:
        raise ValueError("At least one user field must be provided")

    assignments = ", ".join(f"{column} = ?" for column in updates)
    values = (*updates.values(), user_id)
    with closing(sqlite3.connect(database_path)) as connection:
        connection.row_factory = sqlite3.Row
        with connection:
            cursor = connection.execute(
                f"UPDATE users SET {assignments} WHERE id = ?", values
            )
            if cursor.rowcount == 0:
                return None
            user = connection.execute(
                "SELECT * FROM users WHERE id = ?", (user_id,)
            ).fetchone()
    logger.info(f"Updated user {user_id}")
    return dict(user)


def delete_user(user_id: int, database_path: Path = DATABASE_PATH) -> bool:
    with closing(sqlite3.connect(database_path)) as connection:
        with connection:
            cursor = connection.execute("DELETE FROM users WHERE id = ?", (user_id,))
    deleted = cursor.rowcount > 0
    if deleted:
        logger.info(f"Deleted user {user_id}")
    return deleted


# For testing purposes, place test code under the if __name__ == "__main__" block to test code. Comment out or remove when not in use.
if __name__ == "__main__":
    create_users_table()
