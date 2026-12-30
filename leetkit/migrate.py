"""Moves your work to where this version looks for it, the first time it runs. Before 1.0 it was kept inside the clone,
and until 1.5.0 the folders of the off-list problems were named by LeetCode id: lc0904_fruit_into_baskets.

Nothing in the workspace is ever overwritten: what is already there wins, and the older file stays where it was.
"""

from __future__ import annotations

import shutil
import sys
from pathlib import Path

from . import paths
from .catalog import all_problems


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


def rename_off_list_folders() -> None:
    old_folders = sorted(paths.WORKSPACE.glob("lc[0-9][0-9][0-9][0-9]_*"))
    names = {f"lc{p.leetcode_id:04d}_{p.slug.replace('-', '_')}": p.folder.name for p in all_problems() if p.off_list} if old_folders else {}
    for old in old_folders:
        new = old.with_name(names.get(old.name, old.name))
        if new == old:
            continue
        # On stderr, which `leet update` lets through from the setup it runs.
        if new.exists():
            print(f"leet: {old} is no longer used, but was left there, because {new.name} exists too", file=sys.stderr)
        else:
            old.rename(new)
            print(f"Moved {old} to {new.name}", file=sys.stderr)


def _move(old: Path, new: Path) -> None:
    if old.exists() and not new.exists():
        new.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(old, new)
        print(f"Moved {old.relative_to(paths.ROOT)} to {new}")
