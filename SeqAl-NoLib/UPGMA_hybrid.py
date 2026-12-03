# Hybrid UPGMA (WPGMA, as taught): clustering by hand, Biopython holds the tree and draws it.

try: import Bio, matplotlib
except ImportError: import os, sys; os.system(f'"{sys.executable}" -m pip install biopython matplotlib')   # install if missing

from Bio import Phylo
from Bio.Phylo.BaseTree import Clade, Tree

# ---------------------------------------------------------------- Part 1: clustering (by hand)
names = ["A", "B", "C", "D"]
d = [[0,  4,  8,  10],
     [4,  0,  8,  10],
     [8,  8,  0,  6],
     [10, 10, 6,  0]]

nodes = [Clade(name=n) for n in names]        # one tree node per taxon
height = [0] * len(names)                     # every taxon starts at height 0

while len(names) > 1:
    # find the closest pair (a, b)
    a, b = 0, 1
    for i in range(len(names)):
        for j in range(i+1, len(names)):
            if d[i][j] < d[a][b]:
                a, b = i, j

    # new node: height = d/2, branch = height - child's height
    h = d[a][b] / 2
    print("Merge", names[a], "+", names[b], "at distance", d[a][b])
    nodes[a].branch_length = h - height[a]
    nodes[b].branch_length = h - height[b]
    nodes[a] = Clade(clades=[nodes[a], nodes[b]])
    names[a] = names[a] + names[b]
    height[a] = h

    # new distances: d(ab, k) = (d(a, k) + d(b, k)) / 2, stored in row/column a
    for k in range(len(names)):
        if k != a and k != b:
            d[a][k] = (d[a][k] + d[b][k]) / 2
            d[k][a] = d[a][k]

    # remove b
    del names[b], nodes[b], height[b], d[b]
    for row in d:
        del row[b]

tree = Tree(nodes[0])

# ---------------------------------------------------------------- Part 2: Biopython draws the tree
Phylo.draw(tree, branch_labels=lambda c: c.branch_length and round(c.branch_length, 4))
