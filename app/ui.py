from __future__ import annotations

from app.models import Task


def render_task(index: int, task: Task) -> str:
    mark = "✔" if task.completed else "✘"
    return f"{index}. {task.name} {mark}"


def list_tasks(tasks: list[Task]) -> None:
    for index, task in enumerate[Task](tasks, start=1):
        print(render_task(index, task))


def read_text(prompt: str) -> str:
    return input(prompt).strip()


def read_non_empty(prompt: str, error: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print(error)


def select_task_index(tasks: list[Task], prompt: str) -> int | None:
    while True:
        answer = input(prompt).strip()
        if answer == "0":
            return None
        if answer.isdigit() and 1 <= int(answer) <= len(tasks):
            return int(answer) - 1
        print("Choose a valid task.")
