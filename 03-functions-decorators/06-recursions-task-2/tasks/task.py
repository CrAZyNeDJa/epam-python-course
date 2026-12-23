from typing import Any, List

def linear_seq(sequence: List[Any]) -> List[Any]:
    lst = []
    for item in sequence:
        if isinstance(item, (list, tuple)):
            lst.extend(linear_seq(item))
        else:
            lst.append(item)
    return lst