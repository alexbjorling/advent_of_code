# build a dict of each node's neighbors
neighbors = {}
with open("input.txt", "r") as fp:
    for line in fp:
        num1, nums = line.strip().split("-")
        for num2 in nums.split(","):
            # connect num1 and num2 in both directions
            num1, num2 = int(num1), int(num2)
            neighbors[num1] = neighbors.get(num1, set()).union({num2,})
            neighbors[num2] = neighbors.get(num2, set()).union({num1,})

# find the corners
corners = []
for k, v in neighbors.items():
    if len(v) == 2:
        corners.append(k)

# a helper that finds consecutive shells away from a corner,
# where a shell is a set of nodes that are the same distance
# from the corner
def expand_shells(shells):
    new = set()
    for n in shells[-1]:
        for candidate in neighbors[n]:
            if candidate not in shells[-2]:
                new.add(candidate)
    shells.append(new)
    return shells

# a helper to see if a set of lists contains a common number
# (and if so, what it is)
def has_common_number(lists):
    for n in lists[0]:
        is_common_number = True
        for l in lists[1:]:
            if n not in l:
                is_common_number = False
                break
        if is_common_number:
            return True, n
    return False, -1

# consecutive shells for each corner (first element empty)
shells = [[[], [c,]] for c in corners]

# find the center by expanding shells from each corner until
# the shells contain a common number
done = False
while not done:
    for i in range(4):
        shells[i] = expand_shells(shells[i])
    done, answer = has_common_number([s[-1] for s in shells])

assert answer == 1249
