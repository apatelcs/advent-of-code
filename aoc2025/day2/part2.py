import re


def range_string_to_tuple(range_str: str) -> tuple[str, str]:
    split_string = range_str.split(sep='-')
    return (split_string[0], split_string[1])


def parse_id_ranges(ranges_input: str) -> list[tuple[str, str]]:
    ranges_with_dashes = ranges_input.split(sep=',')
    ranges = map(range_string_to_tuple, ranges_with_dashes)
    return ranges


def is_id_invalid(id: str) -> bool:
    regex_pattern = r'(\d+)\1+'
    return re.fullmatch(regex_pattern, id)


def runner():
    with open('input.txt') as file:
        input = file.read()
        ranges = parse_id_ranges(input)

        invalid_total = 0

        for start, end in ranges:
            for id in range(int(start), int(end) + 1):
                if is_id_invalid(str(id)):
                    invalid_total += id

        print(f'Part 2 answer: {invalid_total}')
