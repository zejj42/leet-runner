"""Runs a solution against the cases in a problem's cases.json, the way LeetCode's judge would.

cases.json, for a function problem:

    {
      "function": "twoSum",
      "params": [{"name": "nums", "type": "integer[]"}, {"name": "target", "type": "integer"}],
      "returns": "integer[]",
      "compare": "unordered",
      "cases": [{"name": "example 1", "args": [[2, 7, 11, 15], 9], "expected": [0, 1]}]
    }

"compare" is one of: exact (default), unordered, unordered_nested, float, any_of.
A case with "large": true is given five times the time limit.
A case may be {"name": ..., "file": "large_input.json.gz", "large": true}, with its args and expected in that
file, gzipped or not.
A case {"name": "random small inputs", "file": "random.json.gz", "batch": true} stands for every case in that file,
{"cases": [{"args": ..., "expected": ...}, ...]}, named "random small inputs 1", "random small inputs 2", ...
"returns": "void" with "output_param": 0 judges the argument the solution changed in place.
The types a parameter and "returns" can have are in convert.py.

For a class problem (LRU Cache, Min Stack...) use "class": "LRUCache" instead of "function", and cases of
{"ops": ["LRUCache", "put", "get"], "args": [[2], [1, 1], [1]], "expected": [null, null, 1]}.

For a pair of methods that must undo each other (Serialize and Deserialize Binary Tree), add
"round_trip": ["serialize", "deserialize"] to "class", with params, returns and cases as for a function. The first
method's answer, a string, is all that a second, fresh instance gets to work with.

If LeetCode supplies a function (isBadVersion), put a provided.py beside it with
    def provide(args: dict) -> dict                            # {"isBadVersion": <function>}, made for this case

If a problem has many right answers, put a check.py beside it with
    def check(args: dict, result, expected) -> bool | str      # a str is the reason it is wrong
"""

from __future__ import annotations

import copy
import json
import random
import signal
import sys
import threading
import types
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

from .convert import Arguments


class NotStarted(Exception):
    """The solution still raises NotImplementedError: nothing to judge yet."""


class WrongAnswer(AssertionError):
    """A case that did not pass. `verdict` is LeetCode's name for why: Wrong Answer, Time Limit Exceeded."""

    def __init__(self, message: str, verdict: str = "Wrong Answer"):
        super().__init__(message)
        self.verdict = verdict


@dataclass(repr=False)
class Case:
    name: str
    args: list
    expected: Any
    large: bool = False
    ops: Optional[list] = None

    def __repr__(self) -> str:
        return f"Case({self.name!r})"


@dataclass(repr=False)
class Spec:
    folder: Path
    solution: Path
    function: Optional[str] = None
    class_name: Optional[str] = None
    params: list = field(default_factory=list)
    returns: str = ""
    compare: str = "exact"
    output_param: Optional[int] = None
    round_trip: Optional[list] = None
    time_limit: float = 2.0
    cases: list = field(default_factory=list)

    @property
    def title(self) -> str:
        return self.folder.name

    def __repr__(self) -> str:
        return f"Spec({self.folder.name!r}, {len(self.cases)} cases)"


def load_spec(folder: Path, solution: Optional[Path] = None) -> Spec:
    """The problem in `folder`, and the solution to judge: one kept elsewhere, or else the one beside the cases.
    A cases.json next to a solution kept elsewhere holds cases of your own, judged after the problem's."""
    solution = solution or folder / "solution.py"
    data = json.loads((folder / "cases.json").read_text())
    cases = _cases(data, folder)
    own = solution.parent / "cases.json"
    if solution.parent != folder and own.exists():
        cases += _cases(json.loads(own.read_text()), solution.parent)
    return Spec(folder=folder, solution=solution, function=data.get("function"), class_name=data.get("class"), params=data.get("params", []),
                returns=data.get("returns", ""), compare=data.get("compare", "exact"), output_param=data.get("output_param"),
                round_trip=data.get("round_trip"),
                time_limit=data.get("time_limit", 2.0), cases=cases)


def _cases(data: dict, folder: Path) -> list[Case]:
    cases = []
    for i, c in enumerate(data.get("cases", [])):
        if c.get("batch"):                                # many small cases in one file: {"cases": [{"args", "expected"}...]}
            for j, item in enumerate(_read_data(folder / c["file"])["cases"]):
                cases.append(Case(name=f"{c['name']} {j + 1}", args=item.get("args", []), expected=item.get("expected"), ops=item.get("ops")))
            continue
        if "file" in c:                                   # a case too big to read keeps its data in its own file
            c = {**_read_data(folder / c["file"]), **{k: v for k, v in c.items() if k != "file"}}
        cases.append(Case(name=c.get("name", f"case {i + 1}"), args=c.get("args", []), expected=c.get("expected"),
                          large=c.get("large", False), ops=c.get("ops")))
    return cases


# ---- loading the solution

def _read_data(path: Path) -> dict:
    """A large case's data. Gzipped (large_input.json.gz) it takes a fraction of the room in the repo."""
    if path.suffix == ".gz":
        import gzip
        return json.loads(gzip.decompress(path.read_bytes()))
    return json.loads(path.read_text())


def _load_module(path: Path, name: str):
    """Compiled from the source every time. Python's bytecode cache goes by size and whole-second timestamps,
    so a quick edit of the same length could otherwise be judged as the code it replaced."""
    module = types.ModuleType(name)
    module.__file__ = str(path)
    exec(compile(path.read_text(), str(path), "exec"), module.__dict__)
    return module


# ---- comparing

def _sorted_safely(items: list) -> list:
    try:
        return sorted(items)
    except TypeError:
        return sorted(items, key=repr)


def _matches(result: Any, expected: Any, mode: str) -> bool:
    if mode == "unordered":
        return isinstance(result, (list, tuple)) and _sorted_safely(list(result)) == _sorted_safely(list(expected))
    if mode == "unordered_nested":
        if not isinstance(result, (list, tuple)):
            return False
        return (_sorted_safely([_sorted_safely(list(r)) for r in result])
                == _sorted_safely([_sorted_safely(list(e)) for e in expected]))
    if mode == "float":                                    # within 10^-5, through lists too (a class's answers)
        if isinstance(expected, list):
            return (isinstance(result, (list, tuple)) and len(result) == len(expected)
                    and all(_matches(r, e, mode) for r, e in zip(result, expected)))
        if expected is None or isinstance(expected, bool):
            return result == expected
        return isinstance(result, (int, float)) and not isinstance(result, bool) and abs(result - expected) <= 1e-5
    if mode == "any_of":
        return any(result == option for option in expected)
    if isinstance(result, tuple):
        result = list(result)
    return result == expected


# ---- a time limit, so an endless loop fails instead of hanging

class _TimeLimit:
    def __init__(self, seconds: float):
        self.seconds = seconds
        self.usable = threading.current_thread() is threading.main_thread() and hasattr(signal, "setitimer")

    def __enter__(self):
        if self.usable:
            def on_alarm(signum, frame):
                raise TimeoutError
            self.previous = signal.signal(signal.SIGALRM, on_alarm)
            signal.setitimer(signal.ITIMER_REAL, self.seconds)

    def __exit__(self, *exc):
        if self.usable:
            signal.setitimer(signal.ITIMER_REAL, 0)
            signal.signal(signal.SIGALRM, self.previous)
        return False


# ---- reporting

def _show(value: Any, limit: int = 300) -> str:
    text = json.dumps(value) if isinstance(value, (list, dict, str, int, float, bool, type(None))) else repr(value)
    return text if len(text) <= limit else f"{text[:limit]}… ({len(text)} characters)"


def describe(spec: Spec, case: Case, got: Any = None, show_got: bool = False, note: str = "",
             input_label: str = "Input") -> str:
    """The block LeetCode shows under a verdict: the input, your output, what was expected."""
    if case.ops is not None:
        inputs = [f"ops = {_show(case.ops)}", f"args = {_show(case.args)}"]
    else:
        inputs = [f"{param['name']} = {_show(value)}" for param, value in zip(spec.params, case.args)]
    lines = [f"  {input_label if index == 0 else '':<12}{text}" for index, text in enumerate(inputs)]
    if show_got:
        lines.append(f"  {'Output':<12}{_show(got)}")
    if case.expected is not None or not _has_checker(spec):        # with a check.py there may be no one answer to show
        lines.append(f"  {'Expected':<12}{_show(case.expected)}")
    if note:
        lines.append(f"  {'Note':<12}{note}")
    return "\n".join(lines)


# ---- judging one case

# Python stops at 1000 calls deep. LeetCode allows far more, so that recursing down a list of 10^5 nodes is accepted
# there. Here too: a recursive answer is judged on whether it is right, not on Python's default.
_RECURSION_LIMIT = 250_000

def load_solution(spec: Spec):
    """The solution module, run once. Judging every case with the same module is what LeetCode does, and it is what
    lets state kept on the class or at the top of the file (a classic slip) show up as the wrong answers it causes."""
    return _load_module(spec.solution, f"solution_{spec.folder.name}")


def run_case(spec: Spec, case: Case, module=None) -> None:
    """Raises NotStarted, WrongAnswer or TimeoutError; returns quietly when the case passes."""
    sys.setrecursionlimit(max(sys.getrecursionlimit(), _RECURSION_LIMIT))
    module = module or load_solution(spec)
    random.seed(0)                                         # a solution that picks at random gets the same verdict every time
    run = _run_round_trip if spec.round_trip else _run_class if spec.class_name else _run_function
    limit = spec.time_limit * (5 if case.large else 1)
    try:
        with _TimeLimit(limit):
            result, arguments = run(spec, case, module)
    except NotImplementedError:
        raise NotStarted(spec.title) from None
    except TimeoutError:
        raise WrongAnswer(describe(spec, case, note=f"stopped after {limit:g} seconds"), "Time Limit Exceeded") from None

    if _has_checker(spec):
        verdict = _load_module(spec.folder / "check.py", f"check_{spec.folder.name}").check(arguments, result, case.expected)
        if verdict is not True:
            raise WrongAnswer(describe(spec, case, result, show_got=True, note=verdict if isinstance(verdict, str) else ""))
    elif not _matches(result, case.expected, spec.compare):
        raise WrongAnswer(describe(spec, case, result, show_got=True))


def _has_checker(spec: Spec) -> bool:
    return (spec.folder / "check.py").exists()


def _run_function(spec: Spec, case: Case, module) -> tuple[Any, dict]:
    named, arguments = _named(spec, case), Arguments(spec.params, case.args)
    provided = spec.folder / "provided.py"
    if provided.exists():
        vars(module).update(_load_module(provided, f"provided_{spec.folder.name}").provide(named))
    answer = getattr(module.Solution(), spec.function)(*arguments.passed)
    if spec.output_param is not None:                      # judged on what it did to its argument
        return arguments.after_the_call(spec.output_param), named
    return arguments.read_answer(answer, spec.returns), named


def _run_round_trip(spec: Spec, case: Case, module) -> tuple[Any, dict]:
    there, back = spec.round_trip
    arguments, make = Arguments(spec.params, case.args), getattr(module, spec.class_name)
    encoded = getattr(make(), there)(*arguments.passed)
    if not isinstance(encoded, str):
        return f"{there} returned {_show(encoded)}, which is not a string", _named(spec, case)
    return arguments.read_answer(getattr(make(), back)(encoded), spec.returns), _named(spec, case)


def _named(spec: Spec, case: Case) -> dict:
    return dict(zip([param["name"] for param in spec.params], case.args))


def _run_class(spec: Spec, case: Case, module) -> tuple[Any, dict]:
    instance, results = None, []
    for op, arguments in zip(case.ops, case.args):
        if op == spec.class_name:
            instance = getattr(module, spec.class_name)(*copy.deepcopy(arguments))
            results.append(None)
        else:
            results.append(getattr(instance, op)(*copy.deepcopy(arguments)))
    return results, {"ops": case.ops, "args": case.args}
