"""
Lucas Dummett
Estimate: 1 Hour
Actual:
"""
from prac_09.taxi import Taxi
from prac_09.silver_service_taxi import SilverServiceTaxi

MENU = "q)uit, c)hoose taxi, d)rive"

TAXIS = [Taxi(100, "Prius"), SilverServiceTaxi(100, "Limo", 2), SilverServiceTaxi(200, "Hummer", 4)]


def main():
    current_taxi = None
    total_cost = 0
    print("Lets drive!")
    print(MENU)
    choice = input(">>> ").strip().lower()
    while choice != "q":
        if choice == "d":
            handle_drive_choice(current_taxi, total_cost)
        elif choice == "c":
            current_taxi = handle_taxi_choice(current_taxi, total_cost)
        print(MENU)
        choice = input(">>>").strip().lower()


def handle_taxi_choice(current_taxi: Taxi | SilverServiceTaxi, total_cost: int) -> Taxi | SilverServiceTaxi:
    print("Taxis available:")
    for i, taxi in enumerate(TAXIS):
        print(f"{i} - {taxi}")
    taxi_choice = int(input("Choose taxi: "))
    try:
        current_taxi = TAXIS[taxi_choice]
        print(f"Bill to date: ${total_cost:.2f}")
    except IndexError:
        print("Invalid taxi choice")
        print(f"Bill to date: ${total_cost:.2f}")
    return current_taxi


def handle_drive_choice(current_taxi, total_cost: int):
    if current_taxi:
        current_taxi.start_fare()
        journey_length = float(input("Drive how far? "))
        trip_cost = calculate_trip_cost(current_taxi, journey_length)
        total_cost += trip_cost
        print(f"Your {current_taxi} cost you ${trip_cost}")
    else:
        print("You need to choose a taxi before you can drive")


def calculate_trip_cost(current_taxi: bool, journey_length: float):
    current_taxi.drive(journey_length)
    trip_cost = current_taxi.get_fare()
    return trip_cost


main()
