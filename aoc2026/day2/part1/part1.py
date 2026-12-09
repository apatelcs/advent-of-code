class Waypoint:
    def __init__(self, color: str):
        self.color = color
        self.next = None


red = Waypoint("r")
orange = Waypoint("o")
yellow = Waypoint("y")
green = Waypoint("g")
blue = Waypoint("b")
violet = Waypoint("v")

red.next = orange
orange.next = yellow
yellow.next = green
green.next = blue
blue.next = violet
violet.next = red


def solution(filename: str) -> int:
    with open(filename, "r") as file:
        program = list(file.read())

        distance = 0
        head = Waypoint("start")
        head.next = orange
        current = head

        while len(program) > 1:
            if current.color == program[0]:
                del program[0]

            distance += 1
            current = current.next

        return distance - 1


sol = solution("./input.txt")
print(f"Day 2 Part 1 solution: {sol}")
