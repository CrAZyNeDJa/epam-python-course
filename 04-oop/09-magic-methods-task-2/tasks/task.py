class Bird:
    """A basic bird that can walk and fly."""

    def __init__(self, name):
        self.name = name

    def walk(self):
        """Return a message that the bird can walk."""
        return f"{self.name} bird can walk"

    def fly(self):
        """Return a message that the bird can fly."""
        return f"{self.name} bird can fly"

    def __str__(self):
        return f"{self.name} bird can walk and fly"


class FlyingBird(Bird):
    """A bird that flies and eats grains by default."""

    def __init__(self, name, ration="grains"):
        super().__init__(name)
        self.ration = ration

    def eat(self):
        """Describe the bird's typical ration."""
        return f"It eats mostly {self.ration}"


class NonFlyingBird(Bird):
    """A bird that can't fly but can swim; eats fish by default."""

    def __init__(self, name, ration="fish"):
        super().__init__(name)
        self.ration = ration

    @property
    def fly(self):
        """Non-flying birds have no fly attribute."""
        raise AttributeError(f"'{self.name}' object has no attribute 'fly'")

    def swim(self):
        """Return a message that the bird can swim."""
        return f"{self.name} bird can swim"

    def eat(self):
        """Describe the bird's typical ration."""
        return f"It eats mostly {self.ration}"

    def __str__(self):
        return f"{self.name} bird can walk and swim"


class SuperBird(NonFlyingBird, FlyingBird):
    """A bird that can walk, swim and fly, and eats fish like a swimming bird."""

    fly = FlyingBird.fly

    def __str__(self):
        return f"{self.name} bird can walk, swim and fly"