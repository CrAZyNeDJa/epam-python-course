class SchoolMember:
    """A person in school with a name and an age."""

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def show(self) -> str:
        """Return the common info about the person."""
        return f"Name: {self.name}, Age: {self.age}"


class Teacher(SchoolMember):
    """A school member who has a salary."""

    def __init__(self, name: str, age: int, salary: int):
        super().__init__(name, age)
        self.salary = salary

    def show(self) -> str:
        """Return the teacher's info."""
        return f"{super().show()}, Salary: {self.salary}"


class Student(SchoolMember):
    """A school member who has grades."""

    def __init__(self, name: str, age: int, grades):
        super().__init__(name, age)
        self.grades = grades

    def show(self) -> str:
        """Return the student's info."""
        return f"{super().show()}, Grades: {self.grades}"


if __name__ == "__main__":
    persons = [Teacher("Mr.Snape", 40, 3000), Student("Harry", 16, 75)]
    assert persons[0].show() == "Name: Mr.Snape, Age: 40, Salary: 3000"
    assert persons[1].show() == "Name: Harry, Age: 16, Grades: 75"
    for person in persons:
        print(person.show())