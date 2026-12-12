from __future__ import annotations

from typing import TYPE_CHECKING

from app.models import Task

if TYPE_CHECKING:
  from app.core import App


def run(app: App):
  print("\nFill task information: ")

  while True:
    task_title = input("\nTitle: ")

    if not task_title.strip():
      print("Task title should be filled")
      return
    else:
      break

  while True:
    task_description = input("\nDescription: ")

    if not task_title.strip():
      print("Task description should be filled")
      return
    else:
      break

  app.tasks.append(Task(name=task_title, description=task_description))
  app.clear()
  app.current_tab = 1
