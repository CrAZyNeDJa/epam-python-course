from typing import Any, Tuple, List

def get_pairs(lst: List[Any]) -> List[Tuple[Any, Any]]:
    lst1 = [(lst[i], lst[i+1]) for i in range(len(lst)) if i+1 < len(lst)]

    return lst1

if __name__ == "__main__":
    # README examples
    assert get_pairs([1, 2, 3, 8, 9]) == [(1, 2), (2, 3), (3, 8), (8, 9)]
    assert get_pairs(['need', 'to', 'sleep', 'more']) == [('need', 'to'), ('to', 'sleep'), ('sleep', 'more')]
    assert get_pairs([1]) == []

    # extra checks
    assert get_pairs([5, 7]) == [(5, 7)]
    assert type(get_pairs([1, 2, 3])) is list
    assert type(get_pairs([1, 2, 3])[0]) is tuple

    print("All tests passed")
