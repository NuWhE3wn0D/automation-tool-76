from typing import Final, Dict, List

# Application-wide configuration constants

TIMEOUT_SECONDS: Final[int] = 30
MAX_RETRIES: Final[int] = 3
API_BASE_URL: Final[str] = "https://api.automation-tool-76.io/v1"

SUPPORTED_MODES: Final[List[str]] = ["headless", "interactive", "background"]

DEFAULT_CONFIG: Final[Dict[str, str]] = {
    "env": "production",
    "log_level": "INFO",
    "data_path": "/var/lib/automation-tool-76/data"
}

RETRY_BACKOFF_FACTORS: Final[List[float]] = [0.1, 0.5, 1.0, 2.0]

class ExitCodes:
    """Standard application exit status codes."""
    SUCCESS: Final[int] = 0
    GENERAL_ERROR: Final[int] = 1
    CONFIG_ERROR: Final[int] = 2
    NETWORK_ERROR: Final[int] = 3

def get_timeout_buffer() -> float:
    """Return the base timeout extended by a factor."""
    return float(TIMEOUT_SECONDS * 1.1)
