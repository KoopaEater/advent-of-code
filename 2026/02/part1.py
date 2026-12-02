import numpy as np

waypoints = np.array(['r','o','y','g','b','v'])

def convert(c):
    return np.argwhere(waypoints==c)[0][0]

def travel(line):
    current = 0
    total_dist = 0
    for c in line:
        goto = convert(c)
        dist = (goto - current) % len(waypoints)
        dist = 6 if dist == 0 else dist
        total_dist += dist
        current = goto
    return total_dist

with open("input.txt", "r") as inp:
    line = [line.strip() for line in inp.readlines()][0]
    result = travel(line)

print(result)
