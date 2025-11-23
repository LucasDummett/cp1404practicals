from prac_09.unreliable_car import UnreliableCar

i = 0
j = 0
number_0f_trials = 1000
success_margin = 0.05

while i != number_0f_trials:
    my_unreliable_car = UnreliableCar(100, "Test Car", 30)
    my_unreliable_car.drive(50)

    if my_unreliable_car.fuel == 50:
        j += 1
    my_unreliable_car.add_fuel(50)
    i += 1

lower_success_threshold = (1 - success_margin) * my_unreliable_car.reliability / 100 * number_0f_trials
upper_success_threshold = (1 + success_margin) * my_unreliable_car.reliability / 100 * number_0f_trials
print(f"Lower success threshold: {lower_success_threshold}")
print(f"Upper success threshold: {upper_success_threshold}")
if lower_success_threshold <= j <= upper_success_threshold:
    print(f"Success, margin within 5% of expected value ({j})")
else:
    print(f"Failure ({j})")
