import math
from abc import ABC, abstractmethod
from dataclasses import dataclass


# commands = 0

# with open("input_example.txt", "r") as inp:
#     lines = [line.strip() for line in inp.readlines()]
#     while len(lines) > 0:
#         pass

@dataclass(frozen=True)
class Command(ABC):
    @abstractmethod
    def eval(self, num) -> int: ...

@dataclass(frozen=True)
class Push(Command):
    n: int
    def eval(self, num) -> int:
        if num == 0:
            return self.n
        return int(str(num) + str(self.n))

@dataclass(frozen=True)
class Mul(Command):
    n: int
    def eval(self, num) -> int:
        return num * self.n

@dataclass(frozen=True)
class Div(Command):
    n: int
    def eval(self, num) -> int:
        return math.floor(num / self.n)

@dataclass(frozen=True)
class Change(Command):
    d_from: int
    d_to: int
    def eval(self, num) -> int:
        return int(str(num).replace(str(self.d_from), str(self.d_to)))

@dataclass(frozen=True)
class Oct(Command):
    def eval(self, num) -> int:
        return int(oct(num)[2:])

@dataclass(frozen=True)
class Bcks(Command):
    def eval(self, num) -> int:
        print(num)
        res = str(num)[:-1]
        if res == '':
            return 0
        else:
            return int(res)

buttons = [Mul(5), Mul(6), Push(1), Oct(), Change(0, 8), Bcks(), Push(7), Div(3), Change(1, 9)]
buttons_example = [Push(9), Mul(9), Div(2), Change(1, 9), Oct(), Bcks()]

def combinations(choices, n):
    all = []
    if n <= 0:
        return []
    if n == 1:
        return [[choice] for choice in choices]
    for choice in choices:
        all += [[choice] + res for res in combinations(choices, n-1)]
    return all


def run():
    samples = combinations(buttons, 3)
    results = set()
    for sample in samples:
        res = 0
        for button in sample:
            res = button.eval(res)
        results.add(res)
    return sum(results)


if __name__ == "__main__":
    print(run())