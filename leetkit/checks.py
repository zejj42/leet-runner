"""For a problem's check.py: what several of them need."""

from __future__ import annotations

from collections import Counter
from math import ceil, sqrt

_MOST_GROUPS = 20


def follows_weights(picks: list, weights: dict) -> bool | str:
    """Whether random picks came out as often as their weights say, give or take chance: five standard deviations,
    which a right solution misses about once in a million. Give it a few thousand picks, so that a wrong one shows.
    Many values are compared in groups of neighbours: each one alone comes up too rarely to tell anything."""
    counts, total = Counter(picks), sum(weights.values())
    for value in counts:
        if not weights.get(value):
            return f"{value} was picked, which is not possible here"
    for group in _groups(list(weights)):
        share = sum(weights[value] for value in group) / total
        due, came = len(picks) * share, sum(counts[value] for value in group)
        if abs(came - due) > 5 * sqrt(due * (1 - share)) + 1:
            name = str(group[0]) if len(group) == 1 else f"{group[0]} to {group[-1]}"
            return f"{name} came up {came} times in {len(picks)} picks; about {round(due)} were due"
    return True


def _groups(values: list) -> list[list]:
    size = ceil(len(values) / _MOST_GROUPS)
    return [values[start:start + size] for start in range(0, len(values), size)]
