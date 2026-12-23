from part1 import padded_board, fill, print_time, dump
from part1 import necessary_connections, possible_connections, two_connections_map
import numpy as np

import sys
sys.setrecursionlimit(100000)

padded_board = padded_board.copy()
print(f"Initially {np.sum(padded_board==ord("."))} unknowns")

# Fill in the padded board as far as trivially possible
while fill(padded_board):
    pass

# Now we have to search....
print(f"Before search {np.sum(padded_board==ord("."))} unknowns")

# If a square has one known connection out of (l, r, u, d), which circuits can it be?
one_connection_map = {
    (1, 0, 0, 0): [ord(c) for c in "-J7"],
    (0, 1, 0, 0): [ord(c) for c in "-LF"],
    (0, 0, 1, 0): [ord(c) for c in "|LJ"],
    (0, 0, 0, 1): [ord(c) for c in "|7F"],
}

# Depth first!
def search(board, traj, open_end):
    # Take a padded board and a trajectory, which shows what has been
    # done so far. Let open_end indicate which unknown position is to
    # be determined next. The board is passed as a reference and is
    # not changed.

    # Local working copy, fill in what has been done so far. If the
    # trajectory tries to change known things on the board then we're
    # on an invalid branch. Doing it this way saves manually working
    # out how to follow existing circuits.
    b = board.copy()
    for i, j, character in traj:
        if (b[i, j] != ord(".")) and (b[i, j] != character):
            return
        b[i, j] = character
    surr = b[open_end[0]-1:open_end[0]+2, open_end[1]-1:open_end[1]+2]

    # We shouldn't be on a block, that's a dead end
    if b[open_end] == ord("#"):
        return

    # We must have two possible connections, otherwise we're at a dead end
    l, r, u, d = possible_connections(surr)
    if l + r + u + d < 2:
        return

    #print(len(traj))
    #dump(b)

    # Check if we have found the solution already?
    if np.sum(b == ord(".")) == 0:
        print(f"Done!! {print_time(b[1:-1, 1:-1])}")
        dump(b)
        return

    # Find the options available for this square
    l, r, u, d = necessary_connections(surr)
    if l + r + u + d == 2:
        # two connections known, only one option left
        options = [two_connections_map[(l, r, u, d)],]
    elif l + r + u + d == 1:
        # one connection known, there are three options
        options = one_connection_map[(l, r, u, d)]
    elif l + r + u + d > 2:
        # inconsistent state!
        return
    else:
        # nothing known, should not happen if we start with an open end
        raise RuntimeError("no connections known, shouldn't be here")

    # Explore the options
    dirs = {
        ord("-"): ((0, -1), (0, 1)),
        ord("|"): ((-1, 0), (1, 0)),
        ord("F"): ((1, 0), (0, 1)),
        ord("7"): ((1, 0), (0, -1)),
        ord("J"): ((-1, 0), (0, -1)),
        ord("L"): ((-1, 0), (0, 1)),
    }
    for opt in options:
        # work out the new open_end depending on where we came from
        possible_open_ends = [(open_end[0] + d[0], open_end[1] + d[1]) for d in dirs[opt]]
        # the last trajectory point is not an option
        possible_open_ends.remove(traj[-1][:2])
        new_oe = possible_open_ends[0]
        new_node = (open_end[0], open_end[1], opt)
        if new_node in traj:
            # avoid small closed loops
            continue
        search(board, traj + [new_node,], new_oe)

# cheated and found an open end
open_end = (1, 136)  # where to work next
traj = [(1, 135, padded_board[1, 135])]  # a list of (i, j, choice) choices made so far
# example data:
#open_end = (2, 2)
#traj = [(1, 2, padded_board[1, 2]),]
search(padded_board, traj, open_end)
