import time
from typing import Dict

execution_time: Dict[str, float] = {}


def time_decorator(fn):
    """
    Create a decorator function `time_decorator`
    which has to calculate decorated function execution time
    and put this time value to `execution_time` dictionary where `key` is
    decorated function name and `value` is this function execution time.
    """
    def wrapper(*args, **kwargs):
        start = time.time()
        result = fn(*args, **kwargs)
        execution_time[fn.__name__] = time.time() - start
        return result
    return wrapper