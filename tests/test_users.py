import logging
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from db import users

logging.basicConfig(
    level=logging.DEBUG,
    format="%(levelname)s:%(name)s:%(message)s",
)
logging.getLogger().setLevel(logging.DEBUG)
users.logger.setLevel(logging.DEBUG)

logger = logging.getLogger(__name__)


class UserCreationTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary_directory = tempfile.TemporaryDirectory()
        self.addCleanup(temporary_directory.cleanup)
        self.database_path = Path(temporary_directory.name) / "users.db"

        logger.debug("Creating users table in temporary database %s", self.database_path)
        users.create_users_table(self.database_path)

    def test_create_user_validates_data_and_deletes_user(self) -> None:
        username = "test-user"
        email = "test-user@example.com"
        password_hash = "test-password-hash"

        logger.debug("Checking that the new database has no users")
        self.assertEqual(users.get_all_users(self.database_path), [])

        logger.debug("Creating test user %s", username)
        created_user = users.create_user(
            username,
            email,
            password_hash,
            self.database_path,
        )

        logger.debug("Validating the created user's fields and generated values")
        self.assertEqual(
            set(created_user),
            {"id", "username", "email", "password_hash", "created_at"},
        )
        self.assertEqual(created_user["id"], 1)
        self.assertEqual(created_user["username"], username)
        self.assertEqual(created_user["email"], email)
        self.assertEqual(created_user["password_hash"], password_hash)
        self.assertTrue(created_user["created_at"])
        self.assertEqual(users.get_user(created_user["id"], self.database_path), created_user)

        logger.debug("Ensuring the database contains only the expected user")
        self.assertEqual(users.get_all_users(self.database_path), [created_user])

        logger.debug("Deleting test user %s", username)
        self.assertTrue(users.delete_user(created_user["id"], self.database_path))
        self.assertEqual(users.get_all_users(self.database_path), [])
        logger.debug("Validated user creation and deletion")


if __name__ == "__main__":
    unittest.main()
