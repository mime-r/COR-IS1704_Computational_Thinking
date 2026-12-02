# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def bike_usage(filename):
    """
    Return a dict mapping bike_id -> [number_of_trips, total_duration_min]

    Args:
        filename (str): The name of the trip file to read
    
    Returns:
        dict mapping bike_id (str) -> list[int] of the form
        [number_of_trips, total_duration_min] for that bike.
        An empty dict is returned if the file contains no trips.
    """
    # Modify the code below.
    answer_dict = {}
    with open(filename, 'r') as my_file:
        contents = my_file.readlines()[1:]
    
    for trip in contents:
        # print(trip.rstrip("\n").split(","))
        if not trip.rstrip("\n"):
            continue
        trip_id, bike_id, from_station, to_station, depart_time, duration_min = trip.rstrip("\n").split(",")
        if bike_id not in answer_dict.keys():
            answer_dict[bike_id] = [1, int(duration_min)]
        else:
            answer_dict[bike_id][0] += 1
            answer_dict[bike_id][1] += int(duration_min)
    return answer_dict
