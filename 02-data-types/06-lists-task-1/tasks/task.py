from typing import List, Tuple

def sort_unique_elements(str_list: Tuple[str, ...]) -> List[str]:
    sorting = sorted(set(str_list))
    return sorting


if __name__ == "__main__":
    assert sort_unique_elements(('red', 'white', 'black', 'red', 'green', 'black')) == ['black', 'green', 'red', 'white']
    assert sort_unique_elements(('b', 'a', 'b')) == ['a', 'b']
    assert sort_unique_elements(()) == []
    print("All tests passed")