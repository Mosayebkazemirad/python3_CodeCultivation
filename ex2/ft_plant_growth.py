#!/usr/bin/python3
# Simulate plant growth and aging over a seven-day period


class Plant:
    """Represent a plant whose height and age change over time."""

    def __init__(self, name: str, height: float, age: int) -> None:
        """Initialize a plant with name, height in cm, and age in days."""
        self.name = name
        self.height = round(height, 1)
        self.age = age

    def grow(self, amount: float = 0.8) -> None:
        """Increase the plant height by the given amount in cm."""
        self.height = round(self.height + amount, 1)

    def age_days(self, days: int = 1) -> None:
        """Advance the plant age by the given number of days."""
        self.age += days

    def show(self) -> None:
        """Display the plant's current height and age."""
        print(f"{self.name}: {self.height}cm, {self.age} days old")


def simulate_week(plant: Plant, daily_growth: float) -> None:
    """Simulate a 7-day growth period and print daily and weekly summary."""
    initial_height = plant.height
    plant.show()
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        plant.grow(daily_growth)
        plant.age_days(1)
        plant.show()

    total_growth = round(plant.height - initial_height, 1)
    print(f"Growth this week:\n{total_growth}cm")


def ft_plant_growth() -> None:
    """Run the weekly growth simulation for a plant."""
    print("Garden Plant Growth ===")
    rose = Plant("Rose", 25.0, 30)
    simulate_week(rose, 0.8)


if __name__ == "__main__":
    ft_plant_growth()
