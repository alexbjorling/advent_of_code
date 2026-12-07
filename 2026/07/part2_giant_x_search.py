# solves for all the available coordinates and then searches
# for a "giant X" among the known points - no luck.

# build up dicts of known positions and relations
known = {}
rel = {}
between = {}
all_nodes = set()
with open("input.txt", "r") as fp:
    for line in fp:
        if "is at" in line:
            k = line.split(" ")[0]
            x, y = line.split("is at")[1].strip().split(",")
            known[k] = (int(x), int(y))
            all_nodes.add(k)
        elif "from" in line:
            # B is +17,-161 from A
            b = line.split(" ")[0]
            a = line.split(" ")[-1].strip()
            dx = int(line.split(",")[0].split(" ")[-1])
            dy = int(line.split(",")[1].split(" ")[0])
            rel[b] = (a, dx, dy)
            all_nodes.add(a)
            all_nodes.add(b)
        elif "between" in line:
            # D is between E and B
            d = line.split(" ")[0]
            e = line.split("and")[0].strip().split(" ")[-1]
            b = line.split("and")[1].strip()
            between[d] = (e, b)
            all_nodes.add(d)
            all_nodes.add(e)
            all_nodes.add(b)

# iteratively use the relations and fill up the known positions,
# until we aren't growing the list of known coordinates
old_len = 0
while len(known) > old_len:
    old_len = len(known)
    for k, v in rel.items():
        # n1 is (dx, dy) from n2
        n1, n2 = k, v[0]
        dx, dy = v[1], v[2]
        if n2 in known and n1 not in known:
            known[n1] = (known[n2][0] + dx, known[n2][1] + dy)
        if n1 in known and n2 not in known:
            known[n2] = (known[n1][0] - dx, known[n1][1] - dy)
    for k, v in between.items():
        # there's a row n1 - n2 - n3, fill in the third if we have two
        n2 = k
        n1, n3 = v
        if n1 in known and n3 in known and n2 not in known:
            # 1 and 3 known, fill in 2
            known[n2] = ((known[n1][0] + known[n3][0]) // 2,
                         (known[n1][1] + known[n3][1]) // 2)
        if n2 in known and n3 in known and n1 not in known:
            # 2 and 3 known, fill in 1
            known[n1] = (2 * known[n2][0] - known[n3][0],
                         2 * known[n2][1] - known[n3][1])
        if n1 in known and n2 in known and n3 not in known:
            # 1 and 2 known, fill in 3
            known[n3] = (2 * known[n2][0] - known[n1][0],
                         2 * known[n2][1] - known[n1][1])

print(f"we have {len(known)} positions out of {len(all_nodes)}")

# do five points form a giant X somewhere?
positions = list(known.values())
for i in range(len(positions)):
    for j in range(i):
        # are i and j the corners of a square, with
        # corresponding corners and a center?
        pi = positions[i]
        pj = positions[j]
        center = ((pi[0] + pj[0]) / 2, (pi[1] + pj[1]) / 2)
        if (center in positions
            and (pi[1], pj[0]) in positions
            and (pj[1], pi[0]) in positions
        ):
            print(center)
