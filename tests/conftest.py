"""No test reads or writes your real workspace: each gets an empty one of its own."""

import pytest


@pytest.fixture(autouse=True)
def workspace(tmp_path_factory, monkeypatch):
    folder = tmp_path_factory.mktemp("workspace")
    for module in ("paths", "catalog", "cli", "vscode"):
        monkeypatch.setattr(f"leetkit.{module}.WORKSPACE", folder)
    monkeypatch.setattr("leetkit.journal.PATH", folder / "journal.jsonl")
    monkeypatch.setattr("leetkit.progress.PATH", folder / "progress.json")
    monkeypatch.setattr("leetkit.notice.PATH", folder / "update_check.json")
    monkeypatch.setenv("LEET_HOME", str(folder))                                     # for what a test starts as a process
    monkeypatch.setenv("LEET_TALLY", "cjk")                                          # whatever terminal runs the tests
    return folder


@pytest.fixture
def journal_file(workspace):
    return workspace / "journal.jsonl"
