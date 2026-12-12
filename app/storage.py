from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from app.models import Task


def load(path: str) -> list[Task]:
    file = Path(path)
    if not file.exists():
        return []

    try:
        raw = json.loads(file.read_text(encoding="utf-8"))
        return [Task(**item) for item in raw]
    except (json.JSONDecodeError, OSError, TypeError):
        return []


def save(path: str, tasks: list[Task]) -> None:
    data = [asdict(task) for task in tasks]
    Path(path).write_text(
        json.dumps(data, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
