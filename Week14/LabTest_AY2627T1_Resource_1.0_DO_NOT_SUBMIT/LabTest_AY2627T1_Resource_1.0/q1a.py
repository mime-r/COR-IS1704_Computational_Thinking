# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def count_problematic_trips(trips):
    """
    Return the number of problematic bus trips.

    Args:
        trips (list[tuple]): A list or tuples representnig bus trips. Each tuple 
        contains 3 elements: (route_number, number_of_passengers, delay_minutes)
    Returns:
        int: The number of problematic bus trips.
    """
    count = 0
    for route_number, number_of_passengers, delay_minutes in trips:
        if number_of_passengers > 40:
            count += 1
        elif delay_minutes >= 10:
            count += 1
    return count

