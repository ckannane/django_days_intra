import random
from beverages import HotBeverage


class CoffeeMachine:

    class EmptyCup(HotBeverage):
        name = "empty cup"
        price = 0.90

        def description(self):
            return "An empty cup?! Gimme my money back!"

    class BrokenMachineException(Exception):
        def __init__(self):
            super().__init__("This coffee machine has to be repaired.")

    def __init__(self):
        self.drinks_served = 0
        self.is_broken = False

    def repair(self):
        self.drinks_served = 0
        self.is_broken = False

    def serve(self, beverage_class):
        if self.is_broken:
            raise CoffeeMachine.BrokenMachineException()

        self.drinks_served += 1

        if self.drinks_served > 10:
            self.is_broken = True
            raise CoffeeMachine.BrokenMachineException()

        if random.choice([True, False]):
            return beverage_class()
        else:
            return CoffeeMachine.EmptyCup()