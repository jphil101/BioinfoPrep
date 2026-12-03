# Hybrid neighbour joining: joining by hand, then Biopython draws the tree.

# ---------------------------------------------------------------- Part 1: by hand
names = ["A", "B", "C", "D", "E"]
d = [[0,  5,  9,  9,  8],
     [5,  0, 10, 10,  9],
     [9, 10,  0,  8,  7],
     [9, 10,  8,  0,  3],
     [8,  9,  7,  3,  0]]

while len(names) > 3:
    n = len(names)
    r = [sum(row) for row in d]                # r[i] = total distance from i to all the others

    # Q matrix: Q(i, j) = (n-2)*d(i, j) - r[i] - r[j]
    q = [[0]*n for i in range(n)]
    for i in range(n):
        for j in range(n):
            q[i][j] = (n-2)*d[i][j] - r[i] - r[j]

    # find the pair (a, b) with the smallest Q
    a, b = 0, 1
    for i in range(n):
        for j in range(i+1, n):
            if q[i][j] < q[a][b]:
                a, b = i, j

    # branch lengths
    la = d[a][b] / 2 + (r[a] - r[b]) / (2 * (n-2))
    lb = d[a][b] - la

    # join a and b (stored in a)
    names[a] = f"({names[a]}:{la},{names[b]}:{lb})"

    # new distances (stored in row/column a)
    for k in range(n):
        if k != a and k != b:
            d[a][k] = (d[a][k] + d[b][k] - d[a][b]) / 2
            d[k][a] = d[a][k]

    # remove b
    del names[b], d[b]
    for row in d:
        del row[b]

# the last three meet at one node (3-point formula)
x = (d[0][1] + d[0][2] - d[1][2]) / 2
y = (d[0][1] + d[1][2] - d[0][2]) / 2
z = (d[0][2] + d[1][2] - d[0][1]) / 2
newick = f"({names[0]}:{x},{names[1]}:{y},{names[2]}:{z});"

# ---------------------------------------------------------------- Part 2: Biopython draws the tree
try: import Bio, matplotlib
except ImportError: import os, sys; os.system(f'"{sys.executable}" -m pip install biopython matplotlib')   # install if missing

from Bio import Phylo
from io import StringIO

tree = Phylo.read(StringIO(newick), "newick")
Phylo.draw(tree, branch_labels=lambda c: c.branch_length and round(c.branch_length, 4))
