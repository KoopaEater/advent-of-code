import numpy as np
from part1 import travel

waypoints_rank = np.array(['r','v','b','g','y','o'])

def convert_rank(c):
    return np.argwhere(waypoints_rank==c)[0][0]

with open("input.txt", "r") as inp:
    line = [line.strip() for line in inp.readlines()][0]
    line = sorted(line, key=convert_rank)
    result = travel(line)

print(result)
