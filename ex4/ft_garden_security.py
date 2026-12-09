#!/usr/bin/python3
# Protect plant height and age with encapsulation and input validation


class Plant:
    """Represent a plant with protected attributes and validated updates."""

    def __init__(self, name: str, height: float, age: int) -> None:
        """Initialize a plant and guard against negative height or age."""
        self._name = name
        if height < 0.0:
            print(f"{self._name}: Error, height can't be negative")
            self._height = 0.0
        else:
            self._height = round(height, 1)

        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            self._age = 0
        else:
            self._age = age

    def get_height(self) -> float:
        """Return the current height of the plant in centimeters."""
        return self._height

    def get_age(self) -> int:
        """Return the current age of the plant in days."""
        return self._age

    def set_height(self, height: float) -> None:
        """Update plant height if non-negative; otherwise reject change."""
        if height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = round(height, 1)
        print(f"Height updated: {self._height}cm")

    def set_age(self, age: int) -> None:
        """Update plant age if non-negative; otherwise reject change."""
        if age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._age = age
        print(f"Age updated: {self._age} days")

    def show(self) -> None:
        """Display the plant's current state."""
        print(
            f"Current state: {self._name}: "
            f"{self.get_height()}cm, {self.get_age()} days old"
        )


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print(
        f"Plant created: {rose._name}: "
        f"{rose.get_height()}cm, {rose.get_age()} days old"
    )
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-5)
    rose.set_age(-10)
    rose.show()
