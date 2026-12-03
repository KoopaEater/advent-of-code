
trees = []
squares = 0

with open("input.txt", "r") as inp:
    forest = [line.strip() for line in inp.readlines()]
    for y, line in enumerate(forest):
        for x, tile in enumerate(line):
            if tile == '#':
                trees += [(x, y)]

    for start, (x1, y1) in enumerate(trees):
        for x2, y2 in trees[start:]:
            if x1 == x2 or y1 == y2:
                continue
            if abs(x1-x2) != abs(y1-y2):
                continue # Only squares
            c12 = forest[y1][x2]
            c21 = forest[y2][x1]
            if c12 == '#' and c21 == '#':
                squares += 1
                # print((x1, y1), (x2, y2))

result = int(squares/2)
print(result)