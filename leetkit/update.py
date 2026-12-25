"""leet update, for a git clone: pull, say what changed, and set up again. Homebrew updates its own installs."""

from __future__ import annotations

import json
import subprocess
import sys

from .paths import PROBLEMS_DIR, ROOT, is_clone
from .version import version


def update(facts: dict) -> int:
    """There is nothing to build: the kit runs from its source. After the pull, setup is run once more, by the new
    code, for whatever that setup has learnt to do. A cases.json you changed in the clone is set aside and put back
    by --autostash."""
    if not is_clone():
        raise LookupError("Homebrew installed this copy and updates it:  brew upgrade leet-runner")
    had, was, version_was = _folders(), _commit(), version(ROOT)
    pull = subprocess.run(["git", "-C", str(ROOT), "pull", "--ff-only", "--autostash"], capture_output=True, text=True)
    if pull.returncode != 0:
        print(f"Not updated. git says:\n\n{(pull.stderr or pull.stdout).strip()}")
        return 1
    if _commit() == was:
        print(f"Already up to date, at {version_was}.")
        return 0
    new = sorted(_folders() - had)
    changes = subprocess.check_output(["git", "-C", str(ROOT), "log", "--reverse", "--format=%s", f"{was}..HEAD"], text=True).splitlines()
    facts.update(was=version_was, now=version(ROOT), new_problems=new, changes=changes)
    print(f"Updated  {version_was} → {version(ROOT)}\n\nWhat changed:")
    for change in changes:
        print(f"  · {change}")
    if new:                                                 # "problems" alone would read as trouble
        print("\nProblems added to the set:")
        for title, slug in _titles(new):
            print(f"  · {title}     leet read {slug}")
    return _setup_again()


def _setup_again() -> int:
    return subprocess.call([str(ROOT / "leet"), "setup"], stdout=subprocess.DEVNULL)     # a new process: the new code


def _commit() -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "--short", "HEAD"], text=True).strip()


def _folders() -> set[str]:
    return {path.name for path in PROBLEMS_DIR.iterdir() if path.is_dir() and (path / "cases.json").exists()}


def _titles(folders: list[str]) -> list[tuple[str, str]]:
    """Titles of freshly pulled problems, read by the freshly pulled code: this process still runs the old kit."""
    script = ("import json, sys; from leetkit.catalog import find; "
              "print(json.dumps([[find(f).title, find(f).slug] for f in sys.argv[1:]]))")
    out = subprocess.run([sys.executable, "-c", script, *folders], capture_output=True, text=True, cwd=ROOT)
    return json.loads(out.stdout) if out.returncode == 0 else [(f, f) for f in folders]
