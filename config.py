import json
import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.defaults = {
            "host": "localhost",
            "port": 8080,
            "debug": False,
            "retries": 3
        }

    def load(self) -> Dict[str, Any]:
        config = self.defaults.copy()
        if os.path.exists(self.config_path):
            with open(self.config_path, "r") as f:
                try:
                    file_config = json.load(f)
                    config.update(file_config)
                except json.JSONDecodeError:
                    pass
        return config

def get_config(path: str = "config.json") -> Dict[str, Any]:
    return ConfigLoader(path).load()