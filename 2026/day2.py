import sys
from collections import Counter
from pathlib import Path


def travel(current: str, instruction: str) -> int:
    ahead = ("roygbv" * 2).split(current, 1)[-1]
    n = ahead.find(instruction) + 1
    return n


def part_one(instructions: str) -> int:
    c = 0
    current = "r"
    for instruction in instructions:
        c += travel(current, instruction)
        current = instruction
    return c


def part_two(instructions: str) -> int:
    total = 0

    c = Counter(instructions)

    current = "r"
    while True:
        total += 6 * c.get(current, 0)
        del c[current]

        if not c:
            break

        distances = []
        for b in c:
            if b != current:
                distance = travel(current, b)
                distances.append((b, distance))
        next, distance_to = sorted(distances, key=lambda x: x[1], reverse=True)[0]

        total += distance_to
        current = next
        c[current] -= 1

    return total


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"

    instructions = input_path.read_text().strip()

    print("FIRST PART", part_one(instructions))
    print("SECOND PART", part_two(instructions))
