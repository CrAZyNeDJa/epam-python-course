class Counter:
    """A counter that starts at `start` and can't go above `stop`."""

    def __init__(self, start=0, stop=None):
        self.value = start
        self.stop = stop

    def increment(self):
        """Add 1, unless the stop value is already reached."""
        if self.stop is not None and self.value >= self.stop:
            print("Maximal value is reached.")
        else:
            self.value += 1

    def get(self):
        """Return the current value."""
        return self.value