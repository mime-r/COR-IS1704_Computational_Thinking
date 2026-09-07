import math

flag_down_fare = float(input("What's the flag-down fare: $"))
rate_per_400 = float(input("What's the rate per 400 meters within 9.8km? $"))
rate_per_350 = float(input("What's the rate per 350 meters beyond 9.8km? $"))
distance_travelled = float(input("What's the distance traveled (in meters)? "))
peak_period = input("Is the ride during a peak period? [yes/no] ") == "yes"
midnight_6am_period = False
if not peak_period:
    midnight_6am_period = input("Is the ride between midnight and 6am? [yes/no] ") == "yes"
location_surcharge = input("Is there any location surcharge? [yes/no] ") == "yes"
location_surcharge_amt = 0
if location_surcharge:
    location_surcharge_amt = float(input("What's the amount of location surcharge? $"))

total_amt = flag_down_fare

if distance_travelled > 1000:
    if distance_travelled <= 9800:
        total_amt += math.ceil((distance_travelled - 1000) / 400) * rate_per_400
    else:
        total_amt += (math.ceil(8800 / 400) * rate_per_400) + (math.ceil((distance_travelled - 9800) / 350) * rate_per_350)

if peak_period:
    total_amt = total_amt * 1.25
if midnight_6am_period:
    total_amt = total_amt * 1.5

total_amt += location_surcharge_amt

print(
    f"The total fare is ${
        round(total_amt, 2)
    }"
)