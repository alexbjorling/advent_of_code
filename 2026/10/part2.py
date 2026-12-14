import time
from queue import PriorityQueue

import numpy as np

# define things
barrier = ord("#")
robot = ord("@")
shelter = ord("S")
path = ord(".")

# load
boards = []
with open("input.txt", "r") as fp:
    d = fp.read().strip()
for block in d.split("\n\n"):
    board = []
    for line in block.split("\n"):
        board.append([ord(c) for c in line.strip()])
    boards.append(np.array(board))

# astar helper. a node is now a multi-dimensional thing
# consisting of any number of (i, j) pairs.
def astar(start, target, field):
    target = tuple(target)
    start = tuple(start)
    def h(p1, p2):
        distances = []
        # Manhattan heuristic for the pair furthest from the target
        # (over-estimating is forbidden in A* but underestimating is
        # inefficient)
        for s, e in zip(p1, p2):
            distances.append(abs(e[1] - s[1]) + abs(e[0] - s[0]))
        return max(distances)

    q = PriorityQueue()
    q.put((0 + h(start, target), start))  # use (priority, pos) tuples

    visited = set()
    visited.add(start)
    while q.qsize():
        # pick a node to move forward!
        f, node = q.get()

        # see if we're finished
        if node == target:
            print(f"done, visited is length {len(visited)}")
            return f

        # we can send four possible commands. find the resulting
        # node values, and add to the queue if we haven't been
        # there before (an unchanged node will be in the visited
        # set already)
        g = f - h(node, target)  # path taken so far
        for signal in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = []
            # assemble the neighboring node with all its coordinates
            for r in node:
                # this robot either moved or stayed in place
                moved = (r[0] + signal[0], r[1] + signal[1])
                n.append(moved if field[moved] != barrier else r)
            n = tuple(n)
            if n not in visited:
                f = g + 1 + h(n, target)
                q.put((f, n))
                visited.add(n)

t0 = time.time()
tot = 1
# loop over the boards and multiply together the steps needed
for board in boards[-1:]:
    robots = [(int(i), int(j)) for i, j in zip(*np.where(board == robot))]
    shelters = [(int(i), int(j)) for i, j in zip(*np.where(board == shelter))]
    print(robots, "to", shelters)
    steps = astar(robots, shelters, board)
    print(steps)
    tot *= steps
print(f"time taken {time.time() - t0:.1f}")
print(tot)

# max() heuristic gives  30 25 35 78 480 = 982800000, too high
# using h=0 gives        30 -- 35 78 476, which is correct
# when using 25 for the second board (too slow with h=0).
# not sure why the heuristic breaks the last one...
