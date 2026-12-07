#!/usr/bin/python3
class Plant:
    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")


Rose = Plant("Rose", 25, 30)
Cactus = Plant("Cactus", 15, 120)
Sunflower = Plant("Sunflower", 80, 45)
print("=== Garden Plant Registry ===")
Rose.show()
Sunflower.show()
Cactus.show()
