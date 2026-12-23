from contextlib import ContextDecorator
from datetime import datetime


class LogFile(ContextDecorator):
    """Log start time, run time and any error of the wrapped code to a file."""

    def __init__(self, filename):
        self.filename = filename

    def __enter__(self):
        self.start = datetime.now()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        run_time = datetime.now() - self.start
        with open(self.filename, 'a') as file:
            file.write(f"Start: {self.start} | Run: {run_time} | "
                       f"An error occurred: {exc_value}\n")
        return False   # don't hide the error, let it go up