"""The line that says a newer leet-runner is out, printed after a command until you update.

A command never waits for the network: it reads update_check.json, in the workspace, and when that is a day old starts
this module as a process of its own to renew it, for the commands after it.

    {"checked": "2026-12-30T09:12:44", "latest": "1.5.0"}

The version comes from the Homebrew formula, the last thing a release changes: once it is there, `leet update` gets it,
in a clone too. Only a person at a terminal is told, or checked for. LEET_NO_UPDATE_CHECK=1 turns all of it off.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timedelta

from .paths import ROOT, WORKSPACE, is_clone, is_homebrew
from .version import release

PATH = WORKSPACE / "update_check.json"
FORMULA = "https://raw.githubusercontent.com/zejj42/homebrew-tap/HEAD/Formula/leet-runner.rb"
EVERY = timedelta(days=1)


def announce(command: str) -> None:
    """`command` is the one that just ran. After `leet update` there is nothing to add."""
    if command == "update" or not _wanted():
        return
    last = _read()
    if "broken" in last:
        print(f"\nleet: cannot tell whether a newer version is out: {last['broken']}", file=sys.stderr)
    elif "latest" in last and _number(last["latest"]) > _number(release()):
        print(f"\n\033[33mleet-runner {last['latest']} is out, you have {release()}.  leet update\033[0m", file=sys.stderr)
    if "checked" not in last or datetime.now() - datetime.fromisoformat(last["checked"]) >= EVERY:
        subprocess.Popen([sys.executable, "-m", "leetkit.notice"], cwd=ROOT, start_new_session=True,
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def check() -> None:
    """Being offline is no fault: what was known stays, and the next check is a day later. A formula that is gone, or
    has no version in it, is one, and is told."""
    import re                                               # here, so that commands do not wait for them to load
    import urllib.error
    import urllib.request
    found = {"checked": datetime.now().isoformat(timespec="seconds")}
    if "latest" in (before := _read()):
        found["latest"] = before["latest"]
    try:
        with urllib.request.urlopen(FORMULA, timeout=10) as response:
            formula = response.read().decode()
    except OSError as problem:                              # urllib's own errors are OSErrors too
        gone = isinstance(problem, urllib.error.HTTPError) and problem.code == 404
        found["broken" if gone else "unreachable"] = f"{FORMULA}: {problem}"
    else:
        if version := re.search(r"/v(\d+(?:\.\d+)*)\.tar\.gz", formula):
            found["latest"] = version[1]
        else:
            found["broken"] = f"{FORMULA} names no version"
    _write(found)


def _wanted() -> bool:
    return (not os.environ.get("LEET_NO_UPDATE_CHECK") and _at_a_terminal()
            and (is_clone() or is_homebrew()))              # any other copy cannot update itself


def _at_a_terminal() -> bool:
    return sys.stdout.isatty() and sys.stderr.isatty()      # neither in a script, nor piped somewhere


def _number(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))  # 1.10.0 is newer than 1.9.0


def _read() -> dict:
    return json.loads(PATH.read_text()) if PATH.exists() else {}


def _write(found: dict) -> None:
    """In one step, so that a command running at the same moment never reads half a file."""
    PATH.parent.mkdir(parents=True, exist_ok=True)
    unfinished = PATH.with_suffix(f".{os.getpid()}")
    unfinished.write_text(json.dumps(found) + "\n")
    unfinished.replace(PATH)


if __name__ == "__main__":
    check()
