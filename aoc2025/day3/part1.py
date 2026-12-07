def parse_banks(input: str):
    banks = input.splitlines()
    total_joltage = 0

    for bank in banks:
        digit_list = map(int, bank)
        ordered_digits = sorted(digit_list, reverse=True)
        highest = ordered_digits.pop(0)
        next_highest = ordered_digits.pop(0)
        bank_joltage = (highest * 10) + next_highest
        total_joltage += bank_joltage

    return total_joltage


def runner():
    with open('input.txt') as file:
        input = file.read()
        answer = parse_banks(input)

        print(f'Part 1 answer: {answer}')
    