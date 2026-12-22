# Task List (CLI)

> **Note:** I made the first commits of this project manually, without using Claude. Afterwards, I used Claude to understand what could be improved and to make those adjustments.

A command-line task manager. It was my first complete Python project.

## Learning path

This repository is **step 1 of 4** in my Python journey. Each project builds on what I learned in the previous one.

| Step | Project | What was new |
|---|---|---|
| **1** | **Task list (CLI)** (you are here) | Layered project, dataclasses and JSON persistence |
| 2 | [Turn-based game](https://github.com/lucasfernandesbr/turn-game) | Inheritance, encapsulation and tests with `unittest` |
| 3 | [Task API](https://github.com/lucasfernandesbr/flask-task-api) | Flask, REST, service layer and `pytest` |
| 4 | [Authentication API](https://github.com/lucasfernandesbr/flask-auth-api) | Database, sessions, roles, bcrypt and Docker |

- **Next step:** [Turn-based game](https://github.com/lucasfernandesbr/turn-game), focused on object-oriented programming and tests.

## What I practiced in this project

- A program organized with an entry point, packages and modules.
- `@dataclass` for the model and `Enum` for the screens.
- Type hints throughout the code.
- Repository pattern, separating the data from the screens.
- Tasks saved to JSON between runs.

## How to run

```bash
python main.py
```

Requires Python 3.10 or later (it uses type syntax such as `int | None`).
The project has no external dependencies.

## Features

- List all tasks
- Add a task (title + description)
- View the details of a task
- Update a task
- Mark a task as completed
- Remove all completed tasks
- Tasks are saved to `tasks.json` and reloaded when the program starts

## Structure

```
main.py                 Application entry point
app/
  core.py               App: global state and main navigation loop
  models.py             Data model (Task)
  navigation.py         Screen enum (application screens)
  repository.py         TaskRepository: business rules + persistence
  storage.py            JSON reading/writing
  ui.py                 Input and display helpers
  screens/              One screen per file (menu, list, view, etc.)
```

## Architecture

The application is a small state machine:

- `App` holds the state (tasks and current screen) and, in the main loop,
  repeatedly calls the `run()` function of the current screen.
- Each screen decides which one comes next by assigning `app.current_screen`.
  The program ends when the current screen becomes `None`.
- The data layer (`TaskRepository` + `storage`) is separate from the screens,
  which only read the keyboard and print information.

## What I took to the next projects

- The split into model, repository and storage returns in the [Task API](https://github.com/lucasfernandesbr/flask-task-api), now over HTTP.
- Automated tests were missing, and they arrived in the following project.
