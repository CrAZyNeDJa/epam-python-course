def get_fractions(a_b: str, c_b: str) -> str:
    numerator1, denominator = a_b.split('/')
    numerator2, _ = c_b.split('/')
    return '{} + {} = {}/{}'.format(a_b, c_b, int(numerator1) + int(numerator2), denominator)
