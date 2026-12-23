from typing import Dict

def generate_squares(num: int)-> Dict[int, int]:
    return {x:x**2 for x in range(1,num+1)}


if __name__ == "__main__":
    # README example
    assert generate_squares(3) == {1: 1, 2: 4, 3: 9}

    # extra checks
    assert generate_squares(1) == {1: 1}
    assert generate_squares(5) == {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}
    assert generate_squares(10)[10] == 100
    assert len(generate_squares(10)) == 10
    assert generate_squares(0) == {}
    assert generate_squares(-5) == {}
    assert type(generate_squares(3)) is dict
    assert 0 not in generate_squares(3)

    print("All tests passed")
