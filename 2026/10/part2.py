from heapq import heappush, heappop

def get_neighbours(pose, region):
    x, y = pose
    neighbours = set()
    if region[y-1][x] != '#':
        neighbours.add((x, y-1))
    if region[y+1][x] != '#':
        neighbours.add((x, y+1))
    if region[y][x-1] != '#':
        neighbours.add((x-1, y))
    if region[y][x+1] != '#':
        neighbours.add((x+1, y))
    return neighbours

def is_shelter(pose, region):
    x, y = pose
    return region[y][x] == 'S'

def bfs(poses, steps, visited, region):
    next_poses = set()
    for pose in poses:
        if pose in visited:
            continue
        if is_shelter(pose, region):
            return steps, pose
        visited.add(pose)
        neighbours = get_neighbours(pose, region)
        next_poses.update(neighbours)
    return bfs(next_poses, steps+1, visited, region)

def find_robots(region):
    robots = []
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            if c == '@':
                robots.append((x, y))
    return tuple(robots)

def find_shelters(starts, region):
    shelters = []
    for start in starts:
        _, shelter = bfs([start], 0, set(), region)
        shelters.append(shelter)
    return tuple(shelters)

def move(pose, d, region):
    x, y = pose
    dx, dy = d
    nx, ny = x + dx, y + dy
    return pose if region[ny][nx] == '#' else (nx, ny)

def h_max_manhattan(poses, shelters):
    dists = []
    for (x, y), (sx, sy) in zip(poses, shelters):
        manhattan = abs(sx - x) + abs(sy - y)
        dists.append(manhattan)
    return max(dists)

def f_max_manhattan(steps, poses, shelters):
    return steps + h_max_manhattan(poses, shelters)

# def append_sorted(l, elem):
#     f_elem, _, _ = elem
#     for i, (f_l, _, _) in enumerate(l):
#         if f_l < f_elem:
#             l.insert(i, elem)
#             break
#     else:
#         l.append(elem)

dirs = [(0, -1), (0, 1), (-1, 0), (1, 0)]
def combined_neighbours(poses, region):
    neighbours = set()
    for d in dirs:
        moved_poses = []
        for pose in poses:
            moved_pose = move(pose, d, region)
            moved_poses.append(moved_pose)
        neighbours.add(tuple(moved_poses))
    return neighbours

def run_region(region):
    starts = find_robots(region)
    shelters = find_shelters(starts, region)
    queue = []
    visited = set()
    f = f_max_manhattan(0, starts, shelters)
    heappush(queue, (f, 0, starts))

    printed = set()

    while True:
        _, steps, poses = heappop(queue)
        if steps % 10 == 0 and not steps in printed:
            print(steps)
            printed.add(steps)
        if poses in visited:
            continue
        if poses == shelters:
            return steps
        visited.add(poses)
        neighbours = combined_neighbours(poses, region)
        for neighbour in neighbours:
            if neighbour in visited:
                continue
            f = f_max_manhattan(steps+1, neighbour, shelters)
            heappush(queue, (f, steps+1, neighbour))


def run(file):
    with open(file, "r") as inp:
        lines = [line.strip() for line in inp.readlines()]
    lines.append("")

    regions = []
    start = 0
    for i, line in enumerate(lines):
        if line == "":
            regions.append(lines[start:i])
            start = i+1

    total = 1
    for i, region in enumerate(regions):
        res_region = run_region(region)
        total *= res_region
        print("REGION", i, ":", res_region)

    return total



if __name__ == "__main__":
    print(run("input.txt"))
