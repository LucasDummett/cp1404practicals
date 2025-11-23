"""
Lucas Dummett
Estimate: 1 Hour
Actual: 2.5 Hours
"""
from prac_09.taxi import Taxi
from prac_09.silver_service_taxi import SilverServiceTaxi

MENU = "q)uit, c)hoose taxi, d)rive"


def main():
    """Main function for running the Taxi simulator which uses: Taxi and SilverServiceTaxi classes."""
    taxis = [Taxi(100.0, "Prius"), SilverServiceTaxi(100.0, "Limo", 2), SilverServiceTaxi(200.0, "Hummer", 4)]
    current_taxi = None
    total_cost = 0.0
    print("Lets drive!")
    print(MENU)
    choice = input(">>> ").strip().lower()
    while choice != "q":
        if choice == "d":
            total_cost = handle_drive_choice(current_taxi, total_cost)

        elif choice == "c":
            current_taxi = handle_taxi_choice(taxis)

        else:
            print("Invalid option")

        print(f"Bill to date: ${total_cost:.2f}")
        print(MENU)
        choice = input(">>>").strip().lower()
    print(f"Total trip cost: ${total_cost:.2f}")
    print("Taxis are now:")
    display_taxis(taxis)


def handle_drive_choice(current_taxi, total_cost):
    """Handle drive menu option."""
    if current_taxi:
        current_taxi.start_fare()
        journey_length = float(input("Drive how far? "))
        trip_cost = calculate_trip_cost(current_taxi, journey_length)
        total_cost += trip_cost
        print(f"Your {current_taxi.name} trip cost you ${trip_cost:.2f}")
    else:
        print("You need to choose a taxi before you can drive")
    return total_cost


def handle_taxi_choice(taxis):
    """Handle taxi selection menu option."""
    print("Taxis available:")
    display_taxis(taxis)
    try:
        taxi_choice = int(input("Choose taxi: "))
        current_taxi = taxis[taxi_choice]
    except (ValueError, IndexError):
        print("Invalid taxi choice")
        current_taxi = None
    return current_taxi


def display_taxis(taxis):
    """Iteratively display list of taxis."""
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")


def calculate_trip_cost(current_taxi, journey_length):
    """Calculate trip cost given journey length."""
    current_taxi.drive(journey_length)
    trip_cost = current_taxi.get_fare()
    return trip_cost


main()
