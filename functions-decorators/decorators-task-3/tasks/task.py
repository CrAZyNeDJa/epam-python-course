from functools import wraps


def validate(fn):
    """Allow the call only if every argument is an int between 0 and 256 inclusive."""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        for value in (*args, *kwargs.values()):
            if not isinstance(value, int) or not 0 <= value <= 256:
                return "Function call is not valid!"
        return fn(*args, **kwargs)
    return wrapper


@validate
def set_pixel(x: int, y: int, z: int) -> str:
    """Create a pixel with the given x, y and z values."""
    return "Pixel created!"


if __name__ == "__main__":
    assert set_pixel(0, 127, 300) == "Function call is not valid!"
    assert set_pixel(0, 127, 250) == "Pixel created!"
    assert set_pixel(0, 0, 256) == "Pixel created!"
    assert set_pixel(-1, 0, 0) == "Function call is not valid!"
    assert set_pixel(0, 1.5, 0) == "Function call is not valid!"
    assert set_pixel(1, 2, z=300) == "Function call is not valid!"
    assert set_pixel.__name__ == "set_pixel"
    print("All tests passed")