from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from enum import Enum
from pathlib import Path

from taskflow.storage import load_tasks, save_tasks


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass(frozen=True)
class Task:
    id: int
    title: str
    priority: Priority = Priority.MEDIUM
    due_date: date | None = None
    completed: bool = False

    @classmethod
    def from_dict(cls, data: dict[str, object]) -> Task:
        raw_due_date = data.get("due_date")
        return cls(
            id=int(data["id"]),
            title=str(data["title"]),
            priority=Priority(str(data.get("priority", Priority.MEDIUM.value))),
            due_date=date.fromisoformat(str(raw_due_date)) if raw_due_date else None,
            completed=bool(data.get("completed", False)),
        )

    def to_dict(self) -> dict[str, object]:
        return {
            "id": self.id,
            "title": self.title,
            "priority": self.priority.value,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "completed": self.completed,
        }


class TaskManager:
    def __init__(self, storage_path: Path) -> None:
        self.storage_path = storage_path

    def add_task(
        self,
        title: str,
        priority: Priority = Priority.MEDIUM,
        due_date: date | None = None,
    ) -> Task:
        cleaned_title = title.strip()
        if not cleaned_title:
            raise ValueError("Task title cannot be empty.")

        tasks = self._load()
        next_id = max((task.id for task in tasks), default=0) + 1
        task = Task(id=next_id, title=cleaned_title, priority=priority, due_date=due_date)
        tasks.append(task)
        self._save(tasks)
        return task

    def list_tasks(self, status: str = "all") -> list[Task]:
        tasks = sorted(self._load(), key=lambda task: (task.completed, task.id))
        if status == "pending":
            return [task for task in tasks if not task.completed]
        if status == "completed":
            return [task for task in tasks if task.completed]
        return tasks

    def complete_task(self, task_id: int) -> Task:
        tasks = self._load()
        updated_tasks: list[Task] = []
        completed_task: Task | None = None

        for task in tasks:
            if task.id == task_id:
                completed_task = Task(
                    id=task.id,
                    title=task.title,
                    priority=task.priority,
                    due_date=task.due_date,
                    completed=True,
                )
                updated_tasks.append(completed_task)
            else:
                updated_tasks.append(task)

        if completed_task is None:
            raise ValueError(f"Task #{task_id} was not found.")

        self._save(updated_tasks)
        return completed_task

    def delete_task(self, task_id: int) -> Task:
        tasks = self._load()
        remaining_tasks = [task for task in tasks if task.id != task_id]

        if len(remaining_tasks) == len(tasks):
            raise ValueError(f"Task #{task_id} was not found.")

        deleted_task = next(task for task in tasks if task.id == task_id)
        self._save(remaining_tasks)
        return deleted_task

    def _load(self) -> list[Task]:
        return [Task.from_dict(item) for item in load_tasks(self.storage_path)]

    def _save(self, tasks: list[Task]) -> None:
        save_tasks(self.storage_path, [task.to_dict() for task in tasks])
