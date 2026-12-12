from __future__ import annotations

from typing import TYPE_CHECKING

from app import ui
from app.navigation import Screen

if TYPE_CHECKING:
    from app.core import App


def run(app: App) -> None:
    print("\nTask list manager menu:")
    print("1. View all tasks")
    print("2. Open task")
    print("3. Add task")
    print("4. Complete task")
    print("5. Delete completed tasks")
    print("0. Exit")

    option = ui.read_text("\nEnter your choice: ")

    actions = {
        "0": _exit,
        "1": _go_to_task_list,
        "2": _open_task,
        "3": _go_to_add_task,
        "4": _complete_task,
        "5": _delete_completed,
    }

    action = actions.get(option)
    if action is None:
        print("Choose a valid option.")
        return

    action(app)


def _exit(app: App) -> None:
    app.current_screen = None


def _go_to_task_list(app: App) -> None:
    app.clear()
    app.current_screen = Screen.TASK_LIST


def _go_to_add_task(app: App) -> None:
    app.clear()
    app.current_screen = Screen.ADD_TASK


def _open_task(app: App) -> None:
    app.clear()
    if app.repository.is_empty:
        print("There are no registered tasks.")
        return

    ui.list_tasks(app.tasks)
    index = ui.select_task_index(app.tasks, "\nSelect the task (0 to go back): ")
    if index is None:
        app.clear()
        return

    app.current_task_index = index
    app.clear()
    app.current_screen = Screen.TASK_VIEW


def _complete_task(app: App) -> None:
    app.clear()
    if app.repository.is_empty:
        print("There are no registered tasks.")
        return

    ui.list_tasks(app.tasks)
    index = ui.select_task_index(app.tasks, "\nWhich task do you want to complete (0 to go back): ")
    if index is None:
        return

    app.repository.complete(index)
    print("Task completed!")


def _delete_completed(app: App) -> None:
    app.clear()
    removed = app.repository.delete_completed()
    print(f"{removed} completed task(s) removed.")
