#!/usr/bin/python3
class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = round(height, 1)
        self.day = age
        self.count = 1

    def grow(self, amount: float) -> None:
        self.height += round(amount, 1)

    def age(self, days: int = 1) -> None:
        self.day += days

    def show(self) -> None:
        print(f"  {self.name}: {round(self.height, 1)}cm, {self.day} days old")


def simulate_week(plant: Plant, daily_growth: float) -> None:
    initial_height = round(plant.height, 1)
    plant.show()
    for _ in range(7):
        print(f"\n\t=== Day{plant.count}===")
        plant.count += 1
        plant.grow(daily_growth)
        plant.age(1)
        plant.show()

    total_growth = round((plant.height - initial_height), 1)
    print(f"Total growth this week: +{total_growth}cm\n")


def ft_plant_growth() -> None:
    rose = Plant("Rose", 25.0, 30)
    print("=== Garden Plant Growth ===")
    simulate_week(rose, 0.8)


if __name__ == "__main__":
    ft_plant_growth()
