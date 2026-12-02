import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LOG_DIR = BASE_DIR / "logs"
TEMP_DIR = BASE_DIR / "temp"

MAX_RETRIES = 3
TIMEOUT_SECONDS = 30

DEFAULT_ENCODING = "utf-8"
SUPPORTED_EXTENSIONS = {".json", ".yaml", ".yml", ".csv"}

ENV_VAR_PREFIX = "AUTOTOOL_"

EXIT_SUCCESS = 0
EXIT_FAILURE = 1

def ensure_directories():
    LOG_DIR.mkdir(exist_ok=True)
    TEMP_DIR.mkdir(exist_ok=True)

class AppConfig:
    def __init__(self):
        self.debug = os.getenv(f"{ENV_VAR_PREFIX}DEBUG", "False") == "True"
        self.workers = int(os.getenv(f"{ENV_VAR_PREFIX}WORKERS", "4"))

GLOBAL_CONFIG = AppConfig()