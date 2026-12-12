# Lista de Tarefas

Gerenciador de lista de tarefas de linha de comando, escrito em Python.
Foi o primeiro projeto feito para aprender a programar em Python.

## Como executar

```bash
python main.py
```

Requer Python 3.10 ou superior (usa sintaxe de tipos como `int | None`).
O projeto não possui dependências externas.

## Funcionalidades

- Listar todas as tarefas
- Adicionar uma tarefa (título + descrição)
- Visualizar os detalhes de uma tarefa
- Atualizar uma tarefa
- Marcar uma tarefa como concluída
- Remover todas as tarefas concluídas
- As tarefas são salvas em `tasks.json` e recarregadas ao abrir o programa

## Estrutura

```
main.py                 Ponto de entrada do aplicativo
app/
  core.py               App: estado global e laço principal de navegação
  models.py             Modelo de dados (Task)
  navigation.py         Enum Screen (telas do aplicativo)
  repository.py         TaskRepository: regras de negócio + persistência
  storage.py            Leitura/escrita do JSON
  ui.py                 Funções auxiliares de entrada e exibição
  screens/              Uma tela por arquivo (menu, lista, visualizar, etc.)
```

## Arquitetura

O aplicativo é uma pequena máquina de estados:

- `App` guarda o estado (tarefas e tela atual) e, no laço principal,
  chama a função `run()` da tela atual repetidamente.
- Cada tela decide qual será a próxima atribuindo `app.current_screen`.
  O programa encerra quando a tela atual vira `None`.
- A camada de dados (`TaskRepository` + `storage`) é separada das telas,
  que cuidam apenas de ler o teclado e imprimir informação na tela.
