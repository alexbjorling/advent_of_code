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
        # have two corners, find the other two
        diag1 = (t1[0], t2[1])
        diag2 = (t2[0], t1[1])
        # avoid double counting and squares with collapsed corners
        if t1[0] <= t2[0] or t1[1] <= t2[1]:
            continue
        # do the other corners exist?
        have_corners = diag1 in trees and diag2 in trees
        # is it even a square?
        is_square = (t1[0] - t2[0] == t1[1] - t2[1])
        if have_corners and is_square:
            tot += 1

assert tot == 390
