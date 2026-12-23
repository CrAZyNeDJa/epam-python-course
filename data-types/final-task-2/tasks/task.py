from typing import List

def check(row_start:int, row_end:int, column_start:int, column_end:int) -> List[List[int]]:
    result = []
    for row in range(row_start, row_end + 1):
        lst = []
        for col in range(column_start, column_end + 1):
            lst.append(row * col)
        result.append(lst)
    return result

## print(check(2, 4, 3, 7))


if __name__ == "__main__":
    # README example
    assert check(2, 4, 3, 7) == [
        [6, 8, 10, 12, 14],
        [9, 12, 15, 18, 21],
        [12, 16, 20, 24, 28],
    ]

    # extra checks
    assert check(1, 1, 1, 1) == [[1]]
    assert check(1, 3, 1, 3) == [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
    assert check(5, 5, 2, 4) == [[10, 15, 20]]
    assert check(2, 3, 7, 7) == [[14], [21]]
    assert len(check(2, 4, 3, 7)) == 3
    assert len(check(2, 4, 3, 7)[0]) == 5

    print("All tests passed")


