mobile_plans = (
    #OC, SMS, LD
    (80, 300, 0.1), # Combo 1
    (200, 500, 2), # Combo 2
    (300, 1000, 3), # Combo 3
    (400, 1500, 4), # Combo 4
    (800, 2000, 10) # Combo 5
)

plan_num = -1 # only +ve if found

print("Please tell us your monthly usage requirements.\n")
min_out_calls = int(input("What's the minimum outgoing calls (in mins) you need? "))
min_sms_num = int(input("What's the minimum number of SMS/MMS you need? "))
min_data_gb = float(input("What's the minimum number of data (in GB) you need? "))

for combo_num, combo_details in enumerate(mobile_plans):
    max_out_calls, max_sms_num, max_data_gb = combo_details
    if min_out_calls > max_out_calls or min_sms_num > max_sms_num or min_data_gb > max_data_gb:
        # Not matched, move on to next combo
        continue
    else:
        # Matched, exit for loop
        plan_num = combo_num + 1
        break

if plan_num > 0:
    print(f"We recommend Combo {plan_num}")
else:
    print("Sorry! We don't have any plan that satisfies your requirements.")