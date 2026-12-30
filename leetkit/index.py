"""Brings the names in problems.json up to date: every problem on LeetCode, for apps to look one up. The "judge" of a
problem that can be solved here is written by hand, and kept.

The names come from the tables of kamyu104/LeetCode-Solutions, and nothing is read from LeetCode. What those tables
have wrong is put right by index_corrections.json: by LeetCode number, what the tables say and what is right.

    python -m leetkit.index
"""

from __future__ import annotations

import json
import re
import urllib.request

from .catalog import judged
from .paths import ROOT

LIST = ROOT / "problems.json"
CORRECTIONS = ROOT / "leetkit" / "index_corrections.json"
CREDIT = ("Names, difficulties and topics from https://github.com/kamyu104/LeetCode-Solutions, MIT License, "
          "Copyright (c) 2018 kamyu104, corrected in https://github.com/zejj42/leet-runner after "
          "https://github.com/doocs/leetcode. Notices: https://github.com/zejj42/leet-runner/blob/main/THIRD_PARTY_NOTICES.md")

_TABLES = "https://raw.githubusercontent.com/kamyu104/LeetCode-Solutions/master/"
_PAGES = ("README.md", "0001-1000.md", "1001-2000.md", "2001-3000.md")
_ROW = re.compile(r"\s*\|?\s*(\d+)\s*\|\s*\[([^\]]+)\]\(([^)]*)\)")
_SLUG = re.compile(r"leetcode\.com/(?:contest/[^/]+/)?problems/+([a-z0-9-]+)/?$")
_DIFFICULTY = re.compile(r"\|\s*(Easy|Medium|Hard)\s*\|")

_SECTIONS = {
    "Array": "array", "Backtracking": "backtracking", "Binary Heap": "heap-priority-queue",
    "Binary Search": "binary-search", "Binary Search Tree": "binary-search-tree",
    "Bit Manipulation": "bit-manipulation", "Breadth-First Search": "breadth-first-search",
    "Concurrency": "concurrency", "Constructive Algorithms": "constructive", "Depth-First Search": "depth-first-search",
    "Design": "design", "Dynamic Programming": "dynamic-programming", "Geometry": "geometry", "Graph": "graph",
    "Greedy": "greedy", "Hash Table": "hash-table", "JS": "javascript", "Linked List": "linked-list", "Math": "math",
    "PD": "pandas", "Queue": "queue", "Recursion": "recursion", "SQL": "database", "Shell Script": "shell",
    "Simulation": "simulation", "Sort": "sorting", "Stack": "stack", "String": "string", "Tree": "tree",
    "Two Pointers": "two-pointers",
}
# A row's last column names techniques, some of which are topics too. The others, such as "KMP Algorithm", are left out.
_TECHNIQUES = {
    **{section.lower(): topic for section, topic in _SECTIONS.items()},
    "0-1 bfs": "breadth-first-search", "bfs": "breadth-first-search", "bi-bfs": "breadth-first-search",
    "bit manipulations": "bit-manipulation", "bst": "binary-search-tree", "contructive algorithms": "constructive", "deque": "queue",
    "dfs": "depth-first-search", "dijkstra's algorithm": "shortest-path", "divide and conquer": "divide-and-conquer", "dp": "dynamic-programming",
    "freq table": "hash-table", "hash": "hash-table", "heap": "heap-priority-queue",
    "knapsack dp": "dynamic-programming", "memoization": "memoization", "merge sort": "sorting",
    "mono deque": "monotonic-queue", "mono stack": "monotonic-stack", "sliding window": "sliding-window",
    "topological sort": "topological-sort", "tree dp": "dynamic-programming", "trie": "trie",
    "union find": "union-find",
}


def read_tables(pages: list[str]) -> dict[int, dict]:
    """Every numbered row, by LeetCode number. What a row lacks is None, for a correction to fill in."""
    problems: dict[int, dict] = {}
    for page in pages:
        section = ""
        for line in page.splitlines():
            if line.startswith("## "):
                section = line[3:].strip()
            if not re.match(r"\s*\|?\s*\d+\s*\|", line) and not ("|" in line and "leetcode.com/" in line):
                continue
            row = _ROW.match(line)
            if row is None:
                raise ValueError(f"cannot read this row: {line}")
            if section not in _SECTIONS:
                raise ValueError(f"no topic is known for the section '{section}' of this row: {line}")
            number, title = int(row[1]), row[2].strip()
            slug, difficulty = _SLUG.search(row[3]), _DIFFICULTY.search(line)
            found = {"title": title, "slug": slug and slug[1], "difficulty": difficulty and difficulty[1].lower(),
                     "topics": _topics(section, line)}
            known = problems.setdefault(number, found)
            if any(known[key] != found[key] for key in ("title", "slug", "difficulty")):
                raise ValueError(f"{number} is listed twice, differently: {known} and {found}")
            known["topics"] = list(dict.fromkeys(known["topics"] + found["topics"]))
    return problems


def _topics(section: str, line: str) -> list[str]:
    techniques = re.split(r"[,|+]|\. ", line.rstrip(" |\n").rpartition("|")[2])
    named = [re.sub(r"[`_*]", "", technique).strip().lower() for technique in techniques]
    return list(dict.fromkeys([_SECTIONS[section]] + [_TECHNIQUES[name] for name in named if name in _TECHNIQUES]))


def correct(problems: dict[int, dict], corrections: dict[str, dict]) -> None:
    for number, fields in corrections.items():
        if int(number) not in problems:
            raise ValueError(f"the correction of {number} is for a problem the tables do not have")
        problem = problems[int(number)]
        for field, (wrong, right) in fields.items():
            if field not in problem:
                raise ValueError(f"the correction of {number} is for '{field}', which problems do not have")
            if problem[field] != wrong:
                raise ValueError(f"the correction of {number} is out of date: its {field} was {wrong} in the tables "
                                 f"and is now {problem[field]}")
            problem[field] = right


def check(problems: dict[int, dict]) -> None:
    missing = sorted(set(range(1, max(problems) + 1)) - set(problems))
    if missing:
        raise ValueError(f"the tables lack {missing}")
    slugs: dict[str, int] = {}
    for number, problem in sorted(problems.items()):
        blank = [key for key, value in problem.items() if not value]
        if blank:
            raise ValueError(f"{number} {problem['title']} has no {', '.join(blank)}: add a correction")
        if problem["difficulty"] not in ("easy", "medium", "hard"):
            raise ValueError(f"{number} {problem['title']} has the difficulty '{problem['difficulty']}'")
        if problem["slug"] in slugs:
            raise ValueError(f"{slugs[problem['slug']]} and {number} have the same slug, {problem['slug']}: add a correction")
        slugs[problem["slug"]] = number


def check_list(entries: list[dict]) -> None:
    """Refuses what merge() would drop or take for something else."""
    for entry in entries:
        if not isinstance(entry, dict):
            raise ValueError(f"{LIST.name}: {entry!r} is not a problem")
        name, judge = f"'{entry.get('slug', entry)}'", entry.get("judge")
        unknown = set(entry) - {"leetcode_id", "title", "slug", "difficulty", "topics", "judge"}
        if isinstance(judge, dict):
            unknown |= set(judge) - {"number", "extra_id", "topic", "list", "section"}
        if unknown:
            raise ValueError(f"{LIST.name}: {name} has a field that is not known, {', '.join(sorted(unknown))}")
        if type(entry.get("leetcode_id")) is not int and not (isinstance(judge, dict) and "extra_id" in judge):
            raise ValueError(f"{LIST.name}: the leetcode_id of {name} is {entry.get('leetcode_id')!r}")
    judged(entries)


def merge(entries: list[dict], problems: dict[int, dict]) -> list[dict]:
    """The new names, each with the judge its problem had. A problem of our own, which LeetCode does not have, stays."""
    before: dict[int, dict] = {}
    for entry in entries:
        if "leetcode_id" in entry:
            if entry["leetcode_id"] in before:
                raise ValueError(f"{LIST.name} has {entry['leetcode_id']} twice")
            before[entry["leetcode_id"]] = entry
    if gone := sorted(set(before) - set(problems)):
        raise ValueError(f"the tables no longer have {gone}")
    merged = []
    for number, problem in sorted(problems.items()):
        old = before.get(number, {})
        for field in ("title", "slug", "difficulty") if "judge" in old else ():
            if problem[field] != old[field]:
                raise ValueError(f"the {field} of {number} is '{old[field]}' here and '{problem[field]}' in the tables: put it "
                                 f"right in {LIST.name}, in the problem's folder and in its stub, or add a correction")
        merged.append({"leetcode_id": number, **problem, **({"judge": old["judge"]} if "judge" in old else {})})
    return merged + [entry for entry in entries if "leetcode_id" not in entry]


def render(entries: list[dict]) -> str:
    """One problem a line, so that a change to the list reads well as a diff."""
    lines = [json.dumps(entry, ensure_ascii=False) for entry in entries]
    return f'{{"source": {json.dumps(CREDIT)}, "problems": [\n' + ",\n".join(lines) + "\n]}\n"


def _download(page: str) -> str:
    try:
        with urllib.request.urlopen(_TABLES + page, timeout=30) as response:
            return response.read().decode()
    except OSError as error:
        raise OSError(f"cannot download {_TABLES + page}: {error}") from error


def main() -> None:
    before = json.loads(LIST.read_text(encoding="utf-8"))["problems"]
    check_list(before)
    problems = read_tables([_download(page) for page in _PAGES])
    correct(problems, json.loads(CORRECTIONS.read_text(encoding="utf-8")))
    check(problems)
    after = merge(before, problems)
    unfinished = LIST.with_suffix(".new")
    try:
        unfinished.write_text(render(after), encoding="utf-8")
        unfinished.replace(LIST)
    finally:
        unfinished.unlink(missing_ok=True)
    print(f"{len(after)} problems in {LIST.name}")
    known = {entry.get("leetcode_id") for entry in before}
    for entry in after:
        if entry not in before:
            print(f"{'changed' if entry.get('leetcode_id') in known else 'new'}: "
                  f"{entry['leetcode_id']} {entry['title']}, {entry['difficulty']}")


if __name__ == "__main__":
    main()
