import numpy as np

num_ids = np.zeros(1000, dtype=int)

with open("input.txt", "r") as inp:
    for line in inp:
        id = int(line.strip())
        num_ids[id] += 1

for id, count in enumerate(num_ids):
    print(id, count)

res1 = np.argmax(num_ids)
num_ids[res1] = 0
print(res1)
res2 = np.argmax(num_ids)
num_ids[res2] = 0
print(res2)
res3 = np.argmax(num_ids)
num_ids[res3] = 0
print(res3)

result = res1 * res2 * res3

print(result)
