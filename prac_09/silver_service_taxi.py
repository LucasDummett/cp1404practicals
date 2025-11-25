from prac_09.taxi import Taxi


class SilverServiceTaxi(Taxi):
    """Specialised version of a Car that includes probability for a silver service taxi"""
    flagfall = 4.50

    def __init__(self, fuel, name, fanciness):
        """Initialise a Taxi instance, based on sub-parent class Taxi and parent class Car."""  # Ask Lindsay about this
        super().__init__(fuel, name)
        self.fanciness = fanciness
        self.price_per_km *= fanciness

    def get_fare(self):
        """Return the price for the Silver Service Taxi trip."""
        return super().get_fare() + self.flagfall

    def __str__(self):
        """String representation of the Silver Service Taxi class."""
        return f"{super().__str__()} plus flagfall of ${self.flagfall:.2f}"

