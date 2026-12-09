import sys
from math import isqrt
from pathlib import Path


def part_one(seed: str, start: int, length: int) -> str:
    pw = seed
    i = 0
    while len(pw) <= start + length:
        add_s = pw[i : 2 * i + 1]
        pw += add_s[::-1]
        i += 1
        # print(f"step {i}: append", add_s[::-1])
        # print(f'full "seed" becomes', pw)
    return pw[start - 1 : start + length - 1]


def letter(seed: str, pos: int) -> str:
    while pos >= len(seed):
        s = pos - len(seed)
        segment = (isqrt(1 + 8 * s) - 1) // 2 + 1
        pw_len = segment * (segment + 1) // 2 + len(seed)
        segment_index = pw_len - pos
        pos = segment + segment_index - 2
    return seed[pos]


def part_two(seed: str, start: int, length: int) -> str:
    return "".join(letter(seed, i) for i in range(start - 1, start + length - 1))


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"
    input_data = input_path.read_text().strip().splitlines()
    seed = input_data[0].split()[-1]
    start = int(input_data[1].split()[-1])
    length = int(input_data[2].split()[-1])

    print("FIRST PART", part_one(seed, start, length))
    print("SECOND PART", part_two(seed, start + 100000000000000, length))
