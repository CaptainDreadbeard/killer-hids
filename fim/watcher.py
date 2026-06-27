print("IMPORTING FIM WATCHER")

import os
from pathlib import Path
from core.event_bus import event_bus
from core.config import load_config
from .baseline import build_baseline, save_baseline, load_baseline, collect_file_metadata


def list_files(path, recursive):
    if not recursive:
        return [
            os.path.join(path, f)
            for f in os.listdir(path)
            if os.path.isfile(os.path.join(path, f))
        ]

    file_list = []
    for root, dirs, files in os.walk(path):
        for f in files:
            file_list.append(os.path.join(root, f))
    return file_list


def ensure_baseline():
    cfg = load_config()
    baseline = load_baseline()

    if baseline:
        return baseline

    # Build a new baseline from recursive paths
    new_baseline = {}

    for entry in cfg["fim_paths"]:
        path = entry["path"]
        recursive = entry["recursive"]

        for f in list_files(path, recursive):
            new_baseline[f] = collect_file_metadata(Path(f))

    save_baseline(new_baseline)

    event_bus.publish(
        "fim_baseline_created",
        {"paths": cfg["fim_paths"], "file_count": len(new_baseline)},
    )

    return new_baseline


def run_fim_check():
    print("FIM CHECK EXECUTED")
    changes_detected = False

    cfg = load_config()
    old = load_baseline()

    if not old:
        old = ensure_baseline()

    # Build new baseline
    new = {}

    for entry in cfg["fim_paths"]:
        path = entry["path"]
        recursive = entry["recursive"]

        for f in list_files(path, recursive):
            new[f] = collect_file_metadata(Path(f))

    old_paths = set(old.keys())
    new_paths = set(new.keys())

    created = new_paths - old_paths
    deleted = old_paths - new_paths
    common = old_paths & new_paths

    for path in created:
        event_bus.publish("file_created", {"path": path, "meta": new[path]})
        changes_detected = True

    for path in deleted:
        event_bus.publish("file_deleted", {"path": path, "old_meta": old[path]})
        changes_detected = True

    for path in common:
        o = old[path]
        n = new[path]

        print("DEBUG:", path)
        print("OLD HASH:", o["hash"])
        print("NEW HASH:", n["hash"])

        if o["hash"] != n["hash"]:
            event_bus.publish(
                "file_modified",
                {"path": path, "old_meta": o, "new_meta": n},
            )
            changes_detected = True

        if o["mode"] != n["mode"]:
            event_bus.publish(
                "file_permissions_changed",
                {"path": path, "old_mode": o, "new_mode": n},
            )
            changes_detected = True

        if o["uid"] != n["uid"] or o["gid"] != n["gid"]:
            event_bus.publish(
                "file_owner_changed",
                {"path": path, "old_meta": o, "new_meta": n},
            )
            changes_detected = True

        if o["size"] != n["size"]:
            event_bus.publish(
                "file_size_changed",
                {"path": path, "old_meta": o, "new_meta": n},
            )
            changes_detected = True

        if o["mtime"] != n["mtime"]:
            event_bus.publish(
                "file_timestamp_change",
                {"path": path, "old_meta": o, "new_meta": n},
            )
            changes_detected = True

    if changes_detected:
        save_baseline(new)
