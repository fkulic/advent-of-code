import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Point:
    x: int
    y: int

    def __add__(self, other: "Point") -> "Point":
        return Point(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "Point") -> "Point":
        return Point(self.x - other.x, self.y - other.y)

    def is_inside(self, dimensions: "Point") -> bool:
        return 0 <= self.x < dimensions.x and 0 <= self.y < dimensions.y


def part_one(trees: list[Point], dimensions: Point) -> int:
    squares = 0
    trees = set(trees)
    for p in trees:
        for i in range(1, dimensions.x):
            next_diag = p + Point(i, i)
            if not next_diag.is_inside(dimensions):
                break

            if next_diag not in trees:
                continue

            if p + Point(0, i) in trees and p + Point(i, 0) in trees:
                squares += 1

    return squares


def part_two(trees: list[Point]) -> int:
    squares = set()
    trees_set = set(trees)

    for i, p in enumerate(trees):
        for right in trees[i + 1 :]:
            d = right - p

            diag = right + Point(d.y, -d.x)
            if diag not in trees_set:
                continue

            left = p + Point(d.y, -d.x)
            if left in trees_set:
                squares.add(frozenset([p, right, diag, left]))

    return len(squares)


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"

    input_map = input_path.read_text().strip().splitlines()
    dimensions = Point(len(input_map), len(input_map[0]))
    trees = []
    for row, line in enumerate(input_map):
        for col, x in enumerate(line):
            if x == "#":
                trees.append(Point(row, col))

    print("FIRST PART", part_one(trees, dimensions))
    print("SECOND PART", part_two(trees))
