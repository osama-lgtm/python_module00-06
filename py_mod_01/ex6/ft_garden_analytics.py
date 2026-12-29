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

    @classmethod
    def anonymous(cls):
        return cls("unknown", 0, 0)

    @staticmethod
    def check_age(age):
        print(f"Is, {age} days more than a year? ->", end = ' ')
        if (age > 365):
            print("True")
        else:
            print("False")
    def show(self) -> None:
        print(f"{self.name}: {self._height}cm, {self._age} days old")

class Seed(Plant):
    def __init__(self, name, quantity):
        super(Flower).__init__(name)
        self.quantity = quantity
    def grow():
        super(Flower).grow()

    def age():
        super(Flower).age()

    def bloom():
        super(Flower).bloom()

class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self) -> None:
        print(f"[asking the {self.name} to bloom]")
        self._bloomed = True
    no_of_grow = 0
    no_of_age = 0
    def grow(self) -> None:
        super().grow()
        self.no_of_grow += 1
    def age(self) -> None:
        super().age()
        self.no_of_age += 1
    def show(self) -> None:
        super().show()
        print(f"Color: {self.color}")
        if self._bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._shade = False
    def grow(self) -> None:
        super().grow()
        self.no_of_grow += 1
    def age(self) -> None:
        super().age()
        self.no_of_age += 1
    def produce_shade(self) -> None:
        print(f"[asking the {self.name} to produce shade]")
        self._shade = True

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")
        if self._shade:
            print(f"Tree {self.name} now produces a shade of {self._height}cm long and {self.trunk_diameter}cm wide.")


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

    no_of_grow = 0
    no_of_age = 0
    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1
        self.no_of_grow += 1

    def age(self):
        super().grow()
        self.no_of_age += 1

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(f"Nutritional value: {self.nutritional_value}")

def main():
    plant = Flower("rose", 15, 23, "red", False)
    plant1 = Tree("oak", 200, 340, 5)
    plant2 = Vegetable("carrot", 23, 30, "march", 0)
    plant3 = Seed()
