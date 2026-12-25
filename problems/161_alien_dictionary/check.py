def check(args: dict, result, expected) -> bool | str:
    if not isinstance(result, str):
        return "the answer has to be a string"
    if expected == "":
        return result == "" or "no order of the letters sorts these words"
    letters = set("".join(args["words"]))
    if sorted(result) != sorted(letters):
        return "every letter of the words has to be there exactly once, and no other"
    place = {letter: index for index, letter in enumerate(result)}
    for first, second in zip(args["words"], args["words"][1:]):
        if [place[letter] for letter in first] > [place[letter] for letter in second]:
            return f'by this order "{first}" does not come before "{second}"'
    return True
