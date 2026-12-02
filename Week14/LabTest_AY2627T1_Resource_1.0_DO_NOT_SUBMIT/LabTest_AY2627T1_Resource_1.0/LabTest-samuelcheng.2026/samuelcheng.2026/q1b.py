# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026

def get_suitable_rooms(rooms, num_students):
    """
    Creates a list of suitable study rooms

    Args:
        rooms (list[tuple]): A list of tuples representing study rooms. Each tuple
        contains 4 elements: (room_name, capacity, has_projector, is_available)
    
    Returns:
        list[str]: a list of study room names satisfying the criteria

    """
    list_of_rooms = []
    for room_name, capacity, has_projector, is_available in rooms:
        if capacity >= num_students:
            if has_projector and is_available:
                list_of_rooms.append(room_name)
    return list_of_rooms
        
