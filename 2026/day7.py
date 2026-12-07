import sys
from dataclasses import dataclass
from pathlib import Path

from sympy import Matrix


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    @classmethod
    def parse(cls, x_y: str) -> "Point":
        x, y = x_y.split(",")
        return cls(int(x), int(y))

    @classmethod
    def between(cls, a: "Point", b: "Point") -> "Point":
        c = a + b
        return cls(c.x // 2, c.y // 2)

    def __add__(self, other: "Point") -> "Point":
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Point") -> "Point":
        return Point(self.x - other.x, self.y - other.y)


class Locations:
    def __init__(self, locations, from_inst, betw_inst):
        self.locations, self.from_inst, self.betw_inst = locations, from_inst, betw_inst

    def location_of(self, a):
        if a in self.betw_inst:
            b, c = self.betw_inst[a]
            self.locations[a] = Point.between(self.location_of(b), self.location_of(c))
        elif a in self.from_inst:
            b, offset = self.from_inst[a]
            self.locations[a] = self.location_of(b) + offset

        return self.locations[a]


def part_one(instructions: list[str]) -> str:
    locations = {}
    from_inst = {}
    betw_inst = {}
    for row in instructions:
        parts = row.split()
        name = parts[0]
        match len(parts):
            case 4:
                locations[name] = Point.parse(parts[-1])
            case 5:
                from_inst[name] = parts[-1], Point.parse(parts[2])
            case 6:
                betw_inst[name] = parts[-3], parts[-1]

    l = Locations(locations, from_inst, betw_inst)
    shovel = l.location_of("SHOVEL")
    return f"{shovel.x},{shovel.y}"


def part_two(instructions: list[str]) -> str:
    all_names = set()
    equations = []

    for row in instructions:
        parts = row.split()
        a = parts[0]
        all_names.add(a)
        match len(parts):
            case 4:
                # a = k
                left = {a: 1}
                x, y = parts[-1].split(",")
                right = int(x), int(y)
            case 5:
                # a = k + b -> a - b  = k
                b = parts[-1]
                left = {a: 1, b: -1}
                x, y = parts[2].split(",")
                right = int(x), int(y)
                all_names.add(b)

            case 6:
                # a = (b + c) / 2 -> 2a - b - c = 0
                b, c = parts[-3], parts[-1]
                left = {a: 2, b: -1, c: -1}
                right = 0, 0
                all_names.add(b)
                all_names.add(c)

        equations.append((left, right))

    rows, rhs = [], []
    all_names = list(all_names)
    for l, r in equations:
        rows.append([l.get(name, 0) for name in all_names])
        rhs.append(r)

    M = Matrix(rows)
    b = Matrix(rhs)
    sol, _ = M.gauss_jordan_solve(b)

    i = all_names.index("X")
    x, y = sol[i, 0], sol[i, 1]
    return f"{x},{y}"


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"
    instructions = input_path.read_text().strip().splitlines()

    print("FIRST PART", part_one(instructions))
    print("SECOND PART", part_two(instructions))
