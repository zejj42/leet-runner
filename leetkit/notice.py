"""The line that says a newer leet-runner is out, printed after a command until you update.

A command never waits for the network: it reads update_check.json, in the workspace, and when that is a day old starts
this module as a process of its own to renew it, for the commands after it.

    {"latest": "1.5.0"}         and "fault", when the lookup failed for a reason that will not pass by itself

The version comes from the Homebrew formula, the last thing a release changes: once it is there, `leet update` gets it,
in a clone too. Only a person at a terminal is told, or looked up for. LEET_NO_UPDATE_CHECK=1 turns all of it off.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time

from .paths import ROOT, WORKSPACE, is_clone, is_homebrew
from .version import release

PATH = WORKSPACE / "update_check.json"
FORMULA = "https://raw.githubusercontent.com/zejj42/homebrew-tap/HEAD/Formula/leet-runner.rb"
DAY = 24 * 60 * 60


def announce(command: str) -> None:
    """`command` is the one that just ran. After `leet update` there is nothing to add."""
    if command == "update" or not _wanted():
        return
    try:
        last, due = _read(), _is_due()
    except (OSError, ValueError) as problem:                # damaged from outside: a new lookup replaces it
        _say(f"leet: {PATH} is unreadable, and is made anew: {problem}")
        last, due = {}, True
    if "latest" in last and _number(last["latest"]) > _number(release()):
        _say(f"\033[33mleet-runner {last['latest']} is out, you have {release()}.  leet update\033[0m")
    if "fault" in last:
        _say(f"leet: the last lookup of the newest version failed: {last['fault']}")
    if due:
        try:
            _write(last)                                    # first, so that the next one is a day away whatever happens
            subprocess.Popen([sys.executable, "-m", "leetkit.notice"], cwd=ROOT, start_new_session=True,
                             stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except OSError as problem:
            _say(f"leet: the newest version cannot be looked up: {problem}")


def look_up() -> None:
    """Nobody sees this process, so whatever goes wrong is written down for the next command to tell."""
    import re                                               # here, so that commands do not wait for them to load
    import urllib.request
    found = {name: value for name, value in _read().items() if name == "latest"}
    try:
        if urllib.request.getproxies().get("https", "").startswith("socks"):
            raise ValueError("https_proxy is a SOCKS proxy, which Python cannot use")
        with urllib.request.urlopen(FORMULA, timeout=10) as response:
            version = re.search(r"/v(\d+(?:\.\d+)*)\.tar\.gz", response.read().decode())
        if version is None:
            raise ValueError("it names no version")
        found["latest"] = version[1]
    except Exception as problem:
        if not _will_pass(problem):
            found["fault"] = f"{FORMULA}: {str(problem) or type(problem).__name__}"
    _write(found)


def _will_pass(problem: Exception) -> bool:
    """Being offline, or GitHub having a bad moment. Missing certificates and a proxy that refuses do not pass."""
    import errno
    import http.client
    import re
    import socket
    import ssl
    import urllib.error
    cause = getattr(problem, "reason", problem)             # urllib wraps what happened in an error of its own
    refused_by_proxy = re.match(r"Tunnel connection failed: (\d+)", str(cause))
    if refused_by_proxy or isinstance(problem, urllib.error.HTTPError):
        status = int(refused_by_proxy[1]) if refused_by_proxy else problem.code
        return status in (408, 429) or status >= 500
    return (isinstance(cause, (ConnectionError, TimeoutError, socket.gaierror, ssl.SSLEOFError, http.client.IncompleteRead))
            or getattr(cause, "errno", None) in (errno.ENETUNREACH, errno.EHOSTUNREACH, errno.ENETDOWN, errno.EHOSTDOWN))


def _wanted() -> bool:
    return (not os.environ.get("LEET_NO_UPDATE_CHECK") and _at_a_terminal()
            and (is_clone() or is_homebrew()))              # any other copy cannot update itself


def _at_a_terminal() -> bool:
    return all(stream is not None and stream.isatty() for stream in (sys.stdout, sys.stderr))   # None: closed, 2>&-


def _say(line: str) -> None:
    print(f"\n{line}", file=sys.stderr)


def _number(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))  # 1.10.0 is newer than 1.9.0


def _is_due() -> bool:
    """A day after the file was last written; also when that lies ahead, on a clock that has been corrected since."""
    return not PATH.exists() or abs(time.time() - PATH.stat().st_mtime) >= DAY


def _read() -> dict[str, str]:
    """ValueError when it is not what a lookup writes."""
    if not PATH.exists():
        return {}
    found = json.loads(PATH.read_text())
    if not isinstance(found, dict) or not all(isinstance(value, str) for value in found.values()):
        raise ValueError("not a lookup's result")
    _number(found.get("latest", "0"))
    return found


def _write(found: dict[str, str]) -> None:
    """In one step, so that a command running at the same moment never reads half a file."""
    PATH.parent.mkdir(parents=True, exist_ok=True)
    unfinished = PATH.with_suffix(f".{os.getpid()}")
    try:
        unfinished.write_text(json.dumps(found) + "\n")
        unfinished.replace(PATH)
    finally:
        unfinished.unlink(missing_ok=True)


if __name__ == "__main__":
    look_up()
