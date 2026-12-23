from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class for all vehicles."""

    def __init__(
            self,
            brand_name: str,
            year_of_issue: int,
            base_price: int,
            mileage: int
    ):
        self.brand_name = brand_name
        self.year_of_issue = year_of_issue
        self.base_price = base_price
        self.mileage = mileage

    @abstractmethod
    def wheels_num(self) -> int:
        """Return the number of wheels; every child class must define it."""
        return 0

    def vehicle_type(self) -> str:
        """Return the brand name plus the class name, e.g. 'Toyota Car'."""
        return f"{self.brand_name} {self.__class__.__name__}"

    def is_motorcycle(self) -> bool:
        """Return True if the vehicle has 2 wheels."""
        return self.wheels_num() == 2

    @property
    def purchase_price(self) -> float:
        """Return base_price - 0.1 * mileage, but never less than 100_000."""
        price = self.base_price - 0.1 * self.mileage
        return max(price, 100_000)


# Don't change class implementation
class Car(Vehicle):
    def wheels_num(self):
        return 4


# Don't change class implementation
class Motorcycle(Vehicle):
    def wheels_num(self):
        return 2


# Don't change class implementation
class Truck(Vehicle):
    def wheels_num(self):
        return 10


# Don't change class implementation
class Bus(Vehicle):
    def wheels_num(self):
        return 6