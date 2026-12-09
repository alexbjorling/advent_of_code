from part1 import padded_board, fill, print_time, dump
import numpy as np

# Fill in the padded board as far as trivially possible
filled = 0
while f_ := fill(padded_board):
    filled += f_

# Now we have to search....
print(f"There are {np.sum(padded_board==ord("."))} unknowns")

# Depth first!!
def is_consistent(board, traj, open_end):
    # Take a board and a trajectory, which shows what has been done
    # so far. Let open_end indicate which unknown position is to be
    # determined next.

    # Local working copy, fill in what has been done so far
    b = board.copy()
    for coords, character in traj:
        b[coord] = character

    # Check if this state is actually consistent
    consistent = ...
    if not consistent: return False

    # Check if we have found the solution already?
    if np.sum(board == ord(".")) == 0:
        print(f"Done!! {print_time(board[1:-1, 1:-1])}")

    # Find the possible choices for open_end, and which
    # the new open end would be for each. Spawn recursions.
    ...
    #
    for choice, oe in zip(choices, new_oe):
        is_consistent(board, traj+choice, new_oe)


# cheated and found an open end
open_end = (1, 136)  # where to work next
traj = [(1, 135, padded_board[1, 135])]  # a list of (i, j, choice) choices made so far
# is_consistent(padded_board, traj, open_end)
