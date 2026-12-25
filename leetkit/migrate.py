"""Before 1.0 your work was kept inside the clone. This moves it to the workspace, the first time a newer kit runs.

Nothing in the workspace is ever overwritten: what is already there wins, and the older file stays where it was.
"""

from __future__ import annotations

import shutil
from pathlib import Path

from . import paths


def bring_in_old_work() -> None:
    if not paths.is_clone() or paths.WORKSPACE.resolve() == paths.ROOT.resolve():
        return
    for name in ("progress.json", "journal.jsonl"):
        _move(paths.ROOT / name, paths.WORKSPACE / name)
    for solution in sorted(paths.PROBLEMS_DIR.glob("*/solution.py")):
        stub = paths.STUBS_DIR / f"{solution.parent.name}.py"
        if stub.exists() and solution.read_bytes() == stub.read_bytes():
            solution.unlink()                               # never written in: a new one is made when it is needed
        else:
            _move(solution, paths.WORKSPACE / solution.parent.name / "solution.py")


def _move(old: Path, new: Path) -> None:
    if old.exists() and not new.exists():
        new.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(old, new)
        print(f"Moved {old.relative_to(paths.ROOT)} to {new}")
