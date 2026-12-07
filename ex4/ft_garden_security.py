#!/usr/bin/python3
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        if height < 0.0:
            print("Height value is invalid")
            height = 0.0
        if age < 0:
            print("Age value is invalid")
            age = 0

        self._name = name
        self._height = round(height, 1)
        self._age = age

    def grow(self, amount: float = 1.0) -> None:
        self._height += amount

    def age(self, days: int = 1) -> None:
        self._age += days

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"\t{self._name}: Error, height can't be negative")
            print("\tHeight update rejected\n")
            return
        self._height = round(height, 1)
        print(f"\tHeight updated: {self._height}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"\t{self._name}: Error, age can't be negative")
            print("\tAge update rejected\n")
            return
        self._age = age
        print(f"\tAge updated: {self._age} days\n")

    def show(self) -> None:
        print(
            f"Current state: {self._name}: {self.get_height()}cm,"
            f"{self.get_age()} days old"
        )


class Vegetable(Plant):
    def __init__(
        self, name: str, height: float, age: int, harvest_season: str
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def grow(self, amount: float = 1.0) -> None:
        super().grow(amount)
        self.nutritional_value += 5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += days

    def show(self) -> None:
        print("=== Vegetable")
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


if __name__ == "__main__":
    rose = Plant("Rose", 15, 10)

    print("=== Garden Security System ===")
    print(
        f"Plant created: {rose._name}: {rose._height}cm,"
        f"{rose._age} days old\n"
    )

    rose.set_height(25)
    rose.set_age(30)

    rose.set_height(-25)
    rose.set_age(-30)

    rose.show()
