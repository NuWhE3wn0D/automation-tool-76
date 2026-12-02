import logging
from typing import Any, Dict

def validate_input(data: Any) -> bool:
    if not isinstance(data, dict):
        return False
    return all(key in data for key in ('id', 'payload'))

def process_items(queue: list) -> None:
    logger = logging.getLogger(__name__)
    for item in queue:
        try:
            if not validate_input(item):
                logger.error(f'invalid data format: {item}')
                continue
            
            execute_task(item)
        except Exception as e:
            logger.exception(f'processing failure: {e}')

def execute_task(data: Dict[str, Any]) -> None:
    print(f'processing task {data["id"]}')