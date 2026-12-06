import sys
from collections import defaultdict, deque
from copy import deepcopy
from pathlib import Path


def path(a: int, b: int, lights):
    visited = set()
    Q = deque([(c, [a]) for c in lights[a]])
    while Q:
        c, nodes = Q.popleft()

        if c in visited:
            continue
        visited.add(c)

        nodes.append(c)
        if c == b:
            return nodes

        for x in lights[c]:
            Q.append((x, deepcopy(nodes)))


def rotate(grid):
    n_r, n_c = len(grid), len(grid[0])
    return [[grid[r][c] for r in range(n_r)] for c in range(n_c - 1, -1, -1)]


def flip(grid: list[list[int]]):
    new_grid = []
    for i in range(len(grid) - 1, -1, -1):
        new_grid.append([])
        for j in range(len(grid[0])):
            new_grid[-1].append(grid[i][j])
    return new_grid


def coord_of(grid: list[list[int]], ids: list[int]):
    coords = {id: None for id in ids}
    for i, row in enumerate(grid):
        for j, light in enumerate(row):
            if light in coords:
                coords[light] = i, j
    return coords


def dist(x: tuple[int, int], y: tuple[int, int]) -> tuple[int, int]:
    return x[0] - y[0], x[1] - y[1]


def orient(grid, kd_1_2, kd_1_3):
    for _ in range(2):
        for _ in range(4):
            cc = coord_of(grid, [1, 2, 3])
            if dist(cc[1], cc[2]) == kd_1_2 and dist(cc[1], cc[3]) == kd_1_3:
                return grid, cc
            grid = rotate(grid)
        grid = flip(grid)


def both_parts(
    lights: dict[int, set[int]],
    known_coords: dict[str, tuple[int, int]],
    id_to_look: int,
) -> int:
    corners = set()
    for l, c in lights.items():
        if len(c) == 2:
            corners.add(l)

    sorted_cs = sorted(corners)
    left, c2, c3, _ = sorted_cs  # sort so it's consistent
    to_c2 = path(left, c2, lights)
    to_c3 = path(left, c3, lights)

    grid = []
    if len(to_c2) > len(to_c3):
        grid.append(to_c3)
        right = to_c3[-1]
    else:
        grid.append(to_c2)
        right = to_c2[-1]

    to_place = set(lights.keys()).difference(grid[0])
    while True:
        if not to_place:
            break

        left = lights[left].intersection(to_place).pop()
        right = lights[right].intersection(to_place).pop()
        grid.append(path(left, right, lights))
        to_place.difference_update(grid[-1])

    kd_1_2 = dist(known_coords[1], known_coords[2])
    kd_1_3 = dist(known_coords[1], known_coords[3])

    grid, current_coords = orient(grid, kd_1_2, kd_1_3)
    o_r, o_c = dist(known_coords[1], current_coords[1])
    r, c = coord_of(grid, [id_to_look])[id_to_look]
    a_r, a_c = r + o_r, c + o_c

    middle = grid[len(grid) // 2][len(grid[0]) // 2]

    return middle, f"{a_r},{a_c}"


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"

    lights = defaultdict(set)
    for connections in input_path.read_text().strip().splitlines():
        light, con_to = connections.split("-")
        con_to = con_to.split(",")
        for c in con_to:
            c = int(c)
            light = int(light)
            lights[c].add(light)
            lights[light].add(c)

    if len(lights) > 9:
        known_coords = {1: (47, 30), 2: (29, 59), 3: (56, 35)}
        id_to_look = 2026
    else:
        known_coords = {1: (11, 20), 2: (10, 22), 3: (12, 20)}
        id_to_look = 7

    first, second = both_parts(lights, known_coords, id_to_look)
    print("FIRST PART", first)
    print("SECOND PART", second)
