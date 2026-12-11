import heapq
import sys
from collections import defaultdict, deque
from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __add__(self, other: "Point") -> "Point":
        return Point(self.x + other.x, self.y + other.y)

    def man_distance(self, other: "Point"):
        return abs(self.x - other.x) + abs(self.y - other.y)


DIRECTIONS = {
    "U": Point(-1, 0),
    "D": Point(1, 0),
    "L": Point(0, -1),
    "R": Point(0, 1),
}


def get_shortest_path(
    robots: list[Point], shelters: set[Point], paths: set[Point]
) -> int:
    visited = set()
    distances = [1000000 for r in robots]
    Q = deque([(id, pos, 0) for id, pos in enumerate(robots)])
    while Q:
        id, p, d = Q.popleft()
        if id in distances:
            continue

        if (p, id) in visited:
            continue

        visited.add((p, id))

        for dir in DIRECTIONS.values():
            new_p = p + dir
            if new_p in shelters:
                distances[id] = d + 1, new_p
            elif new_p in paths:
                Q.append((id, new_p, d + 1))

    return distances


def get_cost(robots: tuple[Point, ...], shelters: tuple[Point, ...]) -> int:
    return max(
        (r.man_distance(s) for r, s in zip(robots, shelters)),
        default=0,
    )


@dataclass(order=True)
class QElem:
    priority: int
    distance: int = field(compare=False)
    poses: tuple[Point, ...] = field(compare=False)


def get_shortest_path_2(
    robots: tuple[Point, ...], shelters: tuple[Point, ...], paths: set[Point]
) -> int:
    visited = set()
    Q = [QElem(0, 0, robots)]
    while Q:
        e = heapq.heappop(Q)
        d, poses = e.distance, e.poses
        if poses in visited:
            continue
        visited.add(poses)

        for dir in DIRECTIONS.values():
            new_poses = []
            for p in poses:
                new_p = p + dir
                if new_p in paths:
                    new_poses.append(new_p)
                else:
                    new_poses.append(p)
            new_poses = tuple(new_poses)
            if new_poses == shelters:
                return d + 1
            else:
                heapq.heappush(
                    Q, QElem(get_cost(new_poses, shelters) + d, d + 1, new_poses)
                )


def both_parts(
    robots: list[list[Point]], shelters: list[set[Point]], paths: list[set[Point]]
) -> int:
    first = 1
    r_shalters = []
    for i in range(len(robots)):
        r_shalters.append([])
        sum_p = 0
        for d, s in get_shortest_path(robots[i], shelters[i], paths[i]):
            r_shalters[-1].append(s)
            sum_p += d
        first *= sum_p

    second = 1
    for i in range(len(robots)):
        second *= get_shortest_path_2(tuple(robots[i]), tuple(r_shalters[i]), paths[i])

    return first, second


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    blocked = set()
    wires = defaultdict(set)
    damaged = set()

    assert input_path.is_file(), "Not file"

    shelters = []
    robots = []
    paths = []

    in_data = input_path.read_text().strip()
    areas = in_data.split("\n\n")

    for a in areas:
        robots.append([])
        shelters.append(set())
        paths.append(set())
        for i, line in enumerate(a.splitlines()):
            for j, c in enumerate(line):
                p = Point(i, j)
                match c:
                    case "#":
                        continue
                    case "@":
                        robots[-1].append(p)
                    case "S":
                        shelters[-1].add(p)
                paths[-1].add(p)

    first, second = both_parts(robots, shelters, paths)
    print("FIRST PART", first)
    print("SECOND PART", second)
