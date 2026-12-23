from __future__ import annotations
from typing import Type


class Currency:
    """
    1 EUR = 2 USD = 100 GBP

    1 EUR = 2 USD    ;  1 EUR = 100 GBP
    1 USD = 0.5 EUR  ;  1 USD = 50 GBP
    1 GBP = 0.02 USD ;  1 GBP = 0.01 EUR
    """

    symbol = ""
    per_euro = 1   # how many units of this currency equal 1 EUR

    def __init__(self, value: float):
        self.value = value

    @classmethod
    def course(cls, other_cls: Type[Currency]) -> str:
        """Return how much of other_cls you get for 1 unit of cls."""
        rate = other_cls.per_euro / cls.per_euro
        return f"{rate} {other_cls.symbol} for 1 {cls.symbol}"

    def to_currency(self, other_cls: Type[Currency]):
        """Return a new instance of other_cls with the converted value."""
        return other_cls(self.value * other_cls.per_euro / self.per_euro)

    def __str__(self):
        return f"{self.value} {self.symbol}"

    def __repr__(self):
        return str(self)

    def __add__(self, other: Currency):
        """Add other (converted to this currency) and return a new instance."""
        return type(self)(self.value + other.to_currency(type(self)).value)

    def __eq__(self, other: Currency):
        return self.value == other.to_currency(type(self)).value

    def __lt__(self, other: Currency):
        return self.value < other.to_currency(type(self)).value

    def __gt__(self, other: Currency):
        return self.value > other.to_currency(type(self)).value


class Euro(Currency):
    symbol = "EUR"
    per_euro = 1


class Dollar(Currency):
    symbol = "USD"
    per_euro = 2


class Pound(Currency):
    symbol = "GBP"
    per_euro = 100