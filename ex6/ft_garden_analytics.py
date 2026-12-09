#!/usr/bin/python3
# Garden analytics system with nested Stats, classmethods, and inheritance


class Plant:
    """Base plant class with nested statistics tracking."""

    class Stats:
        """Nested helper class to record and display plant operation stats."""

        def __init__(self) -> None:
            """Initialize operation counters to zero."""
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def record_grow(self) -> None:
            """Increment grow counter."""
            self._grow_count += 1

        def record_age(self) -> None:
            """Increment age counter."""
            self._age_count += 1

        def record_show(self) -> None:
            """Increment show counter."""
            self._show_count += 1

        def display(self) -> None:
            """Print recorded statistics."""
            print(
                f"Stats: {self._grow_count} grow, "
                f"{self._age_count} age, {self._show_count} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        """Initialize a plant with name, height, age, and stats tracker."""
        self.name = name
        self.height = round(height, 1)
        self.age = age
        self.stats = self.Stats()

    @staticmethod
    def is_older_than_year(days: int) -> bool:
        """Check whether the given number of days exceeds 365."""
        return days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        """Create a default anonymous plant instance."""
        return cls("Unknown plant", 0.0, 0)

    def grow(self, amount: float = 1.0) -> None:
        """Increase plant height and record the grow event."""
        self.height = round(self.height + amount, 1)
        self.stats.record_grow()

    def age_up(self, days: int = 1) -> None:
        """Increase plant age and record the age event."""
        self.age += days
        self.stats.record_age()

    def show(self) -> None:
        """Display standard plant details and record the show event."""
        print(f"{self.name}: {self.height}cm, {self.age} days old")
        self.stats.record_show()

    def display_stats(self) -> None:
        """Display statistics header and counters for this plant."""
        print(f"[statistics for {self.name}]")
        self.stats.display()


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
        """Display plant info along with flower color and bloom status."""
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
        self.shade_count = 0

    def display_stats(self) -> None:
        """Display base plant stats plus shade production count."""
        super().display_stats()
        print(f"{self.shade_count} shade")

    def produce_shade(self) -> None:
        """Produce shade and increment the shade counter."""
        self.shade_count += 1
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.height}cm long and {self.trunk_diameter}cm wide"
        )

    def show(self) -> None:
        """Display plant info along with tree trunk diameter."""
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Seed(Flower):
    """Specialized flower that produces seeds upon blooming."""

    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        """Initialize seed-bearing flower with 0 initial seeds."""
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self) -> None:
        """Bloom the flower and generate seeds."""
        super().bloom()
        self.seeds = 42

    def show(self) -> None:
        """Display flower info along with seed count."""
        super().show()
        print(f"Seeds: {self.seeds}")


def display_plant_statistics(plant: Plant) -> None:
    """Display recorded statistics for any Plant or subclass instance."""
    plant.display_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_older_than_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_older_than_year(400)}")

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_plant_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    display_plant_statistics(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_plant_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_plant_statistics(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    display_plant_statistics(sunflower)
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age_up(20)
    sunflower.bloom()
    sunflower.show()
    display_plant_statistics(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    display_plant_statistics(unknown)
