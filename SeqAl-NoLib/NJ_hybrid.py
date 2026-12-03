# Hybrid neighbour joining: joining by hand, Biopython holds the tree and draws it.

try: import Bio, matplotlib
except ImportError: import os, sys; os.system(f'"{sys.executable}" -m pip install biopython matplotlib')   # install if missing

from Bio import Phylo
from Bio.Phylo.BaseTree import Clade, Tree

# ---------------------------------------------------------------- Part 1: neighbour joining (by hand)
names = ["A", "B", "C", "D", "E"]
d = [[0,  5,  9,  9,  8],
     [5,  0, 10, 10,  9],
     [9, 10,  0,  8,  7],
     [9, 10,  8,  0,  3],
     [8,  9,  7,  3,  0]]

nodes = [Clade(name=n) for n in names]        # one tree node per taxon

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

    # new node u joining a and b, with its two branch lengths
    print("Join", names[a], "+", names[b], "  Q =", (n-2)*d[a][b] - r[a] - r[b])
    nodes[a].branch_length = d[a][b] / 2 + (r[a] - r[b]) / (2 * (n-2))
    nodes[b].branch_length = d[a][b] - nodes[a].branch_length
    nodes[a] = Clade(clades=[nodes[a], nodes[b]])
    names[a] = names[a] + names[b]

    # new distances: d(u, k) = (d(a, k) + d(b, k) - d(a, b)) / 2, stored in row/column a
    for k in range(n):
        if k != a and k != b:
            d[a][k] = (d[a][k] + d[b][k] - d[a][b]) / 2
            d[k][a] = d[a][k]

    # remove b
    del names[b], nodes[b], d[b]
    for row in d:
        del row[b]

# the last three meet at one node
nodes[0].branch_length = (d[0][1] + d[0][2] - d[1][2]) / 2
nodes[1].branch_length = d[0][1] - nodes[0].branch_length
nodes[2].branch_length = d[0][2] - nodes[0].branch_length
tree = Tree(Clade(clades=nodes))

# ---------------------------------------------------------------- Part 2: Biopython draws the tree
Phylo.draw(tree, branch_labels=lambda c: c.branch_length and round(c.branch_length, 4))
