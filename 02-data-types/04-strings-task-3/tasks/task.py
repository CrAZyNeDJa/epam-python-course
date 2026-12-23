def replacer(s: str) -> str:
    result = ''
    for ch in s:
        if ch =='"':
            result += "'"
        elif ch == "'":
            result += '"'
        else:
            result += ch
    return result


if __name__ == "__main__":
    assert replacer('He said "hi"') == "He said 'hi'"
    assert replacer("it's") == 'it"s'
    assert replacer('"a"') == "'a'"
    assert replacer("hello") == "hello"
    assert replacer("") == ""
    print("All tests passed")