from __future__ import annotations

from typing import TYPE_CHECKING

from app import ui
from app.navigation import Screen

if TYPE_CHECKING:
    from app.core import App


def run(app: App) -> None:
    task = (
        app.repository.get(app.current_task_index) if app.current_task_index is not None else None
    )

    if task is None:
        print("No task selected.")
        app.current_screen = Screen.TASK_LIST
        return

    print(f"\nTask: {task.name}")
    print(f"Description: {task.description}")
    print(f"Status: {'Completed ✔' if task.completed else 'Pending ✘'}")

    print("\n0. Back to task list")

    while True:
        option = ui.read_text("Answer: ")

        if option == "0":
            app.clear()
            app.current_task_index = None
            app.current_screen = Screen.TASK_LIST
            return

        print("Choose a valid option.")
