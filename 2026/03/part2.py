trees = set()
i = 0
with open("input.txt", "r") as fp:
    for line in fp:
        for j, char in enumerate(line):
            if char == "#":
                trees.add((i, j))
        i += 1

tot = 0
for t1 in trees:
    for t2 in trees:
        if t2[0] < t1[0] or t2[1] < t1[1] or t1 == t2:
            continue
        if t1[0] == t2[0]:
            continue
        # find the center
        center = ((t1[0] + t2[0]) / 2, (t1[1] + t2[1]) / 2)  # float
        # relative offsets from center to t2
        di, dj = (t2[0] - center[0], t2[1] - center[1])
        # the two rotations
        corner1 = (center[0]-dj, center[1]+di)
        corner2 = (center[0]+dj, center[1]-di)
        # ugly: (1.0, 1.0) in set(((1, 1),)) works...
        if corner1 in trees and corner2 in trees:
            tot += 1

assert(tot == 2408)
