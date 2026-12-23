from typing import List


def split_by_index(s: str, indexes: List[int]) -> List[str]:
    """
    Split the string s at the positions given in indexes.

    Wrong indexes (outside the string, at its edges, or repeated) are ignored.
    """
    valid = sorted(set(i for i in indexes if 0 < i < len(s)))
    result = []
    start = 0
    for i in valid:
        result.append(s[start:i])
        start = i
    result.append(s[start:])
    return result


if __name__ == "__main__":
    assert split_by_index("pythoniscool,isn'tit?", [6, 8, 12, 13, 18]) == \
        ["python", "is", "cool", ",", "isn't", "it?"]
    assert split_by_index("no luck", [42]) == ["no luck"]
    assert split_by_index("abcdef", [0, 3, 6, -1]) == ["abc", "def"]
    assert split_by_index("abcdef", [4, 2, 2]) == ["ab", "cd", "ef"]
    assert split_by_index("abc", []) == ["abc"]
    print("All tests passed")