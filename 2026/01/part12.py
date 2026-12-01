# read
lines = []
with open("input.txt", "r") as fp:
    for line in fp:
        lines.append(int(line.strip()))

# count
counts = {}
for num in lines:
    counts[num] = counts.get(num, 0) + 1

# sort
counts = sorted(counts.items(), key=lambda item: item[1])

# multiply
import numpy as np
counts = np.array(counts)
assert np.prod(counts[-3:, 0]) == 122120325
assert np.prod(counts[:3, 0]) == 134809948
