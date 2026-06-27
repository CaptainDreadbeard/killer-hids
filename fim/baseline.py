import hashlib
from pathlib import Path
import json
from typing import Dict, Any

BASELINE_PATH = Path(__file__).parent / "baseline.json"


def hash_file(path: Path) -> str:
    h = hashlib.sha256()
    try:
        with path.open("rb") as f:
            for chunk in iter(lambda: f.read(8192), b""):
                h.update(chunk)
    except (PermissionError, FileNotFoundError):
        return ""
    return h.hexdigest()


def collect_file_metadata(path: Path) -> Dict[str, Any]:
    try:
        stat = path.stat()
    except (PermissionError, FileNotFoundError):
        return {}

    return {
        "path": str(path),
        "hash": hash_file(path),
        "size": stat.st_size,
        "mode": stat.st_mode,
        "uid": stat.st_uid,
        "gid": stat.st_gid,
        "mtime": stat.st_mtime,
    }


def build_baseline(paths) -> Dict[str, Any]:
    baseline: Dict[str, Any] = {}
    for root in paths:
        root_path = Path(root)
        if not root_path.exists():
            continue
        for p in root_path.rglob("*"):
            if p.is_file():
                meta = collect_file_metadata(p)
                baseline[str(p)] = meta
    return baseline


def save_baseline(baseline: Dict[str, Any]):
    with BASELINE_PATH.open("w") as f:
        json.dump(baseline, f, indent=2)


def load_baseline() -> Dict[str, Any]:
    if not BASELINE_PATH.exists():
        return {}
    with BASELINE_PATH.open() as f:
        return json.load(f)
