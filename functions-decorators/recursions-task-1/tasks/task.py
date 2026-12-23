from typing import List, Tuple, Union


def seq_sum(sequence: Union[List, Tuple]) -> int:
    total = 0
    for item in sequence:
        if isinstance(item, (list, tuple)):
            total += seq_sum(item)
        else:
            total += item
    return total


if __name__ == "__main__":
    assert seq_sum([1, 2, 3, [4, 5, (6, 7)]]) == 28
    assert seq_sum([]) == 0
    assert seq_sum([1, [2, [3, [4]]]]) == 10
    assert seq_sum((10, 20)) == 30
    print("All tests passed")