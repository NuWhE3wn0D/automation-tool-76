import json
import logging
from typing import Any, Dict, Optional
from pathlib import Path

logger = logging.getLogger(__name__)

def load_json(path: str) -> Dict[str, Any]:
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError) as e:
        logger.error(f'failed to load json from {path}: {e}')
        return {}

def save_json(path: str, data: Dict[str, Any]) -> bool:
    try:
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
        return True
    except IOError as e:
        logger.error(f'failed to save json to {path}: {e}')
        return False

def ensure_directory(path: str) -> None:
    Path(path).mkdir(parents=True, exist_ok=True)

def sanitize_filename(filename: str) -> str:
    return ''.join(c for c in filename if c.isalnum() or c in (' ', '.', '_')).strip()

def get_file_size(path: str) -> int:
    return Path(path).stat().st_size if Path(path).exists() else 0