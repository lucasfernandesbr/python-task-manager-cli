from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from app.core import App


def run(app: App) -> None:
  if app.current_task is None:
    print("No task selected")
    app.current_tab = 2
    return

  task = app.tasks[app.current_task - 1]

  print(f"\nTask: {task.name}")
  print(f"Description: {task.description}")
  print(f"Status: {'Completed ✔' if task.completed else 'Not completed ✘'}")

  print("\n0. Back to Task List")

  while True:
    option = input("Answer: ").strip()

    if option == "0":
      app.clear()
      app.current_task = None
      app.current_tab = 2
      return

    print("Choose a valid option.")
