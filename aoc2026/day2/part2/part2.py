from collections import Counter

waypoints = "roygbv"


def distance(start: str, dest: str) -> int:
    start_idx = waypoints.find(start)
    dest_idx = waypoints.find(dest)
    
    if start_idx < dest_idx:
        return dest_idx - start_idx
    
    return 6 - (start_idx - dest_idx)


def solution(filename: str) -> int:
    with open(filename, "r") as file:
        program = list(file.read().strip())
        waypoint_counts = Counter(program)

        total_distance = 0
        current = "r"
        for _ in program:
            dists = {}
            for waypoint in waypoints:
                if waypoint_counts[waypoint] > 0:
                    dists[waypoint] = distance(current, waypoint)

            sorted_dists = sorted(dists.items(), key=lambda item: item[1], reverse=True)
            next_waypoint = sorted_dists[0][0]
            distance_traveled = sorted_dists[0][1]

            current = next_waypoint
            total_distance += distance_traveled
            waypoint_counts[next_waypoint] -= 1

        return total_distance


sol = solution("./input.txt")
print(f"Day 2 Part 2 solution: {sol}")
