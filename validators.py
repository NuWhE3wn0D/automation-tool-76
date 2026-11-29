from typing import Any, Dict, List, Optional

def validate_config(config: Dict[str, Any]) -> bool:
    """Validate required keys in automation configuration."""
    required = {"api_key", "endpoint", "retries"}
    return all(key in config for key in required)

def validate_payload(data: List[Dict[str, Any]]) -> bool:
    """Validate structure of list-based data payloads."""
    if not isinstance(data, list):
        return False
    return all("id" in item and "value" in item for item in data)

def sanitize_input(value: Optional[str]) -> str:
    """Strip whitespace and normalize string input."""
    if not value:
        return ""
    return str(value).strip()

def is_valid_port(port: int) -> bool:
    """Check if integer represents a valid network port."""
    return 1 <= port <= 65535

def validate_response_code(code: int) -> bool:
    """Verify standard HTTP success range."""
    return 200 <= code < 300