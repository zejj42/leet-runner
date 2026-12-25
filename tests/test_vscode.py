"""The workspace as VS Code finds it: a Python that judges, and settings that stay yours."""

import subprocess

from leetkit import vscode
from leetkit.catalog import find, start


def test_the_workspace_python_judges_a_solution_and_your_settings_survive_a_repair(workspace, monkeypatch):
    monkeypatch.setattr("leetkit.colours.install", lambda: False)            # not into the real VS Code
    vscode.prepare()
    start(find("two-sum"))
    run = subprocess.run([workspace / ".venv" / "bin" / "python", find("two-sum").solution], capture_output=True, text=True)
    assert "Two Sum   Not started" in run.stdout, run.stderr

    settings = workspace / ".vscode" / "settings.json"
    settings.write_text("mine")
    vscode.prepare()
    assert settings.read_text() == "mine"
