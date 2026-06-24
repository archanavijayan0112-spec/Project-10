from __future__ import annotations

from taskflow.cli import main


def test_cli_add_and_list_task(tmp_path, capsys):
    data_file = tmp_path / "tasks.json"

    assert main(["--data-file", str(data_file), "add", "Write tests", "--priority", "high"]) == 0
    assert main(["--data-file", str(data_file), "list"]) == 0

    output = capsys.readouterr().out
    assert "Added task #1: Write tests" in output
    assert "#1 [todo] Write tests (high)" in output


def test_cli_done_task(tmp_path, capsys):
    data_file = tmp_path / "tasks.json"

    main(["--data-file", str(data_file), "add", "Publish repo"])
    assert main(["--data-file", str(data_file), "done", "1"]) == 0
    assert main(["--data-file", str(data_file), "list", "--status", "completed"]) == 0

    output = capsys.readouterr().out
    assert "Completed task #1: Publish repo" in output
    assert "#1 [done] Publish repo (medium)" in output
