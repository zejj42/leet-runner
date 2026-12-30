"""Every command as you run it: the real `leet`, started from a shell, in an install of its own.

By default that is a copy of this repo standing in for a git clone. With LEET_COMMAND=/path/to/leet the same tests run
against what is installed there, which is how a Homebrew install is tested (.github/workflows/tests.yml)."""

import json
import os
import pty
import select
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
INSTALLED = os.environ.get("LEET_COMMAND")

TWO_SUM = """
class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for index, number in enumerate(nums):
            if target - number in seen:
                return [seen[target - number], index]
            seen[number] = index
"""


@pytest.fixture(scope="module")
def command(tmp_path_factory):
    if INSTALLED:
        return Path(INSTALLED)
    clone = tmp_path_factory.mktemp("clone")
    for name in ("leetkit", "problems", "vscode"):
        shutil.copytree(REPO / name, clone / name, ignore=shutil.ignore_patterns("__pycache__", "solution.py"))
    for name in ("leet", "problems.json", "pyproject.toml"):
        shutil.copy(REPO / name, clone / name)
    (clone / ".git").mkdir()
    return clone / "leet"


@pytest.fixture
def leet(command, tmp_path):
    """Runs `leet ...` with a home, a workspace and programs of its own. `leet.started` is what those programs got."""
    programs, log = tmp_path / "programs", tmp_path / "started"
    programs.mkdir()
    for name in ("nvim", "code", "brew"):
        (programs / name).write_text(f'#!/bin/sh\necho "{name} $*" >> "{log}"\n')
        (programs / name).chmod(0o755)
    environment = {**os.environ, "HOME": str(tmp_path), "LEET_HOME": str(tmp_path / "leet"), "LEET_TALLY": "cjk", "PYTHONIOENCODING": "utf-8",
                   "PATH": f"{programs}{os.pathsep}{os.environ['PATH']}"}
    for name in ("SSH_CONNECTION", "LEET_NO_UPDATE_CHECK"):
        environment.pop(name, None)
    if not INSTALLED:
        environment["LEET_PYTHON"] = sys.executable

    def run(*words, answer="", exits=0):
        done = subprocess.run([command, *words], input=answer, capture_output=True, text=True, env=environment, cwd=tmp_path)
        assert done.returncode == exits, done.stdout + done.stderr
        return done.stdout + done.stderr

    def run_in_a_terminal(*words, **variables):
        """Reads while the command runs: a terminal nobody reads from fills up, and the command waits for good."""
        ours, theirs = pty.openpty()
        running = subprocess.Popen([command, *words], stdin=theirs, stdout=theirs, stderr=theirs, env={**environment, **variables}, cwd=tmp_path)
        os.close(theirs)
        said = b""
        try:
            while select.select([ours], [], [], 20)[0]:
                try:
                    part = os.read(ours, 4096)
                except OSError:                             # how Linux says that the command has ended
                    break
                if not part:                                # and macOS
                    break
                said += part
            assert running.wait(timeout=20) == 0, said.decode()
            return said.decode()
        finally:
            running.kill()
            os.close(ours)
    run.in_a_terminal = run_in_a_terminal
    run.solution = tmp_path / "leet" / "001_two_sum" / "solution.py"
    run.started = lambda: log.read_text() if log.exists() else ""
    run.home = tmp_path
    return run


def test_looking_around(leet):
    assert "usage: leet" in leet() and "usage: leet" in leet("--help")
    assert leet("--version").startswith("leet-runner 1.")
    assert "001     Two Sum" in leet("list")
    assert "Two Sum" in leet("read", "two-sum")
    assert "unknown" in leet("nonsense", exits=2) or "usage" in leet("nonsense", exits=2)


def test_solving_a_problem_and_clearing_it_again(leet):
    assert "Not started" in leet("check", "1")
    assert "raise NotImplementedError" in leet.solution.read_text()
    leet("code", "two", "sum")
    assert leet.started() == "nvim solution.py\n"

    leet.solution.write_text(TWO_SUM)
    assert "Accepted" in leet("check", "two-sum") and "一  001" in leet("list")
    assert "Left as it is" in leet("reset", "two-sum", answer="n\n", exits=1) and leet.solution.read_text() == TWO_SUM
    leet("reset", "two-sum", answer="y\n")
    assert "Not started" in leet("check", "two-sum") and "一  001" in leet("list")                # the solve stays

    leet.solution.write_text("class Solution:\n    def twoSum(self, nums, target): return []\n")
    assert "Wrong Answer" in leet("check", "two-sum", exits=1)
    leet("startover", "--all", answer="y\n")
    assert "Not started" in leet("check", "two-sum") and "0 of " in leet("list")


def test_open_gets_vs_code_ready_the_first_time_and_its_python_judges(leet):
    leet("open", "two-sum")
    opened = leet.started().splitlines()[-1]
    assert opened.startswith(f"code {leet.home / 'leet'} ") and opened.endswith(str(leet.solution)) and "README.md" in opened
    leet.solution.write_text(TWO_SUM)
    run = subprocess.run([leet.home / "leet" / ".venv" / "bin" / "python", leet.solution], capture_output=True, text=True,
                         env={**os.environ, "LEET_HOME": str(leet.home / "leet")})
    assert "Two Sum   Accepted" in run.stdout, run.stdout + run.stderr


def test_setup_links_the_command_only_where_homebrew_has_not(leet, command):
    assert "Ready" in leet("setup")
    link = leet.home / ".local" / "bin" / "leet"
    assert (leet.home / "leet" / ".vscode" / "settings.json").exists()
    assert not link.exists() if INSTALLED else link.resolve() == command.resolve()


@pytest.mark.skipif(not INSTALLED, reason="a clone's update is tested on a repo of its own, in test_update.py")
def test_update_goes_through_homebrew(leet):
    assert "Already up to date" in leet("update")
    assert leet.started() == "brew update --quiet\nbrew upgrade leet-runner\n"


def test_a_newer_version_is_announced_in_a_terminal_only(leet):
    known = leet.home / "leet" / "update_check.json"
    known.parent.mkdir()
    known.write_text(json.dumps({"latest": "99.0.0"}))
    assert "leet-runner 99.0.0 is out" in leet.in_a_terminal("--version")
    assert "99.0.0" not in leet.in_a_terminal("--version", LEET_NO_UPDATE_CHECK="1")
    assert "99.0.0" not in leet("--version")


@pytest.mark.skipif(not INSTALLED, reason="asks GitHub")
def test_the_newest_version_is_looked_up_in_the_background(leet):
    leet.in_a_terminal("--version")
    known = leet.home / "leet" / "update_check.json"
    until = time.monotonic() + 30
    while (found := json.loads(known.read_text())) == {} and time.monotonic() < until:
        time.sleep(0.2)
    assert list(found) == ["latest"], found
