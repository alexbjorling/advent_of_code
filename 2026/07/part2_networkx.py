import networkx as nx
g = nx.Graph()

# build up a dict of known coordinates, and sets of relations
known = dict()
rel = set()
between = set()
all_nodes = set()
with open("input.txt", "r") as fp:
    for line in fp:
        if "is at" in line:
            k = line.split(" ")[0]
            x, y = line.split("is at")[1].strip().split(",")
            known[k] = (int(x), int(y))
            all_nodes.add(k)
            g.add_node(k)
        elif "from" in line:
            # B is +17,-161 from A
            b = line.split(" ")[0]
            a = line.split(" ")[-1].strip()
            dx = int(line.split(",")[0].split(" ")[-1])
            dy = int(line.split(",")[1].split(" ")[0])
            rel.add((b, a, dx, dy))
            all_nodes.add(a)
            all_nodes.add(b)
            g.add_edge(a, b)
        elif "between" in line:
            # D is between E and B
            d = line.split(" ")[0]
            e = line.split("and")[0].strip().split(" ")[-1]
            b = line.split("and")[1].strip()
            between.add((e, d, b))
            all_nodes.add(d)
            all_nodes.add(e)
            all_nodes.add(b)
            g.add_edge(e, d)
            g.add_edge(d, b)

# iteratively use the relations and fill up the known positions,
# until we aren't growing the list of known coordinates. remove
# relations as they are used up to see what is left.
old_len = 0
known0, rel0, between0 = len(known), len(rel), len(between)
while len(known) > old_len:
    old_len = len(known)
    new_rel = set()
    for n1, n2, dx, dy in rel:
        # n1 = n2 + (dx, dy)
        if n2 in known and n1 not in known:
            known[n1] = (known[n2][0] + dx, known[n2][1] + dy)
        elif n1 in known and n2 not in known:
            known[n2] = (known[n1][0] - dx, known[n1][1] - dy)
        elif n1 in known and n2 in known:
            # check for consistency
            assert known[n1] == (known[n2][0] + dx, known[n2][1] + dy)
        else:
            new_rel.add((n1, n2, dx, dy))
    rel = new_rel
    new_between = set()
    for n1, n2, n3 in between:
        # there's a row n1 - n2 - n3, fill in the third if we have two
        if n1 in known and n3 in known and n2 not in known:
            # 1 and 3 known, fill in 2
            known[n2] = ((known[n1][0] + known[n3][0]) // 2,
                            (known[n1][1] + known[n3][1]) // 2)
        elif n2 in known and n3 in known and n1 not in known:
            # 2 and 3 known, fill in 1
            known[n1] = (2 * known[n2][0] - known[n3][0],
                            2 * known[n2][1] - known[n3][1])
        elif n1 in known and n2 in known and n3 not in known:
            # 1 and 2 known, fill in 3
            known[n3] = (2 * known[n2][0] - known[n1][0],
                            2 * known[n2][1] - known[n1][1])
        elif n1 in known and n2 in known and n3 in known:
            assert known[n3] == (
                2 * known[n2][0] - known[n1][0],
                2 * known[n2][1] - known[n1][1])
        else:
            new_between.add((n1, n2, n3))
    between = new_between

cc = list(nx.connected_components(g))
lengths = [len(c) for c in cc]
print(f"There are {len(cc)} connected components of lengths {lengths}")
knowns = [0,] * len(cc)
for k in known.keys():
    for i in range(len(cc)):
        if k in cc[i]:
            knowns[i] += 1
print(f"number of known positions in each component is {knowns}")

# none of the remaining relations should concern the full component,
# and none of them should involve known positions
for n1, n2, _, _ in rel:
    assert n1 not in cc[1] and n2 not in cc[1]
    assert n1 not in known and n2 not in known
for n1, n2, n3 in between:
    assert n1 not in cc[1] and n2 not in cc[1] and n3 not in cc[1]
    assert ((n1 in known) + (n2 in known) + (n3 in known)) < 2

print(f"first component has {lengths[0]-knowns[0]} unknowns")
print(f"there are {len(rel) + len(between)} relations left")
