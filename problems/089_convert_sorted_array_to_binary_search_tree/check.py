from leetkit.structures import tree_from_list


def check(args: dict, result, expected) -> bool | str:
    if not isinstance(result, list):
        return "the answer has to be the root of a tree"
    values, uneven = [], []

    def height(node) -> int:
        if node is None:
            return 0
        left = height(node.left)
        values.append(node.val)
        right = height(node.right)
        if abs(left - right) > 1:
            uneven.append(node.val)
        return 1 + max(left, right)

    height(tree_from_list(result))
    if values != args["nums"]:
        return "this is not a search tree of exactly the values in nums"
    return f"not height-balanced at the node with value {uneven[0]}" if uneven else True
