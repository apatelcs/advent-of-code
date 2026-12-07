from collections import Counter


def parse_input(filename: str) -> list[int]:
    with open(filename, "r") as file:
        content = file.read()
        ids = content.split("\n")
        return [int(id) for id in ids[:-1]]


def solution(filename: str) -> int:
    ids = parse_input(filename)
    id_count = Counter(ids)
    sorted_ids = [k for k, _ in sorted(id_count.items(), key=lambda item: item[1], reverse=True)]
    # sorted_count = {k, v for k, v in sorted()}
    return sorted_ids[0] * sorted_ids[1] * sorted_ids[2]


sol = solution("./input.txt")
print(f"Day 1 Part 1 solution: {sol}")
