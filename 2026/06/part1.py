
edges = dict()

def append(key, value):
    if key in edges:
        edges[key].add(value)
    else:
        edges[key] = {value}

def bfs(poses, age, ages):
    if len(poses) == 0:
        return ages
    next_poses = set()
    for pose in poses:
        if pose in ages and ages[pose] <= age:
            continue
        ages[pose] = age
        next_poses |= edges[pose]
    return bfs(next_poses, age+1, ages)

def make_edge_map(lines):
    for line in lines:
        parts = line.split('-')
        left = int(parts[0])
        rights = [int(right) for right in parts[1].split(',')]
        for right in rights:
            append(left, right)
            append(right, left)

def run():

    with open("input.txt", "r") as inp:
        lines = [line.strip() for line in inp.readlines()]

    make_edge_map(lines)

    corners = sorted(edges.keys(), key=lambda k: len(edges[k]))[:4]
    ages = bfs(corners, 0, dict())
    middle = sorted(ages, key=lambda k: ages[k])[-1]
    return middle

if __name__ == "__main__":
    print(run())