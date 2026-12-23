def get_longest_word( s: str) -> str:
    words = s.split()
    return max(words, key=len)
