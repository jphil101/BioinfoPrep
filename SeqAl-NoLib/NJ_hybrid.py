# Hybrid neighbour joining: joining by hand, then Biopython draws the tree.

# ---------------------------------------------------------------- Part 1: neighbour joining (plain Python)
names = ["A", "B", "C", "D", "E"]
d = [[0,  5,  9,  9,  8],
     [5,  0, 10, 10,  9],
     [9, 10,  0,  8,  7],
     [9, 10,  8,  0,  3],
     [8,  9,  7,  3,  0]]

if len(names) < 3:
    raise SystemExit("Neighbour joining needs at least 3 taxa.")

while len(names) > 3:
    n = len(names)
    r = [sum(row) for row in d]                 # r[i] = total distance from i to all the others

    # find the pair (a, b) with the smallest Q = (n-2)*d(a,b) - r[a] - r[b]
    a, b = 0, 1
    for i in range(n):
        for j in range(i+1, n):
            if (n-2)*d[i][j] - r[i] - r[j] < (n-2)*d[a][b] - r[a] - r[b]:
                a, b = i, j

    # new node u: branch lengths to a and b
    la = d[a][b] / 2 + (r[a] - r[b]) / (2 * (n-2))
    lb = d[a][b] - la
    print("Join", names[a], "+", names[b], "  Q =", (n-2)*d[a][b] - r[a] - r[b])
    names[a] = "(" + names[a] + ":" + str(round(la, 4)) + "," + names[b] + ":" + str(round(lb, 4)) + ")"

    # new distances: d(u, k) = (d(a, k) + d(b, k) - d(a, b)) / 2, stored in row/column a
    for k in range(n):
        if k != a and k != b:
            d[a][k] = (d[a][k] + d[b][k] - d[a][b]) / 2
            d[k][a] = d[a][k]

    # remove b
    del names[b], d[b]
    for row in d:
        del row[b]

# the last three meet at one node
x = (d[0][1] + d[0][2] - d[1][2]) / 2
y = d[0][1] - x
z = d[0][2] - x
newick = "(" + names[0] + ":" + str(round(x, 4)) + "," + names[1] + ":" + str(round(y, 4)) + "," + names[2] + ":" + str(round(z, 4)) + ");"
print("Newick tree:", newick)

# ---------------------------------------------------------------- Part 2: Biopython draws the tree
try: import Bio, matplotlib
except ImportError: import os, sys; os.system(f'"{sys.executable}" -m pip install biopython matplotlib')   # install if missing

from Bio import Phylo
from io import StringIO

tree = Phylo.read(StringIO(newick), "newick")
Phylo.draw(tree, branch_labels=lambda c: c.branch_length)
