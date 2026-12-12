from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from app.core import App


@dataclass
class Task:
  name: str
  description: str
  completed: bool = False


@dataclass
class MenuTab:
  title: str
  run: Callable[[App], None]
