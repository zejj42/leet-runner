"""The node types LeetCode hands you, and the conversions between them and plain lists.

LeetCode writes a linked list as [1, 2, 3] and a binary tree level by level with null for a missing
child, e.g. [1, null, 2, 3]. A graph is its adjacency list: [[2], [1]] is nodes 1 and 2, joined. The judge uses these functions to build the arguments for your solution
and to turn what it returns back into a list that can be compared and printed.
"""

from __future__ import annotations

from collections import deque
from typing import Any, Iterator, Optional


class ListNode:
    def __init__(self, val: int = 0, next: Optional["ListNode"] = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        return f"ListNode({linked_list_to_list(self)})"


class TreeNode:
    def __init__(self, val: int = 0, left: Optional["TreeNode"] = None, right: Optional["TreeNode"] = None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({tree_to_list(self)})"


class Node:
    """A graph node, as in Clone Graph."""

    def __init__(self, val: int = 0, neighbors: Optional[list["Node"]] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

    def __repr__(self) -> str:
        return f"Node({self.val})"


def linked_list_from_list(values: Optional[list]) -> Optional[ListNode]:
    head: Optional[ListNode] = None
    for value in reversed(values or []):
        head = ListNode(value, head)
    return head


def tie_tail_to(head: Optional[ListNode], position: int) -> None:
    """Makes the list a cycle: its last node points back at the node at `position`. -1 leaves it alone."""
    if head is None or position is None or position < 0:
        return
    nodes = []
    node = head
    while node is not None:
        nodes.append(node)
        node = node.next
    nodes[-1].next = nodes[position]


def linked_list_to_list(head: Optional[ListNode], limit: int = 1_000_000) -> list:
    """A list that loops back on itself cannot hang the judge: it is read up to the loop, and ends with a note
    saying where it goes back to. `limit` is a last resort against a list that is simply endless."""
    values, node, seen = [], head, {}
    while node is not None and len(values) < limit:
        if id(node) in seen:
            return values + [f"...and back to index {seen[id(node)]}, in a loop"]
        seen[id(node)] = len(values)
        values.append(node.val)
        node = node.next
    return values


def tree_from_list(values: Optional[list]) -> Optional[TreeNode]:
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue, index = deque([root]), 1
    while queue and index < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if index < len(values):
                if values[index] is not None:
                    child = TreeNode(values[index])
                    setattr(node, side, child)
                    queue.append(child)
                index += 1
    return root


def tree_to_list(root: Optional[TreeNode]) -> list:
    """Level order with None for missing children, trailing Nones trimmed, as LeetCode prints it."""
    values: list[Any] = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
            continue
        values.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while values and values[-1] is None:
        values.pop()
    return values


def tree_nodes(root: Optional[TreeNode]) -> Iterator[TreeNode]:
    waiting = [root]
    while waiting:
        node = waiting.pop()
        if node is not None:
            yield node
            waiting += [node.right, node.left]


def graph_from_list(neighbours: Optional[list]) -> Optional[Node]:
    """Node 1 of the graph, whose nodes are numbered from 1 in the order of the list."""
    nodes = [Node(number) for number in range(1, len(neighbours or []) + 1)]
    for node, numbers in zip(nodes, neighbours or []):
        node.neighbors = [nodes[number - 1] for number in numbers]
    return nodes[0] if nodes else None


def graph_nodes(start: Optional[Node]) -> list[Node]:
    """Every node that can be reached, each once."""
    seen, waiting = {}, [start]
    while waiting:
        node = waiting.pop()
        if node is not None and id(node) not in seen:
            seen[id(node)] = node
            waiting += node.neighbors
    return list(seen.values())


def graph_to_list(start: Optional[Node]) -> list:
    return [[neighbour.val for neighbour in node.neighbors] for node in sorted(graph_nodes(start), key=lambda node: node.val)]
