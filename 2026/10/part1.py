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
def astar(start, target, field):
    def h(start_, end_):
        # Manhattan heuristic
        return abs(end_[1] - start_[1]) + abs(end_[0] - start_[0])

    q = PriorityQueue()
    q.put((0 + h(start, target), start))  # use (priority, pos) tuples
    visited = set()
    while q.qsize():
        # pick a node to move forward!
        f, node = q.get()

        # see if we're finished
        if node == target:
            return f

        # find the neighbors and update their f values
        g = f - h(node, target)  # path taken so far
        for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n_ = (node[0] + d[0], node[1] + d[1])
            if field[n_] != barrier and n_ not in visited:
                f = g + 1 + h(n_, target)
                q.put((f, n_))
                visited.add(n_)
    assert RuntimeError("no solution found!")


# loop over the boards and multiply together the steps needed
tot = 1
for board in boards:
    # find the robots and shelters for this board
    robots = [(int(i), int(j)) for i, j in zip(*np.where(board == robot))]
    shelters = [(int(i), int(j)) for i, j in zip(*np.where(board == shelter))]
    # the robots are conveniently laid out, so we don't have to search
    # over all combinations of robots and shelters.
    steps = 0
    for r, s in zip(robots, shelters):
        steps += astar(r, s, board)
    tot *= steps

assert tot == 45048213504
