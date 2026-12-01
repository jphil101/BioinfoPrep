# Hybrid Fitch-Margoliash: clustering by hand, then Biopython draws the tree and fitchtree scores the fit.

# ---------------------------------------------------------------- Part 1: Fitch-Margoliash (plain Python)
names = ["A", "B", "C", "D"]
d = [[0,  22, 39, 39],
     [22,  0, 41, 41],
     [39, 41,  0, 18],
     [39, 41, 18,  0]]

taxa = names[:]                                 # keep the originals for Part 2
original = [row[:] for row in d]
size = [1] * len(names)                         # how many taxa are in each cluster
depth = [0] * len(names)                        # average branch length from a cluster's node down to its taxa

if len(names) < 3:
    raise SystemExit("Fitch-Margoliash needs at least 3 taxa.")

while len(names) > 3:
    # find the closest pair (a, b)
    a, b = 0, 1
    for i in range(len(names)):
        for j in range(i+1, len(names)):
            if d[i][j] < d[a][b]:
                a, b = i, j

    # everything else is one group R: its distance to a (and b) is the average over its taxa
    others = [k for k in range(len(names)) if k != a and k != b]
    total = sum(size[k] for k in others)
    dAR = sum(size[k] * d[a][k] for k in others) / total
    dBR = sum(size[k] * d[b][k] for k in others) / total

    # 3-point formula; subtract the depth already inside a and b
    la = (d[a][b] + dAR - dBR) / 2
    lb = d[a][b] - la
    print("Join", names[a], "+", names[b], "at distance", d[a][b])
    names[a] = "(" + names[a] + ":" + str(round(la - depth[a], 4)) + "," + names[b] + ":" + str(round(lb - depth[b], 4)) + ")"

    # new cluster: average depth and distances, averaged over its taxa, stored in row/column a
    depth[a] = (size[a] * la + size[b] * lb) / (size[a] + size[b])
    for k in others:
        d[a][k] = (size[a] * d[a][k] + size[b] * d[b][k]) / (size[a] + size[b])
        d[k][a] = d[a][k]
    size[a] += size[b]

    # remove b
    del names[b], size[b], depth[b], d[b]
    for row in d:
        del row[b]

# the last three meet at one node (3-point formula again)
x = (d[0][1] + d[0][2] - d[1][2]) / 2 - depth[0]
y = (d[0][1] + d[1][2] - d[0][2]) / 2 - depth[1]
z = (d[0][2] + d[1][2] - d[0][1]) / 2 - depth[2]
newick = "(" + names[0] + ":" + str(round(x, 4)) + "," + names[1] + ":" + str(round(y, 4)) + "," + names[2] + ":" + str(round(z, 4)) + ");"
print("Newick tree:", newick)

# ---------------------------------------------------------------- Part 2: Biopython draws, fitchtree scores the fit
try: import Bio, matplotlib, fitchtree
except ImportError: import os, sys; os.system(f'"{sys.executable}" -m pip install biopython matplotlib fitchtree')   # install if missing

from Bio import Phylo
from io import StringIO
from fitchtree import percent_standard_deviation

tree = Phylo.read(StringIO(newick), "newick")
print("Percent standard deviation:", round(percent_standard_deviation(tree, original, taxa), 2), "(0 = perfect fit)")
Phylo.draw(tree, branch_labels=lambda c: c.branch_length)
