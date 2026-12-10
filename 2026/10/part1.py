import numpy as np
from queue import PriorityQueue
import itertools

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

# wrap astar in a helper to measure distances
# note! not keeping track of robot-robot collisions
def astar(start, target, field):
    def h(start, end):
        # Manhattan heuristic
        return abs(end[1] - start[1]) + abs(end[0] - start[0])

    def find_neighbors(pos):
        found = []
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ind = (pos[0] + d[0], pos[1] + d[1])
            if field[ind[0]][ind[1]] != barrier:
                found.append(ind)
        return found

    q = PriorityQueue()
    q.put((0 + h(start, target), start, []))  # use (priority, pos, history) tuples

    visited = set()
    while True:
        # pick a node to move forward!
        f, node, history = q.get(timeout=0)  # will fail if empty

        # see if we're finished
        if node == target:
            return f

        # find the neighbors and update their f values
        neighbors = find_neighbors(node)
        g = f - h(node, target)  # path taken so far
        for n_ in neighbors:
            if n_ in visited:
                continue

            f = g + 1 + h(n_, target)
            q.put((f, n_, history+[node,]))
            visited.add(n_)

tot = 1
# loop over the boards and multiply together the steps needed
for board in boards:
    # find the robots and shelters for this board
    robots = [(int(i), int(j)) for i, j in zip(*np.where(board == robot))]
    shelters = [(int(i), int(j)) for i, j in zip(*np.where(board == shelter))]
    step_list = []
    # now try all combinations of robots and shelters by varying
    # the order of the shelters. each robot lives in an isolated cell.
    for s_order in itertools.permutations(shelters):
        steps = 0
        ok = True
        for r, s in zip(robots, s_order):
            try:
                steps += astar(r, s, board)
            except:
                # this s_order doesn't work, so bail
                ok = False
                break
        if ok:
            step_list.append(steps)
            break
    tot *= min(step_list)

assert tot == 45048213504
