"""Where things live. The kit and your work are kept apart, so that replacing one can never touch the other.

ROOT       what is installed: the code, the problems, the stubs. A git clone, or Homebrew's folder. Only read from.
WORKSPACE  what is yours: solutions, progress, journal. ~/leet, or wherever LEET_HOME says.

Homebrew installs every version in a folder of its own. LEET_ROOT, set by the formula, is the address that stays the
same from one version to the next, for what is written down and used later (the .pth file `leet setup` makes).
"""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(os.environ.get("LEET_ROOT") or Path(__file__).resolve().parent.parent)
PROBLEMS_DIR = ROOT / "problems"
STUBS_DIR = ROOT / "leetkit" / "stubs"          # each solution.py as it was before anyone wrote in it
VSCODE_DIR = ROOT / "vscode"

WORKSPACE = Path(os.environ.get("LEET_HOME") or "~/leet").expanduser()


def is_clone() -> bool:
    """A git clone updates itself and links its own command; a Homebrew install leaves both to Homebrew."""
    return (ROOT / ".git").exists()


def is_homebrew() -> bool:
    return "Cellar" in ROOT.resolve().parts                 # where Homebrew keeps everything it installs
