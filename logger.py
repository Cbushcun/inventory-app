import logging
import os
from pathlib import Path

from dotenv import load_dotenv

__all__ = ["get_logger"]


PROJECT_ROOT = Path(__file__).resolve().parent
ENV_FILENAME = os.getenv("ENV_FILENAME") or ".env"
env_path = PROJECT_ROOT / ENV_FILENAME
load_dotenv(env_path)

LOG_LEVELS = {
    "DEBUG": logging.DEBUG,
    "INFO": logging.INFO,
    "WARNING": logging.WARNING,
    "ERROR": logging.ERROR,
    "CRITICAL": logging.CRITICAL,
}
LOG_LEVEL_NAME = os.getenv("LOG_LEVEL", "DEBUG").strip().upper()
if LOG_LEVEL_NAME not in LOG_LEVELS:
    raise ValueError(
        f"Invalid LOG_LEVEL {LOG_LEVEL_NAME!r}; "
        f"choose one of: {', '.join(LOG_LEVELS)}"
    )

logging.basicConfig(level=LOG_LEVELS[LOG_LEVEL_NAME])


def get_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(LOG_LEVELS[LOG_LEVEL_NAME])
    return logger
