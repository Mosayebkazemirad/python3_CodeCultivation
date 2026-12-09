#!/usr/bin/python3
# Model specialized plant types (Flower, Tree, Vegetable) inheriting from Plant


class Plant:
    """Base class holding common plant attributes and behaviors."""

    def __init__(self, name: str, height: float, age: int) -> None:
        """Initialize common features shared by all plants."""
        self.name = name
        self.height = round(height, 1)
        self._age = age

    def grow(self, amount: float = 1.0) -> None:
        """Increase plant height by the given amount in cm."""
        self.height = round(self.height + amount, 1)

    def age(self, days: int = 1) -> None:
        """Increase plant age by the given number of days."""
        self._age += days

    def show(self) -> None:
        """Print standard plant information."""
        print(f"{self.name}: {self.height}cm, {self._age} days old")


class Flower(Plant):
    """Specialized plant representing a flower with color and blooming."""

    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        """Initialize flower with parent attributes and color."""
        super().__init__(name, height, age)
        self.color = color
        self.is_bloomed = False

    def bloom(self) -> None:
        """Mark the flower as bloomed."""
        self.is_bloomed = True

    def show(self) -> None:
        """Print standard plant info plus flower details."""
        super().show()
        print(f"Color: {self.color}")
        if self.is_bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    """Specialized plant representing a tree with trunk diameter and shade."""

    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        """Initialize tree with parent attributes and trunk diameter."""
        super().__init__(name, height, age)
        self.trunk_diameter = round(trunk_diameter, 1)

    def produce_shade(self) -> None:
        """Display shade produced by the tree."""
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.height}cm long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        """Print standard plant info plus trunk diameter."""
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    """Specialized plant representing a vegetable with harvest & nutrition."""

    def __init__(
        self, name: str, height: float, age: int, harvest_season: str
    ) -> None:
        """Initialize vegetable with
        harvest season and nutrition starting at 0."""
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def grow(self, amount: float = 1.0) -> None:
        """Grow vegetable and increase its nutritional value."""
        super().grow(amount)
        self.nutritional_value += 0

    def age(self, days: int = 1) -> None:
        """Age vegetable and increase its nutritional value."""
        super().age(days)
        self.nutritional_value += days

    def show(self) -> None:
        """Print standard plant info plus vegetable details."""
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato.grow(42.0)
    tomato.age(20)
    tomato.show()
