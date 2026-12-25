"""The problems that need more than plain values: nodes picked from a tree, graphs, functions LeetCode supplies,
pairs of methods that undo each other, and random answers."""

import random

import pytest

from leetkit.checks import follows_weights
from leetkit.judge import WrongAnswer

from helpers import judge, problem

ANCESTOR = {"function": "ancestor", "returns": "node of root",
            "params": [{"name": "root", "type": "TreeNode"}, {"name": "p", "type": "node of root"}, {"name": "q", "type": "node of root"}],
            "cases": [{"args": [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1], "expected": 3},
                      {"args": [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4], "expected": 5}]}

BAD_VERSION = {"function": "first", "returns": "integer", "params": [{"name": "n", "type": "integer"}, {"name": "bad", "type": "hidden"}],
               "cases": [{"args": [5, 4], "expected": 4}, {"args": [3, 1], "expected": 1}]}

CLONE = {"function": "clone", "returns": "copy of node", "params": [{"name": "node", "type": "Node"}],
         "cases": [{"args": [square], "expected": square} for square in ([[2, 4], [1, 3], [2, 4], [1, 3]], [[]], [])]}

CODEC = {"class": "Codec", "round_trip": ["serialize", "deserialize"], "returns": "TreeNode", "params": [{"name": "root", "type": "TreeNode"}],
         "cases": [{"args": [tree], "expected": tree} for tree in ([1, 2, 3, None, None, 4, 5], [])]}

PICKER = {"class": "Picker", "cases": [{"ops": ["Picker"] + ["pick"] * 4000, "args": [[[1, 3]]] + [[]] * 4000, "expected": None}]}
PICKER_CHECK = """
    from leetkit.checks import follows_weights
    def check(args, result, expected):
        return follows_weights(result[1:], dict(enumerate(args["args"][0][0])))
"""


def wrong(folder, index=0) -> str:
    with pytest.raises(WrongAnswer) as caught:
        judge(folder, index)
    return str(caught.value)


def test_a_node_of_the_tree_is_handed_over_and_expected_back(tmp_path):
    folder = problem(tmp_path, """
        class Solution:
            def ancestor(self, root, p, q):
                if root is None or root is p or root is q: return root
                left, right = self.ancestor(root.left, p, q), self.ancestor(root.right, p, q)
                return root if left and right else left or right
        """, ANCESTOR)
    judge(folder, 0)
    judge(folder, 1)


@pytest.mark.parametrize("answer, said", [("root.val", "3, which is not a node of root"),
                                          ("type(root)(3)", "TreeNode([3]), which is not a node of root"), ("p", "Output      5"), ("None", "null")])
def test_a_value_or_a_node_of_your_own_making_is_not_a_node_of_the_tree(tmp_path, answer, said):
    assert said in wrong(problem(tmp_path, f"class Solution:\n    def ancestor(self, root, p, q): return {answer}", ANCESTOR))


def test_a_supplied_function_answers_for_the_case_at_hand(tmp_path):
    (tmp_path / "provided.py").write_text("def provide(args): return {'isBad': lambda version: version >= args['bad']}")
    folder = problem(tmp_path, """
        class Solution:
            def first(self, n):
                return next(version for version in range(1, n + 1) if isBad(version))
        """, BAD_VERSION)
    judge(folder, 0)
    judge(folder, 1)
    said = wrong(problem(tmp_path, "class Solution:\n    def first(self, n): return n", BAD_VERSION))
    assert "bad = 4" in said                                                       # not passed on, but shown


def test_a_graph_is_copied_node_by_node(tmp_path):
    folder = problem(tmp_path, """
        from leetkit import Node
        class Solution:
            def clone(self, node):
                copies = {}
                def copy(one):
                    if one not in copies:
                        copies[one] = Node(one.val)
                        copies[one].neighbors = [copy(other) for other in one.neighbors]
                    return copies[one]
                return node and copy(node)
        """, CLONE)
    for index in range(3):
        judge(folder, index)


@pytest.mark.parametrize("answer, said", [("node", "not a copy"), ("Node(1, node.neighbors)", "not a copy"),
                                          ("Node(1)", "Output      [[]]"), ("Node(1, [Node(2), Node(4)])", "Output      [[2, 4], [], []]")])
def test_a_copy_that_shares_nodes_or_lacks_some_is_wrong(tmp_path, answer, said):
    assert said in wrong(problem(tmp_path, f"from leetkit import Node\nclass Solution:\n    def clone(self, node): return {answer}", CLONE))


def test_a_round_trip_is_judged_on_what_comes_back(tmp_path):
    folder = problem(tmp_path, """
        import json
        from leetkit import tree_from_list, tree_to_list
        class Codec:
            def serialize(self, root): return json.dumps(tree_to_list(root))
            def deserialize(self, data): return tree_from_list(json.loads(data))
        """, CODEC)
    judge(folder, 0)
    judge(folder, 1)


def test_a_round_trip_goes_through_a_string_and_nothing_else(tmp_path):
    assert "serialize returned" in wrong(problem(tmp_path, """
        class Codec:
            def serialize(self, root): return root
            def deserialize(self, data): return data
        """, CODEC))
    assert "Output      []" in wrong(problem(tmp_path, """
        class Codec:
            root = None
            def serialize(self, root): self.root = root; return ""
            def deserialize(self, data): return self.root
        """, CODEC))


def test_random_picks_are_judged_on_their_odds_and_always_the_same_way(tmp_path):
    right = "import random\nclass Picker:\n    def __init__(self, w): self.w = w\n    def pick(self): return random.choices([0, 1], self.w)[0]"
    for _ in range(3):
        judge(problem(tmp_path, right, PICKER, PICKER_CHECK))
    said = wrong(problem(tmp_path, right.replace(", self.w)", ")"), PICKER, PICKER_CHECK))
    assert "about 1000 were due" in said and "Expected" not in said                # there is no one answer to show
    assert "not possible" in wrong(problem(tmp_path, right.replace("[0, 1]", "[0, 2]"), PICKER, PICKER_CHECK))


def test_many_values_are_compared_with_their_weights_in_groups():
    weights, rng = {value: 1 for value in range(5000)}, random.Random(1)
    assert follows_weights([rng.randrange(5000) for _ in range(5000)], weights) is True
    said = follows_weights([rng.randrange(2500) for _ in range(5000)], weights)
    assert said.startswith("0 to 249 came up ") and said.endswith("about 250 were due")
