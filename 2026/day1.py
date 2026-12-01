import sys
from collections import Counter
from pathlib import Path


def both_parts(ids: list[int]) -> tuple[int, int]:
    counted = Counter(ids)
    most_common = 1
    least_common = 1
    for i in range(3):
        most_common *= counted.most_common()[i][0]
        least_common *= counted.most_common()[-i - 1][0]
    return most_common, least_common


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"

    ids = [int(x) for x in input_path.read_text().splitlines()]

    first, second = both_parts(ids)
    print("FIRST PART", first)
    print("SECOND PART", second)
