'''
Example input:
L2
L90
R40
R33

Steps:
1. Convert input to list of ending dial positions
2. Count number of 0s in list of dial positions
'''


def rotate(rotation: str, position: int) -> int:
    direction = rotation[0]
    amount = int(rotation[1:])

    if direction == 'L':
        return (position - amount) % 100
    
    return (position + amount) % 100


def parse_dial_list(rotations: str) -> int:
    current_position = 50
    rotations_list = rotations.splitlines()
    total_zeros = 0

    for rotation in rotations_list:
        current_position = rotate(rotation, current_position)
        if current_position == 0:
            total_zeros += 1 
    
    return total_zeros


def runner():
    with open('input.txt') as file:
        input = file.read()
        answer = parse_dial_list(input)

        print(f'Part 1 answer: {answer}')
