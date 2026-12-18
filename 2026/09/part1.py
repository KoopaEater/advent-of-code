from enum import Enum, auto
import sys
sys.setrecursionlimit(200_000)

w = 0
h = 0

verts = []
horzs = []

queue = set()
traces = dict()

class E(Enum):
    Y = auto() # Yes
    N = auto() # No
    U = auto() # Unknown
    def __str__(self):
        return self.name
    def __repr__(self):
        return self.name


def init_lists():
    global verts, horzs

    verts = [[E.U] * (h+1) for _ in range(w)]
    horzs = [[E.U] * h for _ in range(w+1)]

    for x in range(w):
        verts[x][0] = E.N
        verts[x][h] = E.N

    for y in range(h):
        horzs[0][y] = E.N
        horzs[w][y] = E.N

def get_surrounding(x, y):
    u = verts[x][y]
    d = verts[x][y+1]
    l = horzs[x][y]
    r = horzs[x+1][y]
    return u, d, l, r

def update_edges(x, y, u, d, l, r):
    ub, db, lb, rb = get_surrounding(x, y)
    if u != ub:
        verts[x][y] = u
        queue.add((x, y-1))
    if d != db:
        verts[x][y+1] = d
        queue.add((x, y+1))
    if l != lb:
        horzs[x][y] = l
        queue.add((x-1, y))
    if r != rb:
        horzs[x+1][y] = r
        queue.add((x+1, y))

def update(x, y, c):
    traces[(x,y)] = c
    match c:
        case '|':
            update_edges(x, y, E.Y, E.Y, E.N, E.N)
        case '-':
            update_edges(x, y, E.N, E.N, E.Y, E.Y)
        case 'F':
            update_edges(x, y, E.N, E.Y, E.N, E.Y)
        case '7':
            update_edges(x, y, E.N, E.Y, E.Y, E.N)
        case 'L':
            update_edges(x, y, E.Y, E.N, E.N, E.Y)
        case 'J':
            update_edges(x, y, E.Y, E.N, E.Y, E.N)
        case '#':
            update_edges(x, y, E.N, E.N, E.N, E.N)

    while queue:
        x, y = queue.pop()
        check(x, y)

def check(x, y):
    u, d, l, r = get_surrounding(x, y)
    match (u, d, l, r):
        case (E.N, E.N, E.N, E.N):
            update(x, y, '#')
        case (E.N, E.N, _, _) | (_, _, E.Y, E.Y):
            update(x, y, '-')
        case (E.N, _, E.N, _) | (_, E.Y, _, E.Y):
            update(x, y, 'F')
        case (E.N, _, _, E.N) | (_, E.Y, E.Y, _):
            update(x, y, '7')
        case (_, E.N, E.N, _) | (E.Y, _, _, E.Y):
            update(x, y, 'L')
        case (_, E.N, _, E.N) | (E.Y, _, E.Y, _):
            update(x, y, 'J')
        case (_, _, E.N, E.N) | (E.Y, E.Y, _, _):
            update(x, y, '|')

def block(x, y):
    verts[x][y] = E.N
    verts[x][y+1] = E.N
    horzs[x][y] = E.N
    horzs[x+1][y] = E.N

def run_from_start_conf(lines):
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '#':
                block(x, y)

    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '.':
                continue
            update(x, y, c)

    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            check(x, y)

def count_microseconds():
    microseconds = 0
    for (x, y), c in traces.items():
        factor = 1 + (x*1000) + y
        match c:
            case '|':
                microseconds += 2 * factor
            case '-':
                microseconds += 3 * factor
            case 'F':
                microseconds += 5 * factor
            case '7':
                microseconds += 7 * factor
            case 'L':
                microseconds += 11 * factor
            case 'J':
                microseconds += 13 * factor
            case '#':
                pass
    return microseconds

def run():
    global w, h
    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]
    w = len(lines[0])
    h = len(lines)
    init_lists()
    run_from_start_conf(lines)

    return count_microseconds()




if __name__ == "__main__":
    print(run())