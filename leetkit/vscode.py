"""Makes the workspace a folder VS Code can judge in: ▶ and F5 on a solution.py, and a coloured verdict."""

from __future__ import annotations

import shutil
import subprocess
import venv
from pathlib import Path

from . import colours
from .paths import ROOT, VSCODE_DIR, WORKSPACE


def is_ready() -> bool:
    return _python().exists()


def prepare() -> None:
    """Safe to run again: it repairs what is missing and keeps the settings you changed."""
    if not is_ready():                                      # also when the Python it was made from has since been removed
        # Judging needs nothing but Python itself, so the environment is made without pip. That matters on Debian and
        # Ubuntu, where pip-in-a-venv is a separate package (python3-venv) that a fresh machine does not have.
        venv.create(WORKSPACE / ".venv", with_pip=False, clear=True)
    # A .pth file: its first line puts the kit on the path, its second runs at every start of this Python.
    (_site_packages() / "leetkit_autorun.pth").write_text(f"{ROOT}\nimport leetkit.autorun; leetkit.autorun.install()\n")
    settings = WORKSPACE / ".vscode"
    settings.mkdir(parents=True, exist_ok=True)
    for source in (VSCODE_DIR / "workspace").iterdir():
        if not (settings / source.name).exists():
            shutil.copyfile(source, settings / source.name)
    colours.install()                                       # only if VS Code is here; without it there is nothing to colour


def _python() -> Path:
    return WORKSPACE / ".venv" / "bin" / "python"


def _site_packages() -> Path:
    script = "import sysconfig; print(sysconfig.get_paths()['purelib'])"
    return Path(subprocess.check_output([str(_python()), "-c", script], text=True).strip())
