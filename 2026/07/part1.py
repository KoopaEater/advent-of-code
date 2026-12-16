from abc import ABC, abstractmethod
from dataclasses import dataclass

poses = {}
instructions = {}

class Instruction(ABC):
    @abstractmethod
    def run(self) -> (int, int): ...

@dataclass(frozen=True)
class At(Instruction):
    x: int
    y: int
    def run(self):
        return self.x, self.y

@dataclass(frozen=True)
class From(Instruction):
    xoff: int
    yoff: int
    relative_to: str
    def run(self):
        if not self.relative_to in poses:
            poses[self.relative_to] = instructions[self.relative_to].run()
        rx, ry = poses[self.relative_to]
        return rx + self.xoff, ry + self.yoff

@dataclass(frozen=True)
class Between(Instruction):
    a: str
    b: str
    def run(self):
        if not self.a in poses:
            poses[self.a] = instructions[self.a].run()
        if not self.b in poses:
            poses[self.b] = instructions[self.b].run()
        xa, ya = poses[self.a]
        xb, yb = poses[self.b]
        x = (xa + xb) // 2
        y = (ya + yb) // 2
        return x, y

def parse_instructions(lines):
    for line in lines:
        parts = line.split(" is ")
        place = parts[0]
        ins_parts = parts[1].split(" ")
        if "at" in ins_parts:
            xy = ins_parts[1].split(",")
            x = int(xy[0])
            y = int(xy[1])
            instructions[place] = At(x, y)
        elif "from" in ins_parts:
            relative_to = ins_parts[2]
            xy = ins_parts[0].split(",")
            xoff = int(xy[0])
            yoff = int(xy[1])
            instructions[place] = From(xoff, yoff, relative_to)
        elif "between" in ins_parts:
            a = ins_parts[1]
            b = ins_parts[3]
            instructions[place] = Between(a, b)

def run():

    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    parse_instructions(lines)
    return instructions["SHOVEL"].run()


if __name__ == "__main__":
    print(run())