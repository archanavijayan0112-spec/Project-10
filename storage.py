from __future__ import annotations

import json
import os
from pathlib import Path


def default_storage_path() -> Path:
    app_data = os.getenv("APPDATA")
    if app_data:
        return Path(app_data) / "TaskFlow" / "tasks.json"
    return Path.home() / ".taskflow" / "tasks.json"


def load_tasks(path: Path) -> list[dict[str, object]]:
    if not path.exists():
        return []

    with path.open("r", encoding="utf-8") as file:
        data = json.load(file)

    if not isinstance(data, list):
        raise ValueError(f"Expected a task list in {path}.")

    return [item for item in data if isinstance(item, dict)]


def save_tasks(path: Path, tasks: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=2)
        file.write("\n")
