import re
import itertools

# store data as {name: (r, m)}, where r and m are lists of
# strings representing the recursive and mundane maps
blocks = {}
with open("input.txt", "r") as fp:
    f = fp.read()
for block in f.split("\n\n\n"):
    name, recursive, mundane = block.split("\n\n")
    name = re.findall(r"\"(.)\"", name)[0]
    recursive = recursive.strip().split("\n")
    mundane = mundane.strip().split("\n")
    blocks[name] = (recursive, mundane)

# each mundane block has an entrance in the middle of its top,
# bottom, left and right edge. work out the internal distances
# between the ports of each block type, with simple BFS
mundane_dists = {}
for name, (rec, mun) in blocks.items():
    N = len(mun[0])
    mundane_dists[name] = dict()
    doors = {"b": (N-1, N//2), "t": (0, N//2), "l": (N//2, 0), "r": (N//2, N-1)}
    assert (mun[0][N//2] == "." and mun[N-1][N//2] == "."
            and mun[N//2][0] == "." and mun[N//2][N-1] == ".")
    for d1, d2 in itertools.combinations(doors.keys(), 2):
        # look for doors[d2][0], doors[d2][1]
        visited = set()
        q = [(doors[d1][0], doors[d1][1], 0)]
        while q:
            # get a position from the open set
            i, j, steps_so_far = q.pop(0)
            # check if we are there
            if (i, j) == (doors[d2][0], doors[d2][1]):
                mundane_dists[name][(d1, d2)] = steps_so_far
                mundane_dists[name][(d2, d1)] = steps_so_far
                break
            # find all the neighbors and append them if they are new
            neighs = ((-1, 0), (1, 0), (0, -1), (0, 1))
            for di, dj in neighs:
                i_, j_ = i + di, j + dj
                if (i_ >= N) or (i_ < 0) or (j_ >= N) or (j_ < 0):
                    continue
                if (i_, j_) not in visited and mun[i_][j_] == ".":
                    q.append((i_, j_, steps_so_far + 1))
                    visited.add((i_, j_))

def measure(outer_name, inner_distances):
    """
    Expand a single block once, and return its pairwise port distances.
    The dict inner_distances describes the pairwise port distances of
    the input block's constituents. Only mid-edge doors at r, l, t, and
    b are allowed.
    """
    ret_dists = dict()
    field = blocks[outer_name][0]
    NN = len(field)
    edge_positions = [(0, NN//2, "t"), (NN-1, NN//2, "b"), (NN//2, 0, "l"), (NN//2, NN-1, "r")]
    for start, goal in itertools.combinations(edge_positions, 2):
        q = [start + (0,)]
        visited = set((start,))
        while q:
            i, j, side, steps = q.pop(0)
            inner_name = field[i][j]
            if (i, j, side) == goal:
                ret_dists[(start[-1], goal[-1])] = steps
                ret_dists[(goal[-1], start[-1])] = steps
                break
            # internal movements
            for new_side in ("b", "t", "l", "r"):
                if (side, new_side) in inner_distances[inner_name] and (i, j, new_side) not in visited:
                    q.append((i, j, new_side, steps + inner_distances[inner_name][(side, new_side)]))
                    visited.add((i, j, new_side))
            # one step to the neighboring block
            directions = {"b": (1, 0), "t": (-1, 0), "l": (0, -1), "r": (0, 1)}
            opposites = {"b": "t", "t": "b", "l": "r", "r": "l"}
            di, dj = directions[side]
            i_, j_ = i + di, j + dj
            if i_ >= 0 and i_ < NN and j_ >= 0 and j_ < NN:
                new_pos = (i_, j_, opposites[side])
                if new_pos not in visited:
                    q.append(new_pos + (steps + 1,))
                    visited.add(new_pos)
    return ret_dists

# Now do BFS between all the doors of each block type, expanded
# once. Record the distances, then repeat.
inner_dists = mundane_dists
for i in range(9):
    outer_dists = {}
    for name in blocks.keys():
        outer_dists[name] = measure(name, inner_dists)
    inner_dists = outer_dists
assert outer_dists["T"][("l", "r")] == 1081927349289874
