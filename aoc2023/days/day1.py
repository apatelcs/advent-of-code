def get_first_digit(line: str, with_words: bool = False, reverse: bool = False) -> int | None:
    normal_words = {
        "one": 1,
        "two": 2,
        "three": 3,
        "four": 4,
        "five": 5,
        "six": 6,
        "seven": 7,
        "eight": 8,
        "nine": 9,
    }

    reverse_words = {word[::-1]: digit for word, digit in normal_words.items()}

    digit_words = reverse_words if reverse else normal_words

    for i, el in enumerate(line):
        if el.isdigit():
            return int(el)
        if with_words:
            for word, digit in digit_words.items():
                if line.startswith(word, i):
                    return digit

    return None


def solution_part1(input: str) -> str:
    good_lines = filter(lambda line: len(line) != 0, iter(input.splitlines()))

    return str(sum(map(lambda line: (get_first_digit(line) * 10) + get_first_digit(line[::-1]), good_lines)))


def solution_part2(input: str) -> str:
    good_lines = filter(lambda line: len(line) != 0, iter(input.splitlines()))

    return str(sum(map(lambda line: (get_first_digit(line, True) * 10) + get_first_digit(line[::-1], True, True), good_lines)))

