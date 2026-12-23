from typing import Tuple

def get_tuple(num: int) -> Tuple[int]:

    return tuple(map(int, [char for char in str(num)]))

if __name__ == "__main__":
    assert get_tuple(87178291199) == (8, 7, 1, 7, 8, 2, 9, 1, 1, 9, 9)
    assert get_tuple(0) == (0,)
    assert get_tuple(5) == (5,)
    assert type(get_tuple(123)) is tuple
    print("All tests passed")
