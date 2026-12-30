"""The problems that can be solved here, and where each one lives on disk. problems.json names every problem on LeetCode;
these are the ones in it with a "judge"."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from .paths import PROBLEMS_DIR, ROOT, STUBS_DIR, WORKSPACE


@dataclass(frozen=True)
class Problem:
    title: str
    slug: str
    difficulty: str
    topic: str
    list: str
    section: str
    number: Optional[int] = None          # 1...169 is its place on the chart; the off-list problems count on from there
    leetcode_id: Optional[int] = None
    extra_id: Optional[int] = None        # an off-list problem that is not on LeetCode at all (x001)

    @property
    def off_list(self) -> bool:
        return self.list == "Off-list"

    @property
    def label(self) -> str:
        return f"{self.number:03d}" if self.number is not None else f"x{self.extra_id:03d}"

    @property
    def folder(self) -> Path:
        return PROBLEMS_DIR / f"{self.label}_{self.slug.replace('-', '_')}"

    @property
    def solution(self) -> Path:
        """Yours, in the workspace. It is there once the problem has been started."""
        return WORKSPACE / self.folder.name / "solution.py"

    @property
    def stub(self) -> Path:
        return STUBS_DIR / f"{self.folder.name}.py"

    @property
    def url(self) -> str:
        return f"https://leetcode.com/problems/{self.slug}/" if self.leetcode_id is not None else ""


def start(problem: Problem) -> None:
    """Puts the empty stub in the workspace, unless you already have a solution there."""
    if not problem.solution.exists() and problem.stub.exists():
        problem.solution.parent.mkdir(parents=True, exist_ok=True)
        problem.solution.write_text(problem.stub.read_text())


def all_problems() -> list[Problem]:
    return judged(json.loads((ROOT / "problems.json").read_text(encoding="utf-8"))["problems"])


def judged(entries: list[dict]) -> list[Problem]:
    """Those of problems.json that can be solved here, in the order of their numbers."""
    problems: dict[str, Problem] = {}
    for problem in (_problem(entry) for entry in entries if "judge" in entry):
        if problem.label in problems:
            raise ValueError(f"problems.json: '{problems[problem.label].slug}' and '{problem.slug}' are both {problem.label}")
        problems[problem.label] = problem
    return sorted(problems.values(), key=lambda problem: (problem.number is None, problem.number or problem.extra_id))


def _problem(entry: dict) -> Problem:
    judge, name = entry["judge"], f"'{entry.get('slug', entry)}'"
    if not isinstance(judge, dict):
        raise ValueError(f"problems.json: the judge of {name} is {judge}, not an object")
    ours = "extra_id" in judge
    if ours and "leetcode_id" in entry:
        raise ValueError(f"problems.json: {name} has both a leetcode_id and an extra_id")
    _require(name, entry, title=str, slug=str, difficulty=str, **({} if ours else {"leetcode_id": int}))
    _require(f"the judge of {name}", judge, topic=str, list=str, section=str, **{"extra_id" if ours else "number": int})
    known = Problem.__dataclass_fields__                    # a newer problems.json may carry fields this code has not met
    return Problem(**{key: value for key, value in {**judge, **entry}.items() if key in known})


def _require(name: str, fields: dict, **types: type) -> None:
    for key, kind in types.items():
        if key not in fields:
            raise ValueError(f"problems.json: {name} has no {key}")
        if type(fields[key]) is not kind:
            raise ValueError(f"problems.json: the {key} of {name} is {fields[key]!r}, not {'a number' if kind is int else 'text'}")


def find(reference: str) -> Problem:
    """By number on the list ("1"), LeetCode number ("lc904"), slug, folder name ("001_two_sum"), or words of the title."""
    problems = all_problems()
    text = reference.strip().lower()
    if text.isdigit():
        matches = [p for p in problems if p.number == int(text)]
    elif re.fullmatch(r"lc\d+", text):
        matches = [p for p in problems if p.leetcode_id == int(text[2:])]
    elif re.fullmatch(r"x\d+", text):
        matches = [p for p in problems if p.extra_id == int(text[1:])]
    else:
        slug = re.sub(r"^(\d{3}|lc\d{4}|x\d{3})_", "", text).replace("_", "-").replace(" ", "-")
        matches = [p for p in problems if p.slug == slug]
    if matches:
        return matches[0]

    words = text.replace("-", " ").replace("_", " ").split()
    matches = [p for p in problems if all(word in p.title.lower() for word in words)]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        raise LookupError(f"No problem matches '{reference}'. Use its number on the list, or the slug from its LeetCode address, like two-sum.")
    raise LookupError(f"'{reference}' matches several: " + ", ".join(f"{p.label} {p.title}" for p in matches[:6]))
