


def parse_details(lines):
    seed = lines[0].split(": ")[1]
    start = int(lines[1].split(": ")[1])
    length = int(lines[2].split(": ")[1])
    return seed, start, length

def generate_long_seed(seed, start, length):
    N = 1
    while len(seed) < start + length:
        n = N-1
        cut = seed[n:n+N]
        seed += cut[::-1]
        N += 1
    return seed

def run():
    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    seed, start, length = parse_details(lines)
    long_seed = generate_long_seed(seed, start, length)
    res = long_seed[start-1:start-1+length]

    return res



if __name__ == "__main__":
    print(run())