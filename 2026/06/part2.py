from part1 import neighbors, expand_shells

# helper to find (manhattan) distance between two nodes
def get_distance(n1, n2):
    shells = [[], [n1,]]
    while not n2 in shells[-1]:
        shells = expand_shells(shells)
    return len(shells) - 2

d1 = get_distance(1, 2026)
d2 = get_distance(2, 2026)
d3 = get_distance(3, 2026)

# we have these known coordinates
# 1: 47,30
# 2: 29,59
# 3: 56,35

# finding solutions to these equations isn't enough,
# there are 9 solutions. tried them and the second one
# was right. have to work out more conditions...
# abs(47 - x) + abs(30 - y) = d1
# abs(29 - x) + abs(59 - y) = d2
# abs(56 - x) + abs(35 - y) = d3
for x in range(0, 100):
    for y in range(0, 100):
        if (abs(47 - x) + abs(30 - y) == d1
            and abs(29 - x) + abs(59 - y) == d2
            and abs(56 - x) + abs(35 - y) == d3
        ):
            print(x, y)

answer = (30, 52)
