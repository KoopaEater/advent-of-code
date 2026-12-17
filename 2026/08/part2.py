import math

from part1 import parse_details


def get_group(i, l):
    g = math.ceil((-3 + (math.sqrt(1 + (8 * (i - l))))) / 2)
    max_elem = l + (((g + 1) * (g + 2)) // 2)
    return g, max_elem

def get_jump(g, l, offset):
    return l + ((g * (g+1)) // 2) - (2 * offset)

def run():
    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    seed, start, length = parse_details(lines)
    start += 100000000000000
    l = len(seed)
    password = ""
    for i in range(start, start+length):
        while i > l:
            g, max_elem = get_group(i, l)
            offset = max_elem - i
            jump = get_jump(g, l, offset)
            i -= jump
        letter = seed[i-1]
        password += letter
    return password


if __name__ == "__main__":
    print(run())