def check(args: dict, result, expected) -> bool | str:
    """Any order that takes every course once, each after its prerequisites; an empty list only if there is none."""
    if not isinstance(result, (list, tuple)):
        return "the answer is not a list"
    if not expected:
        return True if not result else "no order exists, so the list must be empty"
    n = args["numCourses"]
    if not result:
        return "the list is empty, but an order exists"
    if not all(type(c) is int and 0 <= c < n for c in result):
        return f"the list holds something that is not a course from 0 to {n - 1}"
    if len(result) != n or len(set(result)) != n:
        return "every course must appear exactly once"
    place = {c: i for i, c in enumerate(result)}
    for a, b in args["prerequisites"]:
        if place[b] > place[a]:
            return f"course {a} is taken before course {b}, which it needs"
    return True
