from __future__ import annotations

from typing import TYPE_CHECKING

from app import ui
from app.models import Task
from app.navigation import Screen

if TYPE_CHECKING:
    from app.core import App


def run(app: App) -> None:
    index = app.current_task_index
    task = app.repository.get(index) if index is not None else None

    if index is None or task is None:
        print("No task selected.")
        app.current_screen = Screen.TASK_LIST
        return

    print(f"\nTask {task.name}\n")
    print(f"Title: {task.name}")
    print(f"Description: {task.description}")

    print("\nDo you want to update this task?\n")
    print("1. Yes")
    print("2. No")

    option = ui.read_text("\nAnswer: ")

    if option == "2":
        _back_to_menu(app)
        return

    if option == "1":
        app.clear()

        title = ui.read_non_empty("\nTitle: ", "The task title is required.")
        description = ui.read_non_empty("\nDescription: ", "The task description is required.")

        updated_task = Task(name=title, description=description, completed=task.completed)
        app.repository.update(index, updated_task)
        print("Task updated!")

        _back_to_menu(app)
        return

    print("Choose a valid option.")


def _back_to_menu(app: App) -> None:
    app.clear()
    app.current_task_index = None
    app.current_screen = Screen.MAIN_MENU
