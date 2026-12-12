import os

from app.models import MenuTab, Task
from app.screens import add_task, main_menu, task, task_list, update_task


class App:
  def __init__(self) -> None:
    self.tasks: list[Task] = []

    self.current_tab: int | None = 1
    self.current_task: int | None = None

    self.menus_tabs: list[MenuTab] = [
      MenuTab(title="Main Menu", run=main_menu.run),
      MenuTab(title="Tasks Menu", run=task_list.run),
      MenuTab(title="Task View", run=task.run),
      MenuTab(title="Add Task", run=add_task.run),
      MenuTab(title="Update Task", run=update_task.run),
    ]

  def clear(self) -> None:
    os.system("cls" if os.name == "nt" else "clear")

  def run(self) -> None:
    while self.current_tab is not None:
      print("DEBUG tab:", self.current_tab)
      self.menus_tabs[self.current_tab - 1].run(self)

    if self.current_tab is None:
      print("Done")

  def complete_task(self) -> None:
    self.clear()

    for index, task_item in enumerate[Task](self.tasks, start=1):
      print(f"{index}. {task_item.name}{' ✔' if task_item.completed else ' ✘'}")

    selected_task = input("Which task do you want to complete: \n")

    if selected_task.isdigit() and 1 <= int(selected_task) <= len(self.tasks):
      index = int(selected_task) - 1

      self.tasks[index].completed = True

  def delete_completed_task(self) -> None:
    self.clear()

    self.tasks[:] = [task for task in self.tasks if not task.completed]

    print("Completed tasks removed")
    return
