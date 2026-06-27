import json
from pathlib import Path 

CONFIG_PATH = Path(__file__).parent / "config.json"

DEFAULT_CONFIG = {
    "fim_paths": [
       "/etc",
       "/usr/bin",
       "/home"
    ],
    "scan_interval_seconds": 30,
    "alert_methods": ["console"]
}

def load_config():
    if not CONFIG_PATH.exists():
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG

    with CONFIG_PATH.open() as f:
        return json.load(f)

    # Normalize fim_paths to always be list of objects
    normalized = []
    for entry in cfg.get("fim_paths", []):
        if isinstance(entry, str):
            normalized.append({"path": entry, "recursive": False})
        else:
            normalized.append({
                "path": entry["path"],
                "recursive": entry.get("recursive", False)
            })

    cfg["fim_paths"] = normalized
    return cfg

def save_config(cfg):
    with CONFIG_PATH.open("w") as f:
        json.dump(cfg, f, indent=2)