

from abc import ABC, abstractmethod

class Instruction(ABC):
    @abstractmethod
    def run(self) -> (int, int): ...

class At(Instruction):
    x: int
    y: int
    def run(self):
        return self.x, self.y



def run():

    with open("input_example.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]


if __name__ == "__main__":
    print(run())