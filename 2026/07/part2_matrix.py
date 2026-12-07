# builds a matrix A x = b for direct inversion, but fails as
# the matrix isn't even square.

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

# set up a matrix equation with the known relations
nodes = list(all_nodes)
N = len(nodes)
import numpy as np
A = []
xx = []
yy = []
for k, v in known.items():
    # a = r
    row = np.zeros(N, dtype=int)
    ind = nodes.index(k)
    row[ind] = 1
    xx.append(v[0])
    yy.append(v[1])
    A.append(row)

for k, v in rel.items():
    # a = b + r
    # a - b = r
    ind_a = nodes.index(k)
    ind_b = nodes.index(v[0])
    row = np.zeros(N, dtype=int)
    row[ind_a] = 1
    row[ind_b] = -1
    xx.append(v[1])
    yy.append(v[2])
    A.append(row)

for k, v in between.items():
    # a + c = 2*b
    # a -2b + c = 0
    row = np.zeros(N, dtype=int)
    ind_b = nodes.index(k)
    ind_a = nodes.index(v[0])
    ind_c = nodes.index(v[1])
    row[ind_a] = 1
    row[ind_b] = -1
    row[ind_c] = 1
    xx.append(0)
    yy.append(0)
    A.append(row)

# np.array(A) is not square, so can't do
# np.linalg.solve(A, xx)
# np.linalg.solve(A, yy)
