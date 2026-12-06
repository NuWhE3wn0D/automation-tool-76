import re

class InputValidationError(Exception):
    pass

def validate_payload(data: dict) -> None:
    required_keys = {"id", "payload", "timestamp"}
    if not all(key in data for key in required_keys):
        raise InputValidationError("missing required keys")
    
    if not isinstance(data.get("id"), int) or data["id"] < 0:
        raise InputValidationError("invalid id format")

def process_input_stream(data_stream: list) -> list:
    results = []
    for item in data_stream:
        try:
            validate_payload(item)
            results.append(item)
        except InputValidationError:
            continue
    return results

def sanitize_input(user_input: str) -> str:
    return re.sub(r'[^a-zA-Z0-9_]', '', user_input)