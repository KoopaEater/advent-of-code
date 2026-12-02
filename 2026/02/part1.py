import numpy as np

waypoints = np.array(['r','o','y','g','b','v'])

def convert(c):
    return np.argwhere(waypoints==c)[0][0]


with open("input.txt", "r") as inp:
    lines = [line.strip() for line in inp.readlines()]
    for line in lines:
        current = 0
        total_dist = 0
        for c in line:
            goto = convert(c)
            dist = (goto - current) % len(waypoints)
            dist = 6 if dist == 0 else dist
            total_dist += dist
            current = goto

print(total_dist)