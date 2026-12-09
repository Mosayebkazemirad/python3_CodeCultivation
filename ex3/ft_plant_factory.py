#!/usr/bin/python3
# Create multiple plants with initial values and display them cleanly


class Plant:
    """Represent a plant initialized with starting attributes."""

    def __init__(self, name: str, start_height: float, start_age: int) -> None:
        """Initialize a plant with name, starting height, and starting age."""
        self.name = name
        self.height = round(start_height, 1)
        self.age = start_age

    def grow(self, amount: float = 1.0) -> None:
        """Increase the plant height by the given amount in centimeters."""
        self.height = round(self.height + amount, 1)

    def show(self) -> None:
        """Display the created plant information."""
        print(f"Created: {self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 120)

    print("=== Plant Factory Output ===")
    rose.show()
    oak.show()
    cactus.show()
    sunflower.show()
    fern.show()
