def count(now, nxt):
    # Measure the distance from one colour to the next
    pattern = "roygbv" * 2
    start = pattern.index(now)
    return pattern[start+1:].index(nxt) + 1

with open("input.txt", "r") as fp:
    program = "r" + fp.readline().strip()

dist = 0
for i in range(1, len(program)):
    dist += count(program[i-1], program[i])

assert dist == 3397
