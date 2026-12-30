"""What makes ▶ work: running a problem's solution.py as a script judges it.

A solution.py holds only your class, so running it would do nothing. `leet setup` puts one line in the
virtual environment (a .pth file) that calls install() whenever Python starts. install() looks at what is
being run, and only if it is the solution.py of a problem in the workspace does it arrange for the judge to
run once the file has finished loading. Everything else Python does in this environment is left alone.
"""

from __future__ import annotations

import atexit
import sys
from pathlib import Path


_installed = False


def install() -> None:
    global _installed
    if _installed:                             # Python may read the .pth more than once as it starts
        return
    _installed = True
    try:
        script = Path(sys.argv[0]) if sys.argv and sys.argv[0] else None
        if script is None or script.name != "solution.py":
            return
        from .catalog import all_problems
        script = script.resolve()
        problem = next((p for p in all_problems() if p.solution.resolve() == script and p.folder.exists()), None)
        if problem is not None:
            atexit.register(_judge, problem)
    except Exception as error:                 # never get in the way of Python starting
        print(f"leet: this file cannot be judged. {error}", file=sys.stderr)


def _judge(problem) -> None:
    if getattr(sys, "last_value", None) is not None or getattr(sys, "last_exc", None) is not None:
        return                                 # the file itself failed to load; Python has already said why
    from .run import judge_and_report
    judge_and_report(problem)
