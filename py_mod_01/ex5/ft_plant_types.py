class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name.capitalize()
        self._height = height
        self._age = age

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def age(self) -> None:
        self._age += 1

    def grow(self) -> None:
        self._height = round(self._height + 0.8, 1)

    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self) -> None:
        print(f"[asking the {self.name} to bloom]")
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self._bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._shade = False

    def produce_shade(self) -> None:
        print(f"[asking the {self.name} to produce shade]")
        self._shade = True

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")
        if self._shade:
            print(
                f"Tree {self.name} now produces a shade of "
                f"{self._height}cm long and {self.trunk_diameter}cm wide."
            )


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        nutritional_value: int = 0,
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")


def main() -> None:
    flower = Flower("rose", 15.0, 10, "red")
    tree = Tree("oak", 200.0, 365, 5.0)
    vegetable = Vegetable("tomato", 5.0, 10, "April", 0)

    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower.show()
    flower.bloom()
    flower.show()

    print("\n=== Tree")
    tree.show()
    tree.produce_shade()
    tree.show()

    print("\n=== Vegetable")
    vegetable.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        vegetable.grow()
        vegetable.age()
    vegetable.show()


if __name__ == "__main__":
    main()
