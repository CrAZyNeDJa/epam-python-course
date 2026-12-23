import os


class Cd:
    """Context manager that temporarily changes the current directory."""

    def __init__(self, path):
        if not os.path.isdir(path):
            raise ValueError(f"{path} is not a directory or does not exist")
        self.path = path

    def __enter__(self):
        self.old_cwd = os.getcwd()
        os.chdir(self.path)

    def __exit__(self, exc_type, exc_value, traceback):
        os.chdir(self.old_cwd)