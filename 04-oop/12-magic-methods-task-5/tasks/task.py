import os
import shutil


class TempDir:
    """Context manager: create a temp directory, work inside it, then delete it."""

    def __enter__(self):
        self.old_cwd = os.getcwd()
        while True:
            name = f"tmp_{os.urandom(8).hex()}"
            self.path = os.path.join(self.old_cwd, name)
            if not os.path.exists(self.path):
                break
        os.mkdir(self.path)
        os.chdir(self.path)
        return self.path

    def __exit__(self, exc_type, exc_value, traceback):
        os.chdir(self.old_cwd)
        shutil.rmtree(self.path)


if __name__ == "__main__":
    before = os.getcwd()
    with TempDir() as path:
        assert os.getcwd() == path
        with open("data.txt", "w") as f:
            f.write("hello")
    assert os.getcwd() == before
    assert not os.path.exists(path)
    print("All tests passed")