from __future__ import annotations

from datetime import date

import pytest

from taskflow.manager import Priority, TaskManager


def test_add_task_persists_task(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    task = manager.add_task("Ship the project", priority=Priority.HIGH, due_date=date(2026, 7, 1))

    assert task.id == 1
    assert task.title == "Ship the project"
    assert task.priority is Priority.HIGH
    assert manager.list_tasks() == [task]


def test_add_task_rejects_empty_title(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    with pytest.raises(ValueError, match="cannot be empty"):
        manager.add_task("   ")


def test_list_tasks_filters_by_status(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")
    first = manager.add_task("Pending task")
    second = manager.add_task("Completed task")
    manager.complete_task(second.id)

    assert manager.list_tasks(status="pending") == [first]
    assert manager.list_tasks(status="completed")[0].id == second.id


def test_complete_task_marks_task_done(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")
    task = manager.add_task("Review pull request")

    completed = manager.complete_task(task.id)

    assert completed.completed is True
    assert manager.list_tasks(status="completed") == [completed]


def test_complete_task_raises_for_missing_task(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")

    with pytest.raises(ValueError, match="#99"):
        manager.complete_task(99)


def test_delete_task_removes_task(tmp_path):
    manager = TaskManager(tmp_path / "tasks.json")
    task = manager.add_task("Delete me")

    deleted = manager.delete_task(task.id)

    assert deleted == task
    assert manager.list_tasks() == []
