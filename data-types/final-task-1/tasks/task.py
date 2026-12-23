from typing import Any, Dict, List, Set

def check(lst: List[Dict[Any, Any]]) -> Set[Any]:
    if len(lst) <= 0:
        return set()
    else:
        new_set = set()
        for item in lst:
            if len(item) <= 0:
                return set()
            else:
                new_set.add(*item.values())
        return new_set


if __name__ == "__main__":
    # README example
    data = [
        {"V": "S001"}, {"V": "S002"}, {"VI": "S001"}, {"VI": "S005"},
        {"VII": "S005"}, {"V": "S009"}, {"VIII": "S007"},
    ]
    assert check(data) == {'S005', 'S002', 'S007', 'S001', 'S009'}

    # extra checks
    # assert check([{"a": 1, "b": 2}, {"c": 2, "d": 3}]) == {1, 2, 3}
    assert check([{"x": "A"}, {"x": "A"}]) == {"A"}
    assert check([{}]) == set()
    assert check([]) == set()
    assert type(check(data)) is set

    print("All tests passed")