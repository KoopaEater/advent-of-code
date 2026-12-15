import math

from part1 import make_edge_map, bfs, edges

# x1 = 11
# y1 = 20
# x2 = 10
# y2 = 22
# x3 = 12
# y3 = 20
# target = 7

x1 = 47
y1 = 30
x2 = 29
y2 = 59
x3 = 56
y3 = 35
target = 2026

xd12 = x2 - x1
xd13 = x3 - x1
yd12 = y2 - y1
yd13 = y3 - y1

cx, cy = None, None


def search_offset(k1, k2, k3):

    for xd1 in range(k1+1):
        yd1 = k1 - xd1
        for xd2 in range(k2+1):
            yd2 = k2 - xd2
            for xd3 in range(k3+1):
                yd3 = k3 - xd3

                if not xd2 - xd1 == xd12:
                    continue
                if not xd3 - xd1 == xd13:
                    continue
                if not yd2 - yd1 == yd12:
                    continue
                if not yd3 - yd1 == yd13:
                    continue

                xoff = x1 - xd1
                yoff = y1 - yd1
                return xoff, yoff


def search(k1, k2, k3):

    possibilities = []

    for xd1 in range(-k1, k1+1):
        for yd1 in range(-k1, k1+1):
            if not abs(xd1) + abs(yd1) == k1:
                continue

            for xd2 in range(-k2, k2+1):
                for yd2 in range(-k2, k2+1):
                    if not abs(xd2) + abs(yd2) == k2:
                        continue

                    for xd3 in range(-k3, k3+1):
                        for yd3 in range(-k3, k3+1):
                            if not abs(xd3) + abs(yd3) == k3:
                                continue

                            if not x1 + xd1 == x2 + xd2 == cx + xd3:
                                continue

                            if not y1 + yd1 == y2 + yd2 == cy + yd3:
                                continue

                            x = x1 + xd1
                            y = y1 + yd1
                            # print(xd1, xd2, xd3)
                            # print(yd1, yd2, yd3)

                            possibilities += [(x,y)]
    return possibilities

def run():
    global cx, cy

    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    make_edge_map(lines)
    corners = sorted(edges.keys(), key=lambda k : len(edges[k]))[:4]
    print(corners)

    for corner in corners:
        ages = bfs([corner], 0, dict())
        offset = search_offset(ages[1], ages[2], ages[3])
        if offset is not None:
            break

    cx, cy = offset

    ages = bfs([target], 0, dict())
    k1 = ages[1]
    k2 = ages[2]
    k3 = ages[corner]

    # print(k1, k2, k3)

    res = search(k1, k2, k3)

    return res

if __name__ == "__main__":
    print(run())