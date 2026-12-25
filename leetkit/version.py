"""The version: the release in pyproject.toml, and in a git clone the commit it is at. 1.0.0, or 1.0.0 (df4583d)"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

from .paths import ROOT


def version(root: Path = ROOT) -> str:
    # Read by hand: tomllib only exists from Python 3.11 on.
    found = re.search(r'^version\s*=\s*"([^"]+)"', (root / "pyproject.toml").read_text(), flags=re.M)
    release = found.group(1) if found else "unknown"
    if not (root / ".git").exists():
        return release
    try:
        commit = subprocess.check_output(["git", "-C", str(root), "rev-parse", "--short", "HEAD"], text=True,
                                         stderr=subprocess.DEVNULL).strip()
    except (OSError, subprocess.CalledProcessError):
        return release
    return f"{release} ({commit})"
