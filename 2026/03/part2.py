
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
            if x1 >= x2 or y1 > y2:
                continue
            xoff = x2 - x1
            yoff = y2 - y1

            x3 = x2 - yoff
            y3 = y2 + xoff
            x4 = x1 - yoff
            y4 = y1 + xoff

            if x3 < 0 or x4 < 0 or y3 < 0 or y4 < 0:
                continue

            try:
                c3 = forest[y3][x3]
                c4 = forest[y4][x4]
            except IndexError:
                continue

            if c3 == '#' and c4 == '#':
                squares += 1
                # print((x1, y1), (x2, y2), (x3, y3), (x4, y4))

print(squares)