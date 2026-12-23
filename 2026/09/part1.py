import numpy as np

# Store the board as an array of uint8
board = []
with open("input.txt", "r") as fp:
    for line in fp:
        board.append([ord(c) for c in line.strip()])
board = np.array(board, dtype=np.uint8)

# Pad it with # (blocks) to make the edges easier
padded_board = np.pad(board, 1, constant_values=ord("#"))

# Helper to find which connections a central square could have
def possible_connections(surr_3x3):
    l = surr_3x3[1, 0] in [ord("-"), ord("F"), ord("L"), ord(".")]
    r = surr_3x3[1, 2] in [ord("-"), ord("7"), ord("J"), ord(".")]
    u = surr_3x3[0, 1] in [ord("|"), ord("7"), ord("F"), ord(".")]
    d = surr_3x3[2, 1] in [ord("|"), ord("L"), ord("J"), ord(".")]
    return l, r, u, d

# Helper to find which connections a central square must have
def necessary_connections(surr_3x3):
    l = surr_3x3[1, 0] in [ord("-"), ord("F"), ord("L")]
    r = surr_3x3[1, 2] in [ord("-"), ord("7"), ord("J")]
    u = surr_3x3[0, 1] in [ord("|"), ord("7"), ord("F")]
    d = surr_3x3[2, 1] in [ord("|"), ord("L"), ord("J")]
    return l, r, u, d

# If a square has two neighbors out of (l, r, u, d), which circuit is it?
two_connections_map = {
    (1, 1, 0, 0): ord("-"),
    (1, 0, 1, 0): ord("J"),
    (1, 0, 0, 1): ord("7"),
    (0, 1, 1, 0): ord("L"),
    (0, 1, 0, 1): ord("F"),
    (0, 0, 1, 1): ord("|"),
}

# Helper to fill in the squares can be filled in one step. Run
# iteratively until nothing changes. Fills in place and returns
# the number of fills.
def fill(board):
    M, N = board.shape
    filled = 0
    # Fill in damaged squares that only have two possible connections.
    for i in range(M):
        for j in range(N):
            if board[i, j] != ord("."):
                continue
            surr = board[i-1:i+2, j-1:j+2]
            # check for NECESSARY connectivity (actual connections on neighbors)
            l, r, u, d = necessary_connections(surr)
            if (l + r + u + d) == 2:
                filled += 1
                board[i, j] = two_connections_map[(l, r, u, d)]
            # check for POSSIBLE connectivity (possible connections on neighbors, including unknowns)
            l, r, u, d = possible_connections(surr)
            if (l + r + u + d) == 2:
                filled += 1
                board[i, j] = two_connections_map[(l, r, u, d)]
            elif (l + r + u + d) == 1:
                filled += 1
                board[i, j] = ord("#")
    return filled

def print_time(board):
    base_times = {
        ord("|"): 2,
        ord("-"): 3,
        ord("F"): 5,
        ord("7"): 7,
        ord("L"): 11,
        ord("J"): 13,
    }
    M, N = board.shape
    tot = 0
    for i in range(M):
        for j in range(N):
            tot += (1 + i + 1000 * j) * base_times.get(board[i, j], 0)
    return tot

def dump(board):
    for row in board:
        print("".join([chr(c) for c in row]))

if __name__ == "__main__":
    filled = 0
    while f_ := fill(padded_board):
        filled += f_

    # Remove the pad
    board = padded_board[1:-1, 1:-1]
    assert print_time(board) == 7966856582
