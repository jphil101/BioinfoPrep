"""Checks for the *_hybrid.py scripts.    Run:  python -m pytest test_hybrids.py

Each hybrid does the algorithm by hand (Part 1) and hands the result to a library (Part 2). These tests run
the scripts on many inputs and compare the hand-made trees / alignments with an independent implementation:
Biopython (UPGMA, which is WPGMA, and NJ), an independent version of the class-notes Fitch-Margoliash,
and the no-library aligners in this folder.
"""
import io
import os
import random
import re
from contextlib import redirect_stdout
from itertools import combinations
from pathlib import Path
from unittest import mock

os.environ["MPLBACKEND"] = "Agg"                                # plots are drawn off-screen

import matplotlib.pyplot as plt
import pytest
from Bio.Phylo.BaseTree import Clade, Tree
from Bio.Phylo.TreeConstruction import DistanceMatrix, DistanceTreeConstructor
from fitchtree import fitch_margoliash

from needleman_wunsch import needleman_wunsch
from smith_waterman import smith_waterman

HERE = Path(__file__).parent


def run(script, names=None, d=None, typed=()):
    """Run a hybrid script, optionally with its `names = [...]` / `d = [[...]]` replaced and `typed`
    answers fed to input(). Returns the script's variables plus what it printed under "_printed"."""
    src = (HERE / script).read_text()
    if names is not None:
        src, n = re.subn(r"^names = \[.*?\]", f"names = {names!r}", src, count=1, flags=re.M)
        assert n == 1
    if d is not None:
        src, n = re.subn(r"^d = \[\[.*?\]\]", f"d = {d!r}", src, count=1, flags=re.M | re.S)
        assert n == 1
    answers, out = iter(typed), io.StringIO()
    plt.close("all")
    with mock.patch("builtins.input", lambda prompt="": next(answers)), redirect_stdout(out):
        g = {"__name__": "__main__"}
        exec(compile(src, str(HERE / script), "exec"), g)
    return {**g, "_printed": out.getvalue()}


def paths(tree, names):
    return {(x, y): tree.distance(x, y) for x, y in combinations(names, 2)}


def assert_same_tree(tree, expected, names, tol=1e-9):
    """Same leaf-to-leaf path lengths (so the same tree, whatever the rooting)."""
    got, want = paths(tree, names), paths(expected, names)
    for pair in got:
        assert got[pair] == pytest.approx(want[pair], abs=tol), pair


def random_matrix(n, seed):
    """Symmetric matrix of distinct random distances (no ties, so every method's choices are unambiguous)."""
    rng = random.Random(seed)
    d = [[0.0] * n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        d[i][j] = d[j][i] = round(rng.uniform(1, 30), 3)
    return d


def biopython(method, names, d):
    dm = DistanceMatrix(names, [row[:i + 1] for i, row in enumerate(d)])
    return getattr(DistanceTreeConstructor(), method)(dm)


# ---------------------------------------------------------------- trees: the examples in the scripts

def leaf_lengths(tree):
    return {c.name: c.branch_length for c in tree.get_terminals()}


def test_upgma_example():
    t = run("UPGMA_hybrid.py")["tree"]
    assert leaf_lengths(t) == {"A": 2, "B": 2, "C": 3, "D": 3}
    assert t.distance("A", "C") == 2 + 2.5 + 1.5 + 3                   # ((A:2,B:2):2.5,(C:3,D:3):1.5)
    assert all(t.distance(n) == 4.5 for n in "ABCD")                   # every leaf at height 9 / 2


def test_nj_example_is_wikipedia():
    t = run("NJ_hybrid.py")["tree"]
    assert leaf_lengths(t) == {"A": 2, "B": 3, "C": 4, "D": 2, "E": 1}
    assert t.distance("A", "D") == 2 + 3 + 2 + 2                       # internal branches 3 and 2


def test_fitch_example_is_mount():
    g = run("FitchMargoliash_hybrid.py")
    assert leaf_lengths(g["tree"]) == {"A": 10, "B": 12, "C": 9, "D": 9}
    assert g["tree"].distance("A", "C") == 10 + 20 + 9                # internal branch 20


# ---------------------------------------------------------------- trees: against the libraries

def test_upgma_is_wpgma_wikipedia():
    # the Wikipedia 5S rRNA example: WPGMA puts the root at 17.5 (true UPGMA would give 16.5)
    names = list("abcde")
    d = [[0, 17, 21, 31, 23], [17, 0, 30, 34, 21], [21, 30, 0, 28, 39], [31, 34, 28, 0, 43], [23, 21, 39, 43, 0]]
    t = run("UPGMA_hybrid.py", names, d)["tree"]
    assert all(t.distance(n) == pytest.approx(17.5) for n in names)


@pytest.mark.parametrize("n", range(2, 9))
@pytest.mark.parametrize("seed", range(6))
def test_upgma_matches_biopython(n, seed):
    names = [f"T{i}" for i in range(n)]
    d = random_matrix(n, seed)
    tree = run("UPGMA_hybrid.py", names, [row[:] for row in d])["tree"]
    assert_same_tree(tree, biopython("upgma", names, d), names)


@pytest.mark.parametrize("n", range(3, 9))
@pytest.mark.parametrize("seed", range(6))
def test_nj_matches_biopython(n, seed):
    names = [f"T{i}" for i in range(n)]
    d = random_matrix(n, seed)
    tree = run("NJ_hybrid.py", names, [row[:] for row in d])["tree"]
    assert_same_tree(tree, biopython("nj", names, d), names)


def fm_class_method(names, d):
    """The Fitch-Margoliash method from the class notes, written a different way as a reference:
    clusters are nested tuples, and the distance between two clusters is worked out by recursion as the
    simple average of their two halves (the notes' "simple average, denominator 2")."""
    base = {(x, y): d[i][j] for i, x in enumerate(names) for j, y in enumerate(names)}

    def dist(X, Y):
        if isinstance(X, tuple):
            return (dist(X[0], Y) + dist(X[1], Y)) / 2
        if isinstance(Y, tuple):
            return (dist(X, Y[0]) + dist(X, Y[1])) / 2
        return base[X, Y]

    clade = {x: Clade(name=x) for x in names}
    h = {x: 0 for x in names}
    clusters = list(names)
    while len(clusters) > 3:
        A, B = min(combinations(clusters, 2), key=lambda pair: dist(*pair))      # 0. closest pair
        rest = [C for C in clusters if C not in (A, B)]
        dAR = sum(dist(A, C) for C in rest) / len(rest)                          # 1. distance to Remaining
        dBR = sum(dist(B, C) for C in rest) / len(rest)
        ha = (dist(A, B) + dAR - dBR) / 2                                        # 2. 3-point formula
        hb = dist(A, B) - ha
        clade[A].branch_length, clade[B].branch_length = ha - h[A], hb - h[B]    # 5. minus what's inside
        clade[A, B], h[A, B] = Clade(clades=[clade[A], clade[B]]), (ha + hb) / 2
        clusters = rest + [(A, B)]
    X, Y, Z = clusters
    for p, q, r in ((X, Y, Z), (Y, X, Z), (Z, X, Y)):
        clade[p].branch_length = (dist(p, q) + dist(p, r) - dist(q, r)) / 2 - h[p]
    return Tree(Clade(clades=[clade[X], clade[Y], clade[Z]]))


@pytest.mark.parametrize("n", range(3, 10))
@pytest.mark.parametrize("seed", range(8))
def test_fitch_matches_class_method(n, seed):
    names = [f"T{i}" for i in range(n)]
    d = random_matrix(n, seed)
    g = run("FitchMargoliash_hybrid.py", names, [row[:] for row in d])
    assert_same_tree(g["tree"], fm_class_method(names, d), names)


@pytest.mark.parametrize("seed", range(8))
def test_fitch_matches_fitchtree_up_to_four_taxa(seed):
    # with 3-4 taxa simple and taxa-weighted averaging agree, so fitchtree must give the same tree
    for n in (3, 4):
        names = [f"T{i}" for i in range(n)]
        d = random_matrix(n, seed)
        tree = run("FitchMargoliash_hybrid.py", names, [row[:] for row in d])["tree"]
        assert_same_tree(tree, fitch_margoliash(d, names), names)


@pytest.mark.parametrize("script", ["UPGMA_hybrid.py", "NJ_hybrid.py", "FitchMargoliash_hybrid.py"])
def test_only_the_tree_is_output(script):
    assert run(script)["_printed"] == ""                                 # no extra printouts


@pytest.mark.parametrize("script", ["UPGMA_hybrid.py", "NJ_hybrid.py", "FitchMargoliash_hybrid.py"])
def test_branch_lengths_drawn(script):
    t = run(script)["tree"]
    labels = {text.get_text() for text in plt.gca().texts}
    for c in t.find_clades():
        if c.branch_length:
            assert str(round(c.branch_length, 4)) in labels


# ---------------------------------------------------------------- alignment hybrids

random.seed(7)
PAIRS = [("GATTACA", "GCATGCU"), ("AAA", "AA"), ("ACAC", "AC"), ("", "ACG"), ("ACG", ""), ("", "")]
PAIRS += [("".join(random.choices("ACGT", k=random.randint(0, 7))), "".join(random.choices("ACGT", k=random.randint(0, 7))))
          for _ in range(40)]
SCHEMES = [(1, -1, -2), (1, -1, -1), (2, -1, -1), (1, 0, 0)]


@pytest.mark.parametrize("scheme", SCHEMES)
def test_needleman_wunsch_hybrid(scheme):
    for a, b in PAIRS:
        g = run("needleman_wunsch_hybrid.py", typed=[a, b, *map(str, scheme)])
        got = sorted((p.aligned1, p.aligned2) for p in g["result"].alignments)
        assert got == sorted(needleman_wunsch(a, b, *scheme)[1]), (a, b, scheme)
        assert g["em"] == needleman_wunsch(a, b, *scheme)[0]


@pytest.mark.parametrize("scheme", SCHEMES)
def test_smith_waterman_hybrid(scheme):
    for a, b in PAIRS:
        g = run("smith_waterman_hybrid.py", typed=[a, b, *map(str, scheme)])
        got = sorted((p.start1 - 1, p.start2 - 1, p.aligned1, p.aligned2) for p in g["result"].alignments)
        assert got == sorted(smith_waterman(a, b, *scheme)[1]), (a, b, scheme)
        assert g["em"] == smith_waterman(a, b, *scheme)[0]


def test_alignment_input_cleaned():
    g = run("needleman_wunsch_hybrid.py", typed=["  gattaca ", "GCATGCU", "1", "-1", "-1"])
    assert g["seq1"] == "GATTACA" and len(g["result"].alignments) == 3
