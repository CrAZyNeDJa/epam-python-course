from typing import List


class Counter:
    """Holds a list of ints that can be 'added' to a string."""

    def __init__(self, values: List[int]):
        self.values = values

    def __add__(self, other: str) -> List[str]:
        """Return a list of 'value other' strings, one for each value."""
        return [f"{value} {other}" for value in self.values]


if __name__ == "__main__":
    assert Counter([1, 2, 3]) + "mississippi" == \
        ["1 mississippi", "2 mississippi", "3 mississippi"]
    assert Counter([]) + "test" == []
    print("All tests passed")