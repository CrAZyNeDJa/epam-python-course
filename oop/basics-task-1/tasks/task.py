class Field:
    """A class with a private value that is read and changed only through methods."""
    __value = None

    def __init__(self):
        self.__value = None

    def get_value(self):
        """Return the current value."""
        return self.__value

    def set_value(self, value):
        """Set a new value."""
        self.__value = value


if __name__ == "__main__":
    f = Field()
    assert f.get_value() is None
    f.set_value(10)
    assert f.get_value() == 10
    f.set_value('Tashkent')
    assert f.get_value() == 'Tashkent'
    print("All tests passed")