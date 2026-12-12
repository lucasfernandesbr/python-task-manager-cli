from __future__ import annotations

import os

from app.navigation import Screen
from app.repository import TaskRepository
from app.screens import add_task, main_menu, task, task_list, update_task


class App:
    def __init__(self) -> None:
        self.repository = TaskRepository()

        self.current_screen: Screen | None = Screen.MAIN_MENU
        self.current_task_index: int | None = None

        self._screens = {
            Screen.MAIN_MENU: main_menu.run,
            Screen.TASK_LIST: task_list.run,
            Screen.TASK_VIEW: task.run,
            Screen.ADD_TASK: add_task.run,
            Screen.UPDATE_TASK: update_task.run,
        }

    @property
    def tasks(self):
        return self.repository.tasks

    def clear(self) -> None:
        os.system("cls" if os.name == "nt" else "clear")

    def run(self) -> None:
        while self.current_screen is not None:
            self._screens[self.current_screen](self)

        print("Goodbye!")
