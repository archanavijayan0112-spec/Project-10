# TaskFlow CLI

TaskFlow CLI is a small Python command-line app for managing tasks from the terminal.
It stores tasks locally in JSON, supports priorities and due dates, and includes tests,
linting, packaging metadata, and a GitHub Actions workflow.

## Features

- Add tasks with optional priority and due date
- List all tasks or only pending/completed tasks
- Mark tasks as completed
- Delete tasks
- Local JSON storage in your user data directory
- Fully tested core task manager

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
taskflow add "Finish GitHub README" --priority high --due 2026-07-01
taskflow list
```

On macOS/Linux, activate the environment with:

```bash
source .venv/bin/activate
```

## Commands

```bash
taskflow add "Write project docs" --priority medium --due 2026-07-01
taskflow list
taskflow list --status pending
taskflow done 1
taskflow delete 1
```

## Development

```bash
pip install -e ".[dev]"
pytest
ruff check .
```

## Project Structure

```text
TaskFlow CLI/
├── src/taskflow/
│   ├── cli.py
│   ├── manager.py
│   └── storage.py
├── tests/
├── .github/workflows/ci.yml
├── pyproject.toml
└── README.md
```

## License

MIT
