def union(*args) -> set:
    result = set()
    for arg in args:
        result.update(arg) 
    return result


def intersect(*args) -> set:
    if not args:
        return set()
    result = set(args[0])
    for item in args[1:]:
        result.intersection_update(item)
    return result
