# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def add_time(initial, add):
    initial = str(initial)
    hh, mm = (int(i) for i in [initial[0:initial.index(initial[-2:])], initial[-2:]])
    
    _sum = mm + add
    while _sum >= 60:
        hh += 1
        _sum -= 60
        
    _sum = str(_sum)
    if len(_sum) == 1:
        _sum = f"0{_sum}"
    return int(''.join([str(hh), str(_sum)]))
    
def station_balance(filename, window_start, window_end):
    """
    Return a dict mapping station -> (departures, arrivals, net)

    Args:
        filename (str): The name of the trip file to read
        window_start (str): Start of the window, 'HH:MM' (inclusive)
        window_end (str): End of the window, 'HH:MM' (inclusive)
    
    Returns:
        dict mapping station (str) -> tuple(int, int, int), where the tuple is
        (departures, arrivals, net) with net = arrivals - departures.
        Only stations with at least one departure or arrival in the window
        are included. An empty dict is returned if there are none.
    """
    temp_dict = {}
    answer_dict = {}
    with open(filename, 'r') as my_file:
        contents = my_file.readlines()[1:]
        
    for trip in contents:
        if not trip.rstrip("\n"):
            continue
        trip_id, bike_id, from_station, to_station, depart_time, duration_min = trip.rstrip("\n").split(",")
        hh, mm = (int(i) for i in depart_time.split(":"))
        
        new_depart_time = hh * 100 + mm
        ending_time = add_time(new_depart_time, int(duration_min))
        
        hh, mm = (int(i) for i in window_start.split(":"))
        formatted_window_start = hh * 100 + mm
        hh, mm = (int(i) for i in window_end.split(":"))
        formatted_window_end = hh * 100 + mm
        
        # print(trip_id, "Depart", new_depart_time, formatted_window_start, formatted_window_end)
        if new_depart_time >= formatted_window_start and new_depart_time <= formatted_window_end:
            # Departure
            # print(f"Departure to {from_station}")
            if from_station not in answer_dict.keys():
                
                answer_dict[from_station] = [1, 0, 0]
            else:
                answer_dict[from_station][0] += 1
        # print(trip_id, "End", ending_time, formatted_window_start, formatted_window_end)
        if ending_time <= formatted_window_end and ending_time >= formatted_window_start:
            # print(f"Arrival to {to_station}")
            if to_station not in answer_dict.keys():
                answer_dict[to_station] = [0, 1, 0]
            else:
                answer_dict[to_station][1] += 1
        
    for key, value in answer_dict.items():
        departures, arrivals, net = value
        net = int(arrivals) - int(departures)
        temp_dict[key] = (departures, arrivals, net)
    
    # Modify the code below.
    return temp_dict
