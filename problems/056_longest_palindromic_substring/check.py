def check(args: dict, result, expected):
    s = args["s"]
    if not isinstance(result, str):
        return "the answer has to be a string"
    if result not in s:
        return "not a substring of s"
    if result != result[::-1]:
        return "not a palindrome"
    if len(result) != len(expected):
        return f"length {len(result)}, but the longest has length {len(expected)}"
    return True
