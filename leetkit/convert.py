"""Between LeetCode's notation and what a solution works with: arguments on the way in, the answer on the way out.

The type of a parameter, and "returns", is LeetCode's own (integer[], ListNode, TreeNode, ...) or one of these:

    Node              a graph, from its adjacency list: [[2, 4], [1, 3], [2, 4], [1, 3]]
    node of <param>   the node with this value in the tree given as <param>. As a return type: one of that tree's own
                      nodes, compared by its value
    copy of <param>   (returns only) equal to <param>, without sharing a single node with it
    cycle position    not passed on: ties the tail of the list before it back to that index (-1: no cycle)
    hidden            not passed on: only for provided.py, and shown with the input

An answer that is not what its type promises is read as a sentence saying so, and so never equals what was expected.
"""

from __future__ import annotations

import copy
from typing import Any, Optional

from .structures import (graph_from_list, graph_nodes, graph_to_list, linked_list_from_list, linked_list_to_list, tie_tail_to,
                         tree_from_list, tree_nodes, tree_to_list)

_NOT_PASSED = ("cycle position", "hidden")
_FROM_NOTATION = {"ListNode": linked_list_from_list, "TreeNode": tree_from_list, "Node": graph_from_list}
_TO_NOTATION = {"ListNode": linked_list_to_list, "TreeNode": tree_to_list, "Node": graph_to_list}
_MANY_LISTS = ("ListNode[]", "list<ListNode>")


class Arguments:
    """The arguments of one case, built afresh, so that a solution changing them cannot spoil the case."""

    def __init__(self, params: list[dict], values: list):
        self._names = [param["name"] for param in params]
        self._types = [param.get("type", "") for param in params] + [""] * (len(values) - len(params))
        self._built: list[Any] = []
        for type_name, value in zip(self._types, values):
            self._built.append(self._build(type_name, value))

    @property
    def passed(self) -> list:
        return [value for type_name, value in zip(self._types, self._built) if type_name not in _NOT_PASSED]

    def after_the_call(self, index: int) -> Any:
        """What the solution made of an argument it was to change in place."""
        return to_notation(self._built[index], self._types[index])

    def read_answer(self, answer: Any, type_name: str) -> Any:
        if owner := _owner(type_name, "node of "):
            return self._value_of_own_node(answer, owner)
        if owner := _owner(type_name, "copy of "):
            return self._read_copy(answer, owner)
        return to_notation(answer, type_name)

    def _build(self, type_name: str, value: Any) -> Any:
        if type_name == "cycle position" and self._built:
            tie_tail_to(self._built[-1], value)
        if owner := _owner(type_name, "node of "):
            return next((node for node in tree_nodes(self._given(owner)) if node.val == value), None)
        return from_notation(value, type_name)

    def _given(self, name: str) -> Any:
        return self._built[self._names.index(name)]

    def _value_of_own_node(self, answer: Any, owner: str) -> Any:
        if answer is None:
            return None
        if any(node is answer for node in tree_nodes(self._given(owner))):
            return answer.val
        return f"{answer!r}, which is not a node of {owner}"

    def _read_copy(self, answer: Any, owner: str) -> Any:
        given = {id(node) for node in graph_nodes(self._given(owner))}
        if any(id(node) in given for node in graph_nodes(answer)):
            return f"nodes of {owner} itself, not a copy of them"
        return graph_to_list(answer)


def from_notation(value: Any, type_name: str) -> Any:
    if type_name in _MANY_LISTS:
        return [linked_list_from_list(item) for item in value]
    return _FROM_NOTATION.get(type_name, copy.deepcopy)(value)


def to_notation(value: Any, type_name: str) -> Any:
    if type_name in _MANY_LISTS:
        return [linked_list_to_list(item) for item in value]
    return _TO_NOTATION[type_name](value) if type_name in _TO_NOTATION else value


def _owner(type_name: str, prefix: str) -> Optional[str]:
    return type_name[len(prefix):] if type_name.startswith(prefix) else None
