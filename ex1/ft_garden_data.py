#!/usr/bin/python3
# Model a plant with basic attributes and display its details


class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    cactus = Plant("Cactus", 15, 120)
    sunflower = Plant("Sunflower", 80, 45)

    print("=== Garden Plant Registry ===")
    rose.show()
    sunflower.show()
    cactus.show()
