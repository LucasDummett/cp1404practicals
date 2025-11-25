from prac_09.silver_service_taxi import SilverServiceTaxi

my_taxi = SilverServiceTaxi(100, "Silver Service Taxi", 2)

my_taxi.drive(20)
print(my_taxi)

# Hummer Test
hummer = SilverServiceTaxi(200, "Hummer", 4)
print(hummer)

test_car = SilverServiceTaxi(100, "123CABS Taxi", 2)
test_car.drive(18)
first_fare = test_car.get_fare()
print(first_fare)

test_car.start_fare()
test_car.drive(20)
second_fare = test_car.get_fare()
print(second_fare)

assert my_taxi.fanciness == 2
assert first_fare == 48.8  # Rounding from $47.78
assert second_fare == 53.7
