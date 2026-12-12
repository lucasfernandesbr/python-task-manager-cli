from __future__ import annotations

from typing import TYPE_CHECKING

from app.models import Task

if TYPE_CHECKING:
  from app.core import App


def run(app: App) -> None:
  print("\nTask List:")

  if not app.tasks:
    print("\nThere is no registered task")
  else:
    for index, task in enumerate[Task](app.tasks, start=1):
      print(f"{index}. {task.name}{' ✔' if task.completed else ' ✘'}")

    print("\nA. View task")
    print("B. Update task")

  print("\n0. Back to Main Menu")

  while True:
    menu_option = input("\nAnswer: ")

    if menu_option.isdigit():
      option = int(menu_option)

      print("opção escolhida ", option)

      if option == 0:
        app.clear()
        app.current_tab = 1
        break
      else:
        print("Choose a valid option")
        return

    if menu_option.upper() == "A":
      app.clear()

      for index, task in enumerate[Task](app.tasks, start=1):
        print(f"{index}. {task.name}{' ✔' if task.completed else ' ✘'}")

      while True:
        selected_task = input("Select the task to be open: ").strip()

        if selected_task.isdigit() and 1 <= int(selected_task) <= len(app.tasks):
          app.current_task = int(selected_task)
          app.clear()
          app.current_tab = 3
          break

        print("Choose a valid task")

      return

    if menu_option.upper() == "B":
      app.clear()

      for index, task in enumerate[Task](app.tasks, start=1):
        print(f"{index}. {task.name}{' ✔' if task.completed else ' ✘'}")

      while True:
        selected_task = input("Select the task to be open: ").strip()

        if selected_task.isdigit() and 1 <= int(selected_task) <= len(app.tasks):
          app.clear()
          app.current_task = int(selected_task)
          app.current_tab = 5
          break

        print("Choose a valid task")

      return

    print("Choose a valid option")
    return
