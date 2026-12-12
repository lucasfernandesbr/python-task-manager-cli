from __future__ import annotations

from typing import TYPE_CHECKING

from app import ui
from app.navigation import Screen

if TYPE_CHECKING:
    from app.core import App


def run(app: App) -> None:
    print("\nTask list:")

    if app.repository.is_empty:
        print("\nThere are no registered tasks.")
    else:
        ui.list_tasks(app.tasks)
        print("\nA. View task")
        print("B. Update task")

    print("\n0. Back to main menu")

    option = ui.read_text("\nAnswer: ").upper()

    if option == "0":
        app.clear()
        app.current_screen = Screen.MAIN_MENU
        return

    if app.repository.is_empty:
        print("Choose a valid option.")
        return

    if option == "A":
        _select_and_go(app, Screen.TASK_VIEW)
        return

    if option == "B":
        _select_and_go(app, Screen.UPDATE_TASK)
        return

    print("Choose a valid option.")


def _select_and_go(app: App, screen: Screen) -> None:
    app.clear()
    ui.list_tasks(app.tasks)

    index = ui.select_task_index(app.tasks, "\nSelect the task (0 to go back): ")
    if index is None:
        app.clear()
        return

    app.current_task_index = index
    app.clear()
    app.current_screen = screen
