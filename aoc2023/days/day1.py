def get_first_digit(ls: list[str]) -> int | None:
    for el in ls:
        if el.isdigit():
            return int(el)

    return None


def line_to_num(line: str) -> int:
    ls = list(line)
    first_digit = get_first_digit(ls)

    ls.reverse()
    last_digit = get_first_digit(ls)

    return (first_digit * 10) + last_digit


def solution_part1(input: str) -> str:
    good_lines = filter(lambda line: len(line) != 0, iter(input.splitlines()))

    return str(sum(map(line_to_num, good_lines)))

