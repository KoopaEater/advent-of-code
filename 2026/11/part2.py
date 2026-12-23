from abc import ABC, abstractmethod
from dataclasses import dataclass

@dataclass(frozen=True)
class Condition(ABC):
    @abstractmethod
    def test(self, acc) -> bool: ...

@dataclass(frozen=True)
class Lt(Condition):
    val: int
    def test(self, acc) -> bool:
        return acc < self.val

@dataclass(frozen=True)
class Gt(Condition):
    val: int
    def test(self, acc) -> bool:
        return acc > self.val

@dataclass(frozen=True)
class Always(Condition):
    def test(self, acc) -> bool:
        return True

@dataclass(frozen=True)
class Instruction(ABC):
    condition: Condition
    @abstractmethod
    def exec_aux(self, x) -> int: ...
    def exec(self, x) -> list[int]:
        accs = []
        new = self.exec_aux(x)
        if not self.condition.test(x):
            accs.append(x)
        if self.condition.test(new):
            accs.append(new)
        return accs

@dataclass(frozen=True)
class Add(Instruction):
    val: int
    def exec_aux(self, x) -> int:
        return x - self.val

@dataclass(frozen=True)
class Sub(Instruction):
    val: int
    def exec_aux(self, x) -> int:
        return self.val - x

def parse_lines(lines) -> list[Instruction]:
    lines = [line.split(" = ")[1] for line in lines]
    instructions = []
    for line in lines:
        act_cond_parts = line.split(" if ")
        action_part = act_cond_parts[0]
        if not "if" in line:
            cond = Always()
        else:
            cond_part = act_cond_parts[1]
            if ">" in cond_part:
                _, val = cond_part.split(" > ")
                cond = Gt(int(val))
            elif "<" in cond_part:
                _, val = cond_part.split(" < ")
                cond = Lt(int(val))
            else:
                print("SOMETHING IS WRONG")
                exit()
        if "+" in action_part:
            val = action_part[6:]
            ins = Add(cond, int(val))
        elif "-" in action_part:
            val = action_part[:-6]
            ins = Sub(cond, int(val))
        instructions.append(ins)
    return instructions

def run(file):
    with open(file, "r") as inp:
        lines = [line.strip() for line in inp.readlines()]
    instructions = list(reversed(parse_lines(lines)))
    accs = {2026}
    for i, ins in enumerate(instructions):
        print("INSTRUCTION", i, " : ", ins)
        new_accs = set()
        for acc in accs:
            new_accs.update(ins.exec(acc))
        accs = new_accs
    return len(accs)

if __name__ == "__main__":
    print(run("input.txt"))