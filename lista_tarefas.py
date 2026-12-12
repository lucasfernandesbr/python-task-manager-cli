from dataclasses import dataclass
from typing import Callable


@dataclass
class Task:
    name: str
    description: str = ""
    completed: bool = False


@dataclass
class MenuTab:
    index: int
    title: str
    run: Callable[[], None]


tasks: list[Task] = []

current_tab: int | None = 1

menus_tabs: list[MenuTab] = [
    MenuTab(index=1, title="Main Menu", run=main_menu),
    MenuTab(index=2, title="Tasks Menu", run=list_tasks),
]

def main_menu():
    global current_tab

    while True:
        print("\n Menu do gerenciador de lista de tarefas:")

        print("1. Adicionar tarefa")
        print("2. Ver todas tarefas")
        print("3. Atualizar tarefa")
        print("4. Completar tarefa")
        print("5. Deletar tarefas completadas")
        print("0. Sair")

        menu_option = int(input("Digite a sua escolha: "))

        if menu_option is not menu

        if menu_option == 2:
            current_tab = 2
            break

        if menu_option == 0:
            current_tab = None
            break

    print("Programa finalizado")


def add_task(tasks, task_name: str):
    task: Task = Task(name=task_name)

    tasks.append(task)


def open_task(task_index: int):
    return print(tasks[task_index - 1])


def list_tasks():
    while True:
        print("\n Tarefas:")

        for index, _ in enumerate[Task](tasks):
            return print(tasks[index])

        menu_option = input("Selecione uma tarefa para abrir: ")

        if menu_option == "0":
            break

    return


def update_task():
    return


def finish_task():
    return


def delete_task():
    return


while current_tab is not None:
    menus_tabs[current_tab - 1].run()
