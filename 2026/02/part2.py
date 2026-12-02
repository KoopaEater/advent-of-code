import numpy as np

waypoints = np.array(['r','o','y','g','b','v'])
waypoints_rank = np.array(['r','v','b','g','y','o'])

def convert(c):
    return np.argwhere(waypoints==c)[0][0]

def convert_rank(c):
    return np.argwhere(waypoints_rank==c)[0][0]

with open("input.txt", "r") as inp:
    line = [line.strip() for line in inp.readlines()][0]
    line = sorted(line, key=convert_rank)
    current = 0
    total_dist = 0
    for c in line:
        goto = convert(c)
        dist = (goto - current) % len(waypoints)
        dist = 6 if dist == 0 else dist
        total_dist += dist
        current = goto

print(total_dist)
