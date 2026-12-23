from typing import List


def foo(nums: List[int]) -> List[int]:
    new = []
    
    for i in range(len(nums)):
        pro = 1
        for j in range(len(nums)):
            if i != j:
                pro *= nums[j]
            else: 
                continue
        new.append(pro)


    return new


if __name__ == "__main__":
    assert foo([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert foo([2, 2, 3]) == [6, 6, 4]
    assert foo([0, 2, 3]) == [6, 0, 0]
    assert foo([5]) == [1]
    assert foo([]) == []
    print("All tests passed")
