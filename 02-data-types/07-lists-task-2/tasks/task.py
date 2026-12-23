from typing import Union, List

ListType = List[Union[int, str]]


def get_fizzbuzz_list(n: int) -> ListType:
    lst = list(range(1, n + 1))
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            lst[i - 1] = 'FizzBuzz'
        elif i % 3 == 0:
            lst[i - 1] = 'Fizz'
        elif i % 5 == 0:
            lst[i - 1] = 'Buzz'
    return lst


if __name__ == "__main__":
    assert get_fizzbuzz_list(5) == [1, 2, 'Fizz', 4, 'Buzz']
    assert get_fizzbuzz_list(15) == [1, 2, 'Fizz', 4, 'Buzz', 'Fizz', 7, 8, 'Fizz', 'Buzz', 11, 'Fizz', 13, 14, 'FizzBuzz']
    assert get_fizzbuzz_list(1) == [1]
    assert get_fizzbuzz_list(0) == []
    print("All tests passed")