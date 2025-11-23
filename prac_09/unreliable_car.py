"""
CP1404/CP5632 Practical
unreliable car class
Estimate: 15 min
Actual: 10 min
"""
from random import randint
from prac_09.car import Car


class UnreliableCar(Car):
    """Specialised version of a Car that includes probability of car driving successfully"""

    def __init__(self, fuel, name, reliability):
        """Construct an UnreliableCar with fuel, a name, and an unreliability percentage."""
        super().__init__(fuel, name)
        self.reliability = reliability

    def drive(self, distance):
        """Return drive distance for object based on reliability probability."""
        if randint(0, 100) < self.reliability:
            return super().drive(distance)
        return 0

