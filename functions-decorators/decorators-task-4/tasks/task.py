from functools import wraps


def decorator_apply(lambda_func):
    """Return a decorator that passes the decorated function's result to lambda_func."""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            return lambda_func(fn(*args, **kwargs))
        return wrapper
    return decorator


@decorator_apply(lambda user_id: user_id + 1)
def return_user_id(num: int) -> int:
    """Return the given user id."""
    return num


if __name__ == "__main__":
    assert return_user_id(42) == 43
    assert return_user_id(0) == 1
    assert return_user_id.__name__ == "return_user_id"
    print("All tests passed")