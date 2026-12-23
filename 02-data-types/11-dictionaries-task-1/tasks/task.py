from typing import Dict


def get_dict(s: str) -> Dict[str, int]:
    new_dict = dict()
    for char in s.lower():
        new_dict[char] = new_dict.get(char, 0) + 1
    return new_dict

if __name__ == "__main__":
    # README example
    assert get_dict('Oh, it is python') == {
        " ": 3, ",": 1, "h": 2, "i": 2, "n": 1,
        "o": 2, "p": 1, "s": 1, "t": 2, "y": 1,
    }

    # extra checks
    assert get_dict('Hello') == {"h": 1, "e": 1, "l": 2, "o": 1}
    assert get_dict('AaA') == {"a": 3}
    assert get_dict('') == {}
    assert "O" not in get_dict('Oh, it is python')
    assert type(get_dict('abc')) is dict

    print("All tests passed")
