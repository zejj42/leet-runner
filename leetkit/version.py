"""The version: the release in pyproject.toml, and in a git clone the commit it is at. 1.0.0, or 1.0.0 (df4583d)"""

from __future__ import annotations

import subprocess
import tomllib
from pathlib import Path

from .paths import ROOT


def version(root: Path = ROOT) -> str:
    release = tomllib.loads((root / "pyproject.toml").read_text())["project"]["version"]
    if not (root / ".git").exists():
        return release
    try:
        commit = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True,
                                         stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return release
    return f"{release} ({commit})"
