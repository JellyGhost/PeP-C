import json
from pathlib import Path

def load_config():
    config_path = Path(__file__).resolve().parent.parent / "config" / "config.json"

    default_config = {
        "app_name": "PeP-C Handheld",
        "log_level": "INFO"
    }

    if not config_path.exists():
        config_path.parent.mkdir(parents=True, exist_ok=True)

        with config_path.open("w", encoding="utf-8") as file:
             json.dump(default_config, file, indent=4)

        return default_config

    with config_path.open("r", encoding="utf-8") as file:
     return json.load(file)

load_config()