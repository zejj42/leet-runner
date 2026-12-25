def provide(args: dict) -> dict:
    return {"isBadVersion": lambda version: version >= args["bad"]}
