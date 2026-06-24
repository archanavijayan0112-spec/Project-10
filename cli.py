from __future__ import annotations

import argparse
from datetime import date
from pathlib import Path

from taskflow.manager import Priority, TaskManager
from taskflow.storage import default_storage_path


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="taskflow",
        description="Manage a simple local task list from the command line.",
    )
    parser.add_argument(
        "--data-file",
        type=Path,
        default=default_storage_path(),
        help="Path to the JSON file used for task storage.",
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add a new task.")
    add_parser.add_argument("title", help="Task title.")
    add_parser.add_argument(
        "--priority",
        choices=[priority.value for priority in Priority],
        default=Priority.MEDIUM.value,
        help="Task priority.",
    )
    add_parser.add_argument("--due", type=parse_due_date, help="Due date in YYYY-MM-DD format.")

    list_parser = subparsers.add_parser("list", help="List tasks.")
    list_parser.add_argument(
        "--status",
        choices=["all", "pending", "completed"],
        default="all",
        help="Which tasks to show.",
    )

    done_parser = subparsers.add_parser("done", help="Mark a task as completed.")
    done_parser.add_argument("task_id", type=int, help="ID of the task to complete.")

    delete_parser = subparsers.add_parser("delete", help="Delete a task.")
    delete_parser.add_argument("task_id", type=int, help="ID of the task to delete.")

    return parser


def parse_due_date(value: str) -> date:
    try:
        return date.fromisoformat(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("Due date must use YYYY-MM-DD format.") from exc


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    manager = TaskManager(args.data_file)

    if args.command == "add":
        task = manager.add_task(
            title=args.title,
            priority=Priority(args.priority),
            due_date=args.due,
        )
        print(f"Added task #{task.id}: {task.title}")
        return 0

    if args.command == "list":
        tasks = manager.list_tasks(status=args.status)
        if not tasks:
            print("No tasks found.")
            return 0

        for task in tasks:
            state = "done" if task.completed else "todo"
            due = f", due {task.due_date.isoformat()}" if task.due_date else ""
            print(f"#{task.id} [{state}] {task.title} ({task.priority.value}{due})")
        return 0

    if args.command == "done":
        task = manager.complete_task(args.task_id)
        print(f"Completed task #{task.id}: {task.title}")
        return 0

    if args.command == "delete":
        task = manager.delete_task(args.task_id)
        print(f"Deleted task #{task.id}: {task.title}")
        return 0

    parser.error("Unknown command.")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
