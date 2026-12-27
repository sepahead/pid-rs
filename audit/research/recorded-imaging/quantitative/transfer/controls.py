"""Small cases whose answers follow by counting, before looking at image values."""
from fractions import Fraction as Q
import itertools
from pathlib import Path
import runpy

import numpy as np


api = runpy.run_path(str(Path(__file__).with_name("measure.py")))
need = api["need"]


def refuse(message, fn, *args):
    try:
        fn(*args)
    except ValueError as exc:
        need(str(exc) == message, "unexpected refusal " + str(exc))
    else:
        raise ValueError("missed refusal " + message)


def tests():
    eye = np.eye(4)
    h = eye.copy()
    h[0, 0] = -1
    h[0, 3], h[1, 3] = 2.5, -.5
    h[2, 1] = 1/4
    src = np.array([[0, 1, 2], [3, 0, 3], [3, 2, 0]])
    pts, counts = api["indices"](src, api["conversion"](h, eye))
    need(pts.tolist() == [[3, 1, 2], [0, 0, 3], [0, 2, 1]], "signed tie or shear")
    # Seven true ties. Exact multiples of the rounding scale can land on
    # the boundary without straddling it. Count all such cases as well.
    need(counts["half_ties"] == 7, "coordinate tie count")
    refuse("singular", api["conversion"], h, np.zeros_like(eye))
    refuse("reference indices", api["indices"], src-3, api["conversion"](eye, h))
    refuse("product overflow", api["indices"], src, [[Q(2**30)]*4]*3)
    refuse("thresholds", api["thresholds"], np.array([]), 4)
    field = np.arange(8, dtype=float).reshape((2, 2, 2))
    field[1, 0, 0], field[1, 1, 0], field[1, 1, 1] = -1, np.nan, np.inf
    xyz = np.array([[-1,0,0], [1,1,1], [1,0,0], [1,1,0], [0,0,0], [0,0,1], [0,0,1]])
    good, numbers, frequencies = api["samples"](field, xyz)
    need(frequencies == [1, 2, 1, 1, 2] and numbers[good].tolist() == [1, 1], "missing samples")
    need(api["samples"](field, xyz+[1,0,0])[2] == [3, 0, 1, 1, 2], "shift")
    groups = api["group_counts"](np.array([3,5,3,6,6,6]), np.array([0,2,1,3,2,3]), 4)
    need(groups == {"unique":3,"repeated":2,"extra":3,"conflicting":2,"minimum_errors":2},
         "repeated sample")
    t, u = np.array([1,1,1,0]), np.array([0,0,0,1])
    v = np.array([True,False,True,True])
    args = (u, t, np.array([0,1,1]), 2, v, np.array([3,5,6]))
    table = [[0,3],[1,0]]
    r = api["combine"](table, *args)
    need(r["missing"] == [[0,1],[0,0]] and r["covered"] == [[[0,0],[1,1]],[[0,1],[0,0]]],
         "three-way counts")
    refuse("original counts", api["combine"], table, t, u, *args[2:])
    need(api["pack"](v) != api["pack"](v[::-1]), "changed mask")
    checks = 0
    z = np.arange(-1, 8)
    for n in range(1, 10):
        for series in itertools.combinations_with_replacement(range(0, 7, 2), n):
            a = np.array(series)
            for k in (2, 4, 8):
                rule = api["thresholds"](a, k)
                expected = [min(k-1, k*sum(int(t < x)+int(t <= x) for t in series)//(2*n))
                            for x in z]
                need(expected == api["assign"](z, rule).tolist(), "fitted labels on new observations")
                checks += 1
    need(checks == 2142, "rank test coverage")
    print("2,142 cut rules including ties, constants and empty classes; nine queries per rule")
    print("coordinate, availability, group, mask, orientation, shift and table controls passed")


if __name__ == "__main__":
    tests()
