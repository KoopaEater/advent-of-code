from part1 import make_edge_map, bfs, edges

x1 = 11
y1 = 20
x2 = 10
y2 = 22
x3 = 12
y3 = 20

xdiff12 = x2 - x1
xdiff13 = x3 - x1
ydiff12 = y2 - y1
ydiff13 = y3 - y1

def run():

    with open("input_example.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    make_edge_map(lines)
    corners = sorted(edges.keys(), key=lambda k: len(edges[k]))[:4]
    ages = bfs(corners, 0, dict())

    return ages[1], ages[2], ages[3]

if __name__ == "__main__":
    print(run())
    print(xdiff12, ydiff12, xdiff13, ydiff13)