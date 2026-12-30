"""leet update: the newest kit and problems, by way of whatever installed them, and then what is new."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

from . import vscode
from .paths import PROBLEMS_DIR, ROOT, is_clone, is_homebrew
from .version import version


def update(facts: dict) -> int:
    if is_clone():
        return _update_clone(facts)
    if is_homebrew():
        return _update_with_homebrew(facts)
    raise LookupError("This copy came from neither git clone nor Homebrew, so it cannot update itself.")


def _update_clone(facts: dict) -> int:
    """There is nothing to build: the kit runs from its source. A cases.json you changed in the clone is set aside
    and put back by --autostash."""
    had, was, version_was = _folders(), _commit(), version(ROOT)
    pull = subprocess.run(["git", "-C", str(ROOT), "pull", "--ff-only", "--autostash"], capture_output=True, text=True)
    if pull.returncode != 0:
        print(f"Not updated. git says:\n\n{(pull.stderr or pull.stdout).strip()}")
        return 1
    if _commit() == was:
        print(f"Already up to date, at {version_was}.")
        return 0
    changes = subprocess.check_output(["git", "-C", str(ROOT), "log", "--reverse", "--format=%s", f"{was}..HEAD"], text=True).splitlines()
    facts["changes"] = changes
    _say_updated(version_was, facts)
    print("\nWhat changed:")
    for change in changes:
        print(f"  · {change}")
    _say_new_problems(had, facts)
    return _setup_again()


def _update_with_homebrew(facts: dict) -> int:
    """ROOT is the address that stays the same (see paths.py), so after the upgrade it holds the new version."""
    brew = shutil.which("brew")
    if brew is None:
        raise LookupError("Homebrew installed this copy, but its brew command is not on your PATH.")
    had, version_was = _folders(), version(ROOT)
    # `brew upgrade` alone looks for new versions once a day at most. The folder this runs in is the old version's,
    # which Homebrew removes, so its commands are run from another.
    for command in (["update", "--quiet"], ["upgrade", "leet-runner"]):
        code = subprocess.call([brew, *command], cwd=Path.home())
        if code != 0:
            print(f"Not updated: brew {command[0]} did not succeed.")
            return code
    if version(ROOT) == version_was:
        print(f"Already up to date, at {version_was}.")
        return 0
    _say_updated(version_was, facts)
    _say_new_problems(had, facts)
    return _setup_again() if vscode.is_ready() else 0


def _say_updated(version_was: str, facts: dict) -> None:
    facts.update(was=version_was, now=version(ROOT))
    print(f"Updated  {version_was} → {version(ROOT)}")


def _say_new_problems(had: set[str], facts: dict) -> None:
    new = sorted(_folders() - had)
    facts["new_problems"] = new
    if new:                                                 # "problems" alone would read as trouble
        print("\nProblems added to the set:")
        for title, slug in _titles(new):
            print(f"  · {title}     leet read {slug}")


def _setup_again() -> int:
    """For whatever the new version's setup has learnt to do. In a process of its own, which runs the new code, and from
    another folder: the one this runs in may have been the old version's, which Homebrew has removed by now."""
    return subprocess.call([str(ROOT / "leet"), "setup"], stdout=subprocess.DEVNULL, cwd=Path.home())


def _commit() -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True).strip()


def _folders() -> set[str]:
    return {path.name for path in PROBLEMS_DIR.iterdir() if path.is_dir() and (path / "cases.json").exists()}


def _titles(folders: list[str]) -> list[tuple[str, str]]:
    """Titles of the new problems, read by the new code: this process still runs the old kit."""
    script = ("import json, sys; from leetkit.catalog import find; "
              "print(json.dumps([[find(f).title, find(f).slug] for f in sys.argv[1:]]))")
    out = subprocess.run([sys.executable, "-c", script, *folders], capture_output=True, text=True, cwd=ROOT)
    return json.loads(out.stdout) if out.returncode == 0 else [(f, f) for f in folders]
