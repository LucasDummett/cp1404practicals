from prac_09.unreliable_car import UnreliableCar


number_0f_trials = 1000
success_margin = 0.05
successes = 0
i = 0
while i < number_0f_trials:
    my_unreliable_car = UnreliableCar(100, "Test Car", 30)
    my_unreliable_car.drive(100)
    if my_unreliable_car._odometer > 0:
        successes += 1
    i += 1

expected_successes = my_unreliable_car.reliability / 100 * number_0f_trials

lower_success_threshold = (1 - success_margin) * expected_successes
upper_success_threshold = (1 + success_margin) * expected_successes

print(f"Lower success threshold: {lower_success_threshold}")
print(f"Upper success threshold: {upper_success_threshold}")
if lower_success_threshold <= successes <= upper_success_threshold:
    print(f"Success, margin within 5% of expected value ({successes} Successes)")
else:
    print(f"Failure ({successes} Successes)")
