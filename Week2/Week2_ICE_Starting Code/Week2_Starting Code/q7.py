# This line of code prompts the user for a system time.
input_str = input('Please enter the system time (in seconds): ')
# import time
# input_str = time.time()

################################################################################
# Complete the code below to get the correct numbers of days, hours, minutes and seconds.

rounded_off = int(input_str)
num_days    = rounded_off // (60 * 60 * 24)  # Total seconds divided by seconds in a day
num_hours   = (rounded_off // (60 * 60)) % 24 # Total hours, then leftover hours in the current day
num_minutes = (rounded_off // 60) % 60        # Total minutes, then leftover minutes in the current hour
num_seconds = rounded_off % 60     
# Put your code below





################################################################################
# DO NOT MODIFY THE CODE BELOW!!!

# This line of code displays the results.
print('Based on this system time, ' + str(num_days) + ' days, ' + str(num_hours) + ' hours, ' + str(num_minutes) + ' minutes and ' + str(num_seconds) + ' seconds have passed since 1 January 1970 00:00:00 UT.')