"""
Lucas Dummett
Estimate: 1 Hour
Actual:
"""
from prac_09.taxi import Taxi
from prac_09.silver_service_taxi import SilverServiceTaxi

MENU = "q)uit, c)hoose taxi, d)rive"

taxis = [Taxi(100.0, "Prius"), SilverServiceTaxi(100.0, "Limo", 2), SilverServiceTaxi(200.0, "Hummer", 4)]


def main():
    current_taxi = None
    total_cost = 0
    print("Lets drive!")
    print(MENU)
    choice = input(">>> ").strip().lower()
    while choice != "q":
        if choice == "d":
            total_cost = handle_d_choice(current_taxi, total_cost)

        elif choice == "c":
            current_taxi = handle_taxi_choice(current_taxi)

        print(f"Bill to date: ${total_cost:.2f}")
        print(MENU)
        choice = input(">>>").strip().lower()

    print("Taxis are now:")
    display_taxis()


def handle_d_choice(current_taxi, total_cost):
    if current_taxi:
        current_taxi.start_fare()
        journey_length = float(input("Drive how far? "))
        trip_cost = calculate_trip_cost(current_taxi, journey_length)
        total_cost += trip_cost
        print(f"Your {current_taxi} cost you ${trip_cost}")
    else:
        print("You need to choose a taxi before you can drive")
    return total_cost


def handle_taxi_choice(current_taxi):
    print("Taxis available:")
    display_taxis()
    taxi_choice = int(input("Choose taxi: "))
    try:
        current_taxi = taxis[taxi_choice]
    except IndexError:
        print("Invalid taxi choice")
    return current_taxi


def display_taxis():
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")


def calculate_trip_cost(current_taxi, journey_length):
    current_taxi.drive(journey_length)
    trip_cost = current_taxi.get_fare()
    return trip_cost


main()
