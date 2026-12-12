from __future__ import annotations

from typing import TYPE_CHECKING

from app.models import Task

if TYPE_CHECKING:
  from app.core import App


def run(app: App):
  if app.current_task is None:
    print("No task selected")
    app.current_tab = 2
    return

  selected_task = app.tasks[app.current_task - 1]

  print(f"\nTask {selected_task.name}\n")
  print(f"Title: {selected_task.name}")
  print(f"Description: {selected_task.description}")

  print("\nDo want to update this task?\n")
  print("1. Yes")
  print("2. No")

  user_option = input("\nAnswer: ").strip()

  test = user_option.isdigit() and user_option == 2
  print(test)

  if user_option.isdigit() and int(user_option) == 2:
    app.clear()
    app.current_tab = 1

    return

  if user_option.isdigit() and int(user_option) == 1:
    app.clear()

    task_title = input("\nTitle: ")
    task_description = input("\nDescription: ")

    updated_task = Task(name=task_title, description=task_description)
    app.tasks[app.current_task - 1] = updated_task

    app.clear()
    app.current_tab = 1

    return
