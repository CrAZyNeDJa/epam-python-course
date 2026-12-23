class Sun:
    """A singleton: only one Sun object can ever exist."""

    _instance = None

    @classmethod
    def inst(cls):
        """Return the single Sun instance, creating it on the first call."""
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance


if __name__ == "__main__":
    p = Sun.inst()
    f = Sun.inst()
    assert p is f
    print("All tests passed")