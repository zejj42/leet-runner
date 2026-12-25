"""For a problem's check.py: what several of them need."""

from __future__ import annotations

from collections import Counter
from math import sqrt


def follows_weights(picks: list, weights: dict) -> bool | str:
    """Whether random picks came out as often as their weights say, give or take chance: five standard deviations,
    which a right solution misses about once in a million. Give it a few thousand picks, so that a wrong one shows."""
    counts, total = Counter(picks), sum(weights.values())
    for value in counts:
        if not weights.get(value):
            return f"{value} was picked, which is not possible here"
    for value, weight in weights.items():
        share = weight / total
        due = len(picks) * share
        if abs(counts[value] - due) > 5 * sqrt(due * (1 - share)) + 1:
            return f"{value} came up {counts[value]} times in {len(picks)} picks; about {round(due)} were due"
    return True
