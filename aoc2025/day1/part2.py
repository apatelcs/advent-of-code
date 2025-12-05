'''
Example input:
L2
L90
R40
R33

For each rotation, determine how many times it passed 0
- Start at current position
- Raw end = current +/- amount
- floor(amount / 100) = how many full rotations were performed
- amount mod 100 = remainder of rotation amount


Steps:
1. Convert input to list of tuples (ending dial positions, passed 0?)
2. Count number of times passed 0
'''


def rotate_and_count_zeros(rotation: str, position: int) -> tuple[int, int]:
    direction = rotation[0]
    amount = int(rotation[1:])

    full_rotations = amount // 100 
    remainder = amount % 100
    times_visited_zero = 0

    if direction == 'L':
        times_visited_zero = full_rotations + 1 if position - remainder <= 0 else full_rotations
        if position == 0:
            times_visited_zero -= 1

        return (times_visited_zero, (position - amount) % 100)
    
    times_visited_zero = full_rotations + 1 if position + remainder > 99 else full_rotations
    if position == 0:
        times_visited_zero -= 1
    return (full_rotations + 1 if position + remainder > 99 else full_rotations, (position + amount) % 100)


def parse_dial_list(rotations: str) -> list[int]:
    current_position = 50
    rotations_list = rotations.splitlines()
    zeros_visited = 0

    for rotation in rotations_list:
        zeros, current_position = rotate_and_count_zeros(rotation, current_position)
        zeros_visited += zeros

    return zeros_visited


def runner():
    with open('input.txt') as file:
        input = file.read()
        answer = parse_dial_list(input)

        print(f'Part 2 answer: {answer}')
