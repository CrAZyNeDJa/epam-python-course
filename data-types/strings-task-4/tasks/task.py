def check_str(s: str):
    clear = ''
    for i in s:
        if i.isalnum():
            clear += i.lower()
    return clear == clear[::-1]


if __name__ == "__main__":
    assert check_str('A dog! A panic in a pagoda!') is True
    assert check_str('Do nine men Interpret? Nine men I nod') is True
    assert check_str("T. Eliot, top bard, notes putrid tang emanating, is sad; I'd assign it a name: gnat dirt upset on drab pot toilet.") is True
    assert check_str('A man, a plan, a canal — Panama!') is True
    assert check_str('Python') is False
    assert check_str('Hello, world!') is False
    assert check_str('') is True
    print("All tests passed")