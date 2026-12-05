import operator
import sys
from collections import deque
from copy import deepcopy
from itertools import product
from pathlib import Path


def _replace(input_v: int, x: str, y: str) -> int:
    return int(str(input_v).replace(x, y))


def _append(input_v: int, x: int) -> int:
    return input_v * 10 + x


def _oct(input_v: int) -> int:
    return int(oct(input_v)[2:])


def _bksp(input_v: int) -> int:
    return input_v // 10


class Button:

    def __init__(self, b_str: str) -> None:
        self.args = []
        if b_str == None:
            self._str = ""
            self.op = lambda x: x
            return

        self._str = b_str
        if "*" in b_str:
            self.op = operator.mul
            self.args = [int(b_str[2])]
        elif "/" in b_str:
            self.op = operator.floordiv
            self.args = [int(b_str[2])]
        elif "->" in b_str:
            self.op = _replace
            self.args = [b_str[1], b_str[4]]
        elif "oct" in b_str:
            self.op = _oct
            self.args = []
        elif "bksp" in b_str:
            self.op = _bksp
            self.args = []
        else:
            self.op = _append
            self.args = [int(b_str[1])]

    def __str__(self):
        return self._str

    def __eq__(self, other):
        return self.op == other.op and self.args == other.args

    def __hash__(self):
        return hash(self._str)

    def press(self, input_v: int) -> int:
        return self.op(input_v, *self.args)


def part_one(buttons: list[Button]) -> int:
    total = 0
    visited = set()
    buttons.append(Button(None))
    for b1, b2, b3 in product(buttons, repeat=3):
        res = b3.press(b2.press(b1.press(0)))
        if res not in visited:
            visited.add(res)
            total += res

    return total


def part_two(buttons: list[Button]) -> int:
    visited = set()
    numbers = set()

    q = deque([(0, btn) for btn in buttons])

    while q:
        value_btn = q.popleft()

        if value_btn in visited:
            continue
        visited.add(value_btn)

        value, btn = value_btn
        new_value = btn.press(value)

        if new_value > 9999:
            continue

        numbers.add(new_value)
        for b in buttons:
            if (new_value, b) not in visited:
                q.append((new_value, b))

    return sum(numbers)


if __name__ == "__main__":
    assert len(sys.argv) > 1, "No input path"
    input_path = Path(sys.argv[1])

    assert input_path.is_file(), "Not file"

    buttons = [Button(x.strip()) for x in input_path.read_text().split(" ")]

    print("FIRST PART", part_one(deepcopy(buttons)))
    print("SECOND PART", part_two(buttons))
