# Name: Samuel Cheng Wei En
# Email ID: samuelcheng.2026
       
def rotate(puzzle, N, move):
    """
    Perform a rotation of the puzzle as described in the test paper.

    Args:
        puzzle (str): The puzzle, a row-major string of upper-case letters
        N      (int): The number of rows or columns, where 0 < N < 6
        move   (str): A two-character string. The first character is the row or column
                      to rotate, where 0 <= ix < N. The second character is either 'U',
                      'D','L', or 'R', indicating the direction of rotation.
    
    Returns:
        A string representation of the puzzle after being transformed.
        The string is in row-major form.
    """
    puzzle_array = []
    index = N
    pointer = 0
    while (pointer + N) < len(puzzle):
        puzzle_array.append([i for i in puzzle[pointer:pointer+N]])
        pointer = pointer + N
    
    number_moved, direction = int(move[0]), move[1]
    
    if direction == "L":
        puzzle_array[number_moved] = puzzle_array[number_moved][1:] + puzzle_array[number_moved][:1]
    if direction == "R":
        puzzle_array[number_moved] = puzzle_array[number_moved][-1:] + puzzle_array[number_moved][:-1]
    if direction == "U":
        
        storage = [i[number_moved] for i in puzzle_array]
        for i, element in enumerate(puzzle_array):
            puzzle_array[i][number_moved] = storage[-(i+1)]
    if direction == "D":
        storage = [i[number_moved] for i in puzzle_array]
        for i in range(len(puzzle_array)-1, -1, -1):
            puzzle_array[i][number_moved] = storage[-(i-1)]
    
    constructor = ""
    for i in puzzle_array:
        for j in i:
            constructor += j
    return constructor