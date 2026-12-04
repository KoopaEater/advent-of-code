
colors = "roygbv"

def check(ins, barcode):
    if ins == "":
        return False
    for i, bc in enumerate(barcode):
        if bc == '?':
            continue
        ic = ins[i % len(ins)]
        if ic != bc:
            return False
    return True

def gen_ins(choices, length):
    if length <= 0:
        return []
    if length == 1:
        return choices
    instructions = []
    sub = gen_ins(choices, length-1)
    for c in choices:
        instructions += [c + inss for inss in sub]
    return instructions

def find_shortest(barcode):
    for length in range(1, len(barcode)):
        candidates = gen_ins(colors, length)
        for candidate in candidates:
            if check(candidate, barcode):
                # print(candidate, barcode)
                return length
    return len(barcode)

def run():
    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]
        result = 0
        for line in lines:
            result += find_shortest(line)
        return result

# print(run())