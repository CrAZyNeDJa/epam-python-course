from typing import List


def split(data: str, sep=None, maxsplit=-1) -> List[str]:
    """
    Work like str.split without using it.

    With sep=None, split on runs of whitespace and ignore leading/trailing whitespace.
    With a given sep, split on every exact occurrence of sep.
    maxsplit limits the number of splits (-1 means no limit).
    """
    result = []

    if sep is None:
        i, n = 0, len(data)
        while True:
            while i < n and data[i].isspace():
                i += 1
            if i >= n:
                break
            if maxsplit >= 0 and len(result) == maxsplit:
                result.append(data[i:])
                break
            j = i
            while j < n and not data[j].isspace():
                j += 1
            result.append(data[i:j])
            i = j
        return result

    if sep == '':
        raise ValueError('empty separator')

    start = 0
    while maxsplit < 0 or len(result) < maxsplit:
        pos = data.find(sep, start)
        if pos == -1:
            break
        result.append(data[start:pos])
        start = pos + len(sep)
    result.append(data[start:])
    return result


if __name__ == '__main__':
    assert split('') == []
    assert split(',123,', sep=',') == ['', '123', '']
    assert split('test') == ['test']
    assert split('Python    2     3', maxsplit=1) == ['Python', '2     3']
    assert split('    test     6    7', maxsplit=1) == ['test', '6    7']
    assert split('    Hi     8    9', maxsplit=0) == ['Hi     8    9']
    assert split('    set   3     4') == ['set', '3', '4']
    assert split('set;:23', sep=';:', maxsplit=0) == ['set;:23']
    assert split('set;:;:23', sep=';:', maxsplit=2) == ['set', '', '23']
    print("All tests passed")