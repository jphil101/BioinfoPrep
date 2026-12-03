# Hybrid Fitch-Margoliash: clustering by hand, then Biopython draws the tree.

# ---------------------------------------------------------------- Part 1: by hand
names = ["A", "B", "C", "D"]
d = [[0,  22, 39, 39],
     [22,  0, 41, 41],
     [39, 41,  0, 18],
     [39, 41, 18,  0]]

height = [0] * len(names)                      # how high each node sits above its taxa (on average)
size = [1] * len(names)                        # how many taxa each node holds

while len(names) > 3:
    n = len(names)

    # find the closest pair (a, b)
    a, b = 0, 1
    for i in range(n):
        for j in range(i+1, n):
            if d[i][j] < d[a][b]:
                a, b = i, j

    # R = everything else; its distance to a and to b is the average over its taxa
    others = [k for k in range(n) if k != a and k != b]
    total = sum(size[k] for k in others)
    dAR = sum(size[k] * d[a][k] for k in others) / total
    dBR = sum(size[k] * d[b][k] for k in others) / total

    # branch lengths: 3-point formula, minus the height already inside a and b
    ha = (d[a][b] + dAR - dBR) / 2
    hb = d[a][b] - ha
    la = ha - height[a]
    lb = hb - height[b]

    # join a and b (stored in a)
    names[a] = f"({names[a]}:{la},{names[b]}:{lb})"
    height[a] = (size[a] * ha + size[b] * hb) / (size[a] + size[b])

    # new distances (stored in row/column a): average over the taxa
    for k in range(n):
        if k != a and k != b:
            d[a][k] = (size[a] * d[a][k] + size[b] * d[b][k]) / (size[a] + size[b])
            d[k][a] = d[a][k]
    size[a] = size[a] + size[b]

    # remove b
    del names[b], height[b], size[b], d[b]
    for row in d:
        del row[b]

# the last three meet at one node (3-point formula, minus the height already inside each)
x = (d[0][1] + d[0][2] - d[1][2]) / 2 - height[0]
y = (d[0][1] + d[1][2] - d[0][2]) / 2 - height[1]
z = (d[0][2] + d[1][2] - d[0][1]) / 2 - height[2]
newick = f"({names[0]}:{x},{names[1]}:{y},{names[2]}:{z});"

# ---------------------------------------------------------------- Part 2: Biopython draws the tree
try: import Bio, matplotlib
except ImportError: import os, sys; os.system(f'"{sys.executable}" -m pip install biopython matplotlib')   # install if missing

from Bio import Phylo
from io import StringIO

tree = Phylo.read(StringIO(newick), "newick")
Phylo.draw(tree, branch_labels=lambda c: c.branch_length and round(c.branch_length, 4))
