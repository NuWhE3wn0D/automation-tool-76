import logging
import sys
from typing import Optional

class AutomationLogger:
    def __init__(self, name: str = "automation-tool-76", level: int = logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        
        if not self.logger.handlers:
            self.logger.addHandler(handler)

    def info(self, message: str) -> None:
        self.logger.info(message)

    def error(self, message: str, exc_info: bool = False) -> None:
        self.logger.error(message, exc_info=exc_info)

    def warning(self, message: str) -> None:
        self.logger.warning(message)

def get_logger(name: Optional[str] = None) -> logging.Logger:
    return AutomationLogger(name or "automation-tool-76").logger