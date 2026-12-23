import time


def log(fn):
    """Log the function name, arguments, keyword arguments and execution time to log.txt."""
    def wrapper(*args, **kwargs):
        start = time.time()
        result = fn(*args, **kwargs)
        duration = time.time() - start

        arg_names = fn.__code__.co_varnames[:len(args)]
        args_str = ', '.join(f'{name}={value}' for name, value in zip(arg_names, args))
        kwargs_str = ', '.join(f'{name}={value}' for name, value in kwargs.items())

        with open('log.txt', 'a') as file:
            file.write(f'{fn.__name__}; args: {args_str}; kwargs: {kwargs_str}; '
                       f'execution time: {duration:.2f} sec.\n')
        return result
    return wrapper