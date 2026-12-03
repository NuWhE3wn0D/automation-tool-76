from typing import Final

TIMEOUT_SECONDS: Final[int] = 30
MAX_RETRIES: Final[int] = 3
DEFAULT_ENCODING: Final[str] = "utf-8"
LOG_FORMAT: Final[str] = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

class ExitCodes:
    """Standard application exit status codes."""
    SUCCESS: Final[int] = 0
    ERROR_GENERAL: Final[int] = 1
    ERROR_CONFIG: Final[int] = 2
    ERROR_NETWORK: Final[int] = 3

SUPPORTED_EXTENSIONS: Final[set[str]] = {".json", ".yaml", ".toml"}

def get_timeout_multiplier(base: int) -> int:
    """Calculate timeout based on base interval."""
    return base * TIMEOUT_SECONDS