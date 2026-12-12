from __future__ import annotations

from app import storage
from app.models import Task


class TaskRepository:
    def __init__(self, path: str = "tasks.json") -> None:
        self._path = path
        self.tasks: list[Task] = storage.load(path)

    def __len__(self) -> int:
        return len(self.tasks)

    @property
    def is_empty(self) -> bool:
        return not self.tasks

    def add(self, task: Task) -> None:
        self.tasks.append(task)
        self._persist()

    def get(self, index: int) -> Task | None:
        if 0 <= index < len(self.tasks):
            return self.tasks[index]
        return None

    def update(self, index: int, task: Task) -> None:
        self.tasks[index] = task
        self._persist()

    def complete(self, index: int) -> None:
        self.tasks[index].completed = True
        self._persist()

    def delete_completed(self) -> int:
        before = len(self.tasks)
        self.tasks[:] = [task for task in self.tasks if not task.completed]
        self._persist()
        return before - len(self.tasks)

    def _persist(self) -> None:
        storage.save(self._path, self.tasks)
