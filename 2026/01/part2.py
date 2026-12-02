import numpy as np


with open("input.txt", "r") as inp:
    ids = [int(line.strip()) for line in inp.readlines()]
    num_ids = np.zeros(max(ids)+1, dtype=int)
    for id in ids:
        num_ids[id] += 1

for id, count in enumerate(num_ids):
    if count == 0:
        num_ids[id] = 999

res1 = np.argmin(num_ids)
num_ids[res1] = 999
print(res1)
res2 = np.argmin(num_ids)
num_ids[res2] = 999
print(res2)
res3 = np.argmin(num_ids)
num_ids[res3] = 999
print(res3)

result = res1 * res2 * res3

print(result)
