from leetkit.checks import follows_weights


def check(args: dict, result, expected) -> bool | str:
    weights = args["args"][0][0]
    picks = result[1:]
    if not all(type(pick) is int for pick in picks):
        return "every pick has to be an index of w"
    return follows_weights(picks, dict(enumerate(weights)))
