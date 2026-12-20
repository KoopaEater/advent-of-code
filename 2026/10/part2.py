

def is_shelter(pose, region):
    x, y = pose
    return region[y][x] == 'S'

def find_robots(region):
    robots = set()
    for y, row in enumerate(region):
        for x, c in enumerate(row):
            if c == '@':
                robots.add((x, y))
    return robots

def check_all_shelters(poses, region):
    for i in range(len(poses[0])):
        all_at_shelters = False
        for robot in range(len(poses)):
            if not is_shelter(poses[robot][i][1], region):
                break
        else:
            all_at_shelters = True
        if all_at_shelters:
            return True
    return False

def move(pose, dir, region):
    x, y = pose
    dx, dy = dir
    nx, ny = x + dx, y + dy
    return pose if region[ny][nx] == '#' else (nx, ny)

def move_all_directions(pose, region):
    u_pose = move(pose, (0, -1), region)
    d_pose = move(pose, (0, 1), region)
    l_pose = move(pose, (-1, 0), region)
    r_pose = move(pose, (1, 0), region)
    return [(pose, u_pose), (pose, d_pose), (pose, l_pose), (pose, r_pose)]

def get_path_poses(poses, i):
    return [robot_poses[i] for robot_poses in poses]

def prune_no_moves(poses):
    for i in reversed(range(len(poses[0]))):
        all_prev = True
        for robot in range(len(poses)):
            prev, now = poses[robot][i]
            if prev != now:
                all_prev = False
        if all_prev:
            for robot in range(len(poses)):
                del poses[robot][i]


def run_region(region):
    starts = find_robots(region)
    steps = 0
    poses = [[(None, pose)] for pose in starts]
    while not check_all_shelters(poses, region):
        print(steps)
        new_poses = []
        for robot_poses in poses:
            new_robot_poses = []
            for _, pose in robot_poses:
                new_robot_poses += move_all_directions(pose, region)
            new_poses.append(new_robot_poses)
        prune_no_moves(new_poses)
        poses = new_poses
        steps += 1
    return steps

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
        res_region = run_region(region)
        total *= res_region
        print(res_region)

    return total



if __name__ == "__main__":
    print(run("input_example.txt"))
