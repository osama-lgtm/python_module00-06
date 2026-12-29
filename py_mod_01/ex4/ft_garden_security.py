class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._height: float = 0.0
        self._age: int = 0
        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def set_height(self, height: float) -> None:
        if height >= 0:
            self._height = height
            print(f"Height updated: {height}cm")
        else:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")

    def set_age(self, age: int) -> None:
        if age >= 0:
            self._age = age
            print(f"Age updated: {age} days")
        else:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")


def main() -> None:
    print("=== Garden Security System ===")
    plant = Plant("Rose", 15.0, 10)
    print(
        f"Plant created: {plant.name}: "
        f"{plant.get_height()}cm, {plant.get_age()} days old"
    )
    plant.set_height(25.0)
    plant.set_age(30)
    plant.set_height(-5.0)
    plant.set_age(-3)
    print(
        f"Current state: {plant.name}: "
        f"{plant.get_height()}cm, {plant.get_age()} days old"
    )
