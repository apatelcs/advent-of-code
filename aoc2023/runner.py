import argparse

from days import day1

COMPLETED_DAYS = ["1"]


def read_input(day_number: str) -> str:
    contents = ""
    file_path = f"./inputs/day-{day_number}.txt"

    with open(file_path, "r") as input_file:
        contents = input_file.read()

    return contents


def solve_day(day_number: str) -> tuple[str, str]:
    if day_number == "1":
        input = read_input(day_number)
        return day1.solution_part1(input), day1.solution_part2(input)

    return "", ""


def solve_all() -> list[tuple[str, str]]:
    output = []

    for day in COMPLETED_DAYS:
        output.append(solve_day(day))

    return output


def main() -> None:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("-d", "--day", type=str, help="Run for specific [d]ay number")
    group.add_argument("-a", "--all", action="store_true", help="Run [a]ll")

    args = parser.parse_args()
    day = args.day
    all = args.all

    if all:
        all_solns = solve_all()
        for i, soln in enumerate(all_solns):
            print(f"Day {i + 1}\nPart 1: {soln[0]}, Part 2: {soln[1]}")
    else:
        soln_p1, soln_p2 = solve_day(day)
        print(f"Day {day}\nPart 1: {soln_p1}, Part 2: {soln_p2}")


if __name__ == "__main__":
    main()

