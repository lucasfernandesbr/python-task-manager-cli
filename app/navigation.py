from __future__ import annotations

from enum import Enum, auto


class Screen(Enum):
    MAIN_MENU = auto()
    TASK_LIST = auto()
    TASK_VIEW = auto()
    ADD_TASK = auto()
    UPDATE_TASK = auto()
