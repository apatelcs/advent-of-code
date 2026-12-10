def find_num_squares_for_point(cols: int, rows: int, x: int, y: int, trees: set[tuple[int, int]]) -> int:
    edge_length = 1
    num_squares = 0
    while (x + edge_length) < cols and (y + edge_length) < rows:
        if (x + edge_length, y) in trees and (x, y + edge_length) in trees and (x + edge_length, y + edge_length) in trees:
            num_squares += 1
        edge_length += 1
    
    return num_squares


def solution(filename: str) -> int:
    with open(filename, "r") as file:
        content = file.read().strip()
        rows = content.split("\n")

        trees = set()
        for i, row in enumerate(rows):
            for j, item in enumerate(row):
                if item == "#":
                    trees.add((j, i))

        num_squares = 0
        for tree in trees:
            num_squares += find_num_squares_for_point(len(rows[0]), len(rows), tree[0], tree[1], trees)

        return num_squares


sol = solution("./input.txt")
print(f"Day 3 Part 1 solution: {sol}")
