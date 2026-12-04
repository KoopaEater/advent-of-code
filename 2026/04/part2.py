from part1 import colors
import sys
sys.setrecursionlimit(200_000)

def check(ins, barcode):
    # print(ins, barcode)
    if not ins:
        return False
    for i, bc in enumerate(barcode):
        if bc == '?':
            continue
        ins_idx = i % len(ins)
        if ins[ins_idx] == '?':
            ins[ins_idx] = barcode[i]
            # print(ins, "CHANGE!")
        if ins[ins_idx] != bc:
            # print("No good at", i)
            return False
    return True

def gen_ins(choices, length, barcode):
    if length <= 0:
        return []
    c = barcode[0]
    if length == 1:
        if c == '?':
            return [[choice] for choice in choices]
        else:
            return [[c]]
    instructions = []
    sub = gen_ins(choices, length-1, barcode[1:])
    instructions += [[c] + inss for inss in sub]
    return instructions

def find_shortest(barcode):
    for length in range(1, len(barcode)):
        candidates = gen_ins(list(colors), length, barcode)
        for candidate in candidates:
            # print(length, candidate)
            if check(candidate, barcode):
                # print(candidate, barcode)
                return length
    return len(barcode)

def run():
    with open("input.txt", "r") as inp:
        barcode = inp.read().replace('\n', '')
        return find_shortest(barcode)

print(run())