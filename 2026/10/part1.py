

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
            return steps
        visited.add(pose)
        neighbours = get_neighbours(pose, region)
        next_poses.update(neighbours)
    return bfs(next_poses, steps+1, visited, region)

def find_robots(region):
    robots = set()
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            if c == '@':
                robots.add((x, y))
    return robots

def run_region(region):
    starts = find_robots(region)
    total = 0
    for start in starts:
        total += bfs([start], 0, set(), region)
    return total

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
    for region in regions:
        total *= run_region(region)

    return total



if __name__ == "__main__":
    print(run("input.txt"))
