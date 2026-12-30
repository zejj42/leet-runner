"""The version: the release in pyproject.toml, and in a git clone the commit it is at. 1.0.0, or 1.0.0 (df4583d)"""

from __future__ import annotations

import subprocess
import tomllib
from pathlib import Path

from .paths import ROOT


def release(root: Path = ROOT) -> str:
    return tomllib.loads((root / "pyproject.toml").read_text())["project"]["version"]


def version(root: Path = ROOT) -> str:
    if not (root / ".git").exists():
        return release(root)
    try:
        commit = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True,
                                         stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return release(root)
    return f"{release(root)} ({commit})"
