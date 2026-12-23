class HistoryDict:
    """A dictionary that remembers the 5 most recently changed keys."""

    def __init__(self, dictionary=None):
        self._dict = dict(dictionary) if dictionary else {}
        self._history = []

    def set_value(self, key, value):
        """Set key to value and record the key in the history."""
        self._dict[key] = value
        self._history.append(key)
        if len(self._history) > 5:
            self._history.pop(0)

    def get_history(self):
        """Return the 5 most recently changed keys, oldest first."""
        return self._history