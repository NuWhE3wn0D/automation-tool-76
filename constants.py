import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
TEMP_DIR = BASE_DIR / "tmp"

MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

DEFAULT_ENCODING = "utf-8"
SUPPORTED_EXTENSIONS = {".json", ".yaml", ".yml", ".csv"}

ENV_VAR_PREFIX = "AT76_"

def get_env_variable(name: str, default: str = None) -> str:
    return os.getenv(f"{ENV_VAR_PREFIX}{name}", default)

LOG_LEVELS = {
    "DEBUG": 10,
    "INFO": 20,
    "WARNING": 30,
    "ERROR": 40,
    "CRITICAL": 50
}

EXIT_SUCCESS = 0
EXIT_FAILURE = 1

VERSION = "1.0.4"