from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
  from app.core import App


def run(app: App) -> None:
  while True:
    print("\nMenu do gerenciador de lista de tarefas:")

    print("1. Ver todas tarefas")
    print("2. Abrir tarefa")
    print("3. Adicionar tarefa")
    print("4. Completar tarefa")
    print("5. Deletar tarefas completadas")
    print("0. Sair")

    menu_option = int(input("Digite a sua escolha: "))

    if menu_option == 0:
      app.current_tab = None
      break

    if menu_option not in (1, 2, 3, 4, 5):
      return

    if menu_option == 1:
      app.current_tab = 2
      app.clear()
      break

    if menu_option == 2:
      app.current_tab = 3
      app.clear()
      break

    if menu_option == 3:
      app.current_tab = 4
      app.clear()
      break

    if menu_option == 4:
      app.complete_task()
      return

    if menu_option == 5:
      app.delete_completed_task()
      return
