
from part1 import buttons, buttons_example
import sys
sys.setrecursionlimit(200_000)

numbers = set()

def search(number, choices):
    if number in numbers:
        return
    numbers.add(number)
    for choice in choices:
        new_number = choice.eval(number)
        if len(str(new_number)) > 4:
            continue
        search(new_number, choices)



def run():
    search(0, buttons)
    return sum(numbers)

if __name__ == "__main__":
    print(run())