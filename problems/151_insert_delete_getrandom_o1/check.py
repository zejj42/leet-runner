from leetkit.checks import follows_weights

_ENOUGH_TO_COMPARE = 1000


def check(args: dict, result, expected) -> bool | str:
    held, picks = {}, []                                   # a dict keeps its order, a set does not
    for number, (op, given, answer) in enumerate(zip(args["ops"], args["args"], result)):
        if op == "getRandom":
            if type(answer) is not int or answer not in held:
                return f"call {number}, getRandom(), returned {answer}, which is not in the set"
            picks.append(answer)
        elif op in ("insert", "remove"):
            value = given[0]
            due = (value in held) == (op == "remove")
            if answer is not due:
                return f"call {number}, {op}({value}), returned {answer} instead of {due}"
            if due:
                fair = _fair(picks, held)
                if fair is not True:
                    return fair
                picks = []
                if op == "insert":
                    held[value] = 1
                else:
                    del held[value]
    return _fair(picks, held)


def _fair(picks: list, held: dict) -> bool | str:
    """The picks made while the set held these values."""
    return len(picks) < _ENOUGH_TO_COMPARE or follows_weights(picks, held)
