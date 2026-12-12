from __future__ import annotations

from typing import TYPE_CHECKING

from app import ui
from app.models import Task
from app.navigation import Screen

if TYPE_CHECKING:
    from app.core import App


def run(app: App) -> None:
    print("\nFill in the task information:")

    title = ui.read_non_empty("\nTitle: ", "The task title is required.")
    description = ui.read_non_empty("\nDescription: ", "The task description is required.")

    app.repository.add(Task(name=title, description=description))
    print("Task added!")

    app.clear()
    app.current_screen = Screen.MAIN_MENU
