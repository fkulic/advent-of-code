import sys
from itertools import product
from math import ceil
from pathlib import Path

COLORS = "roygbv"


def shortest_instruction(barcode: str) -> str:
    l = len(barcode)
    for i in range(1, l):
        subs = barcode[:i]
        new_barcode = subs * ceil(l / i)
        if barcode in new_barcode:
            return i
    return l


def unique_colors(barcode: str) -> str:
    uc = set(barcode)
    uc.discard("?")
    return uc


def part_one(barcodes: list[str]) -> int:
    total = 0
    for barcode in barcodes:
        if "?" in barcode:
            uc = unique_colors(barcode)
            if not uc:
                total += 1
                continue
            n_q = barcode.count("?")
            m = len(barcode)
            for comb in product(uc, repeat=n_q):
                new_b = barcode
                for c in comb:
                    new_b = new_b.replace("?", c, 1)
                m = min(m, shortest_instruction(new_b))
                if m == len(uc):
                    break
            total += m
        else:
            total += shortest_instruction(barcode)
    return total


def check_spots(barcode, n):
    spots = ["?" for _ in range(n)]
    for i in range(len(barcode)):
        if barcode[i] == "?":
            continue
        i_s = i % n
        if spots[i_s] != "?" and spots[i_s] != barcode[i]:
            return False
        spots[i_s] = barcode[i]
    return True


def part_two(barcodes: list[str]) -> int:
    barcode = "".join(barcodes)
    for n in range(5, len(barcode)):
        if check_spots(barcode, n):
            return n


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"

    barcodes = input_path.read_text().strip().splitlines()

    print("FIRST PART", part_one(barcodes))
    print("SECOND PART", part_two(barcodes))
