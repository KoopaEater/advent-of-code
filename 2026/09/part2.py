from enum import Enum, auto
from copy import deepcopy
import sys
sys.setrecursionlimit(200_000)

queue = set()

class E(Enum):
    Y = auto() # Yes
    N = auto() # No
    U = auto() # Unknown
    def __str__(self):
        return self.name
    def __repr__(self):
        return self.name


def init_lists(w, h):

    verts = [[E.U] * (h+1) for _ in range(w)]
    horzs = [[E.U] * h for _ in range(w+1)]

    for x in range(w):
        verts[x][0] = E.N
        verts[x][h] = E.N

    for y in range(h):
        horzs[0][y] = E.N
        horzs[w][y] = E.N

    return verts, horzs

def get_surrounding(x, y, verts, horzs):
    u = verts[x][y]
    d = verts[x][y+1]
    l = horzs[x][y]
    r = horzs[x+1][y]
    return u, d, l, r

def update_edges(x, y, u, d, l, r, verts, horzs):
    ub, db, lb, rb = get_surrounding(x, y, verts, horzs)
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

def update(x, y, c, verts, horzs, traces):
    global queue
    traces[(x,y)] = c
    match c:
        case '|':
            update_edges(x, y, E.Y, E.Y, E.N, E.N, verts, horzs)
        case '-':
            update_edges(x, y, E.N, E.N, E.Y, E.Y, verts, horzs)
        case 'F':
            update_edges(x, y, E.N, E.Y, E.N, E.Y, verts, horzs)
        case '7':
            update_edges(x, y, E.N, E.Y, E.Y, E.N, verts, horzs)
        case 'L':
            update_edges(x, y, E.Y, E.N, E.N, E.Y, verts, horzs)
        case 'J':
            update_edges(x, y, E.Y, E.N, E.Y, E.N, verts, horzs)
        case '#':
            update_edges(x, y, E.N, E.N, E.N, E.N, verts, horzs)

    while queue:
        x, y = queue.pop()
        if check(x, y, verts, horzs, traces) == "IMPOSSIBLE":
            queue = set()
            return "IMPOSSIBLE"

def check(x, y, verts, horzs, traces):
    u, d, l, r = get_surrounding(x, y, verts, horzs)
    match (u, d, l, r):
        case (E.N, E.N, E.N, _) | (E.N, E.N, _, E.N) | (E.N, _, E.N, E.N) | (_, E.N, E.N, E.N):
            return "IMPOSSIBLE"
        case (E.Y, E.Y, E.Y, _) | (E.Y, E.Y, _, E.Y) | (E.Y, _, E.Y, E.Y) | (_, E.Y, E.Y, E.Y):
            return "IMPOSSIBLE"
        case (E.N, E.N, _, _) | (_, _, E.Y, E.Y):
            return update(x, y, '-', verts, horzs, traces)
        case (E.N, _, E.N, _) | (_, E.Y, _, E.Y):
            return update(x, y, 'F', verts, horzs, traces)
        case (E.N, _, _, E.N) | (_, E.Y, E.Y, _):
            return update(x, y, '7', verts, horzs, traces)
        case (_, E.N, E.N, _) | (E.Y, _, _, E.Y):
            return update(x, y, 'L', verts, horzs, traces)
        case (_, E.N, _, E.N) | (E.Y, _, E.Y, _):
            return update(x, y, 'J', verts, horzs, traces)
        case (_, _, E.N, E.N) | (E.Y, E.Y, _, _):
            return update(x, y, '|', verts, horzs, traces)

def block(x, y, verts, horzs):
    verts[x][y] = E.N
    verts[x][y+1] = E.N
    horzs[x][y] = E.N
    horzs[x+1][y] = E.N

def run_from_start_conf(lines, verts, horzs, traces):
    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '#':
                block(x, y, verts, horzs)

    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            if c == '.':
                continue
            update(x, y, c, verts, horzs, traces)

    for y, line in enumerate(lines):
        for x, c in enumerate(line):
            check(x, y, verts, horzs, traces)

def count_microseconds(traces):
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

def get_neighbours(coord, verts, horzs):
    x, y = coord
    neighbours = list()
    u, d, l, r = get_surrounding(x, y, verts, horzs)
    if u != E.N:
        neighbours.append((x, y-1))
    if d != E.N:
        neighbours.append((x, y+1))
    if l != E.N:
        neighbours.append((x-1, y))
    if r != E.N:
        neighbours.append((x+1, y))
    return neighbours

def get_type(prev_x, prev_y, x, y, next_x, next_y):
    prev_xd = x - prev_x
    prev_yd = y - prev_y
    next_xd = next_x - x
    next_yd = next_y - y
    match (prev_xd, prev_yd, next_xd, next_yd):
        case (0, 1, 0, 1) | (0, -1, 0, -1):
            return '|'
        case (1, 0, 1, 0) | (-1, 0, -1, 0):
            return '-'
        case (0, -1, 1, 0) | (-1, 0, 0, 1):
            return 'F'
        case (1, 0, 0, 1) | (0, -1, -1, 0):
            return '7'
        case (0, 1, 1, 0) | (-1, 0, 0, -1):
            return 'L'
        case (1, 0, 0, -1) | (0, 1, -1, 0):
            return 'J'
    raise RuntimeError("CHAOS")

def can_reach_all(cells, total, cells_to_reach, verts, horzs):
    if len(cells) == 0:
        return len(total) == cells_to_reach
    next_cells = set()
    for cell in cells:
        if cell in total:
            continue
        total.add(cell)
        next_cells |= set(get_neighbours(cell, verts, horzs))
    return can_reach_all(next_cells, total, cells_to_reach, verts, horzs)

def block_return(coord, prev_coord, verts, horzs):
    x, y = coord
    px, py = prev_coord
    dx, dy = x - px, y - py
    if dx == 1:
        blocked_horzs = deepcopy(horzs)
        blocked_horzs[x][y] = E.N
        return verts, blocked_horzs
    if dx == -1:
        blocked_horzs = deepcopy(horzs)
        blocked_horzs[x+1][y] = E.N
        return verts, blocked_horzs
    if dy == 1:
        blocked_verts = deepcopy(verts)
        blocked_verts[x][y] = E.N
        return blocked_verts, horzs
    if dy == -1:
        blocked_verts = deepcopy(verts)
        blocked_verts[x][y+1] = E.N
        return blocked_verts, horzs

def traverse(coord, prev_coord, start_coord, goal, initial_goal, verts, horzs, traces):
    if goal % 100 == 0:
        print(goal)
    if coord == start_coord:
        return None
    if goal == 2:
        return verts, horzs, traces
    neighbours = get_neighbours(coord, verts, horzs)
    for next_coord in neighbours:
        if next_coord == prev_coord:
            continue
        next_verts = deepcopy(verts)
        next_horzs = deepcopy(horzs)
        next_traces = deepcopy(traces)
        c = get_type(*prev_coord, *coord, *next_coord)
        if coord == (1, 3) and c == 'F':
            pass
        if update(*coord, c, next_verts, next_horzs, next_traces) == "IMPOSSIBLE":
            continue
        blocked_verts, blocked_horzs = block_return(coord, prev_coord, next_verts, next_horzs)
        if not can_reach_all({coord}, set(), initial_goal, blocked_verts, blocked_horzs):
            continue
        res = traverse(next_coord, coord, start_coord, goal-1, initial_goal, next_verts, next_horzs, next_traces)
        if res is not None:
            return res
    return None


def run(file):
    with open(file, "r") as inp:
        lines = [line.strip() for line in inp.readlines()]
    w = len(lines[0])
    h = len(lines)
    verts, horzs = init_lists(w, h)
    traces = dict()
    run_from_start_conf(lines, verts, horzs, traces)

    blocks = len(list(filter(lambda c: c == '#', traces.values())))
    goal = (w * h) - blocks

    _, _, traces = traverse((w-1, h-2), (w-1, h-1), (w-1, h-1), goal, goal, verts, horzs, traces)

    return count_microseconds(traces)


if __name__ == "__main__":
    print(run("input.txt"))