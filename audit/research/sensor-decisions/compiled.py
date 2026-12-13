"""Optional comparison with an installed stable pid_core_rs Python extension."""
from math import isclose, log
from pathlib import Path
import runpy

import numpy as np
import pid_core_rs as pid

measures = runpy.run_path(str(Path(__file__).with_name("check.py")))["measures"]


def check(totals, pair):
    values = []
    for hits in pair:
        rows = [(*divmod(i, 3), int(k < hits[i]))
                for i, size in enumerate(totals) for k in range(size)]
        x, y, target = [np.array(column, dtype=np.int64).reshape(-1, 1)
                        for column in zip(*rows)]
        actual = pid.compute_categorical_sxpid2(x, y, target).redundancy.net_nats
        other = pid.compute_categorical_imin_pid2(x, y, target).redundancy_nats
        expected = log(measures(totals, hits)[1])/len(rows)
        print(hits, "MGW", actual, "reference", expected, "I_min", other)
        if not isclose(expected, actual, rel_tol=0, abs_tol=1e-14):
            raise ValueError(hits)
        values.append(other)
        if totals == (17,)*6:
            check_reports(x, y, target, actual)
    if not isclose(*values, rel_tol=0, abs_tol=1e-14):
        raise ValueError("different Williams–Beer results")


def check_reports(x, y, target, signed):
    """Recode the retained number as a categorical source, then check its MI."""
    numerators = np.array([target[(x == row) | (y == column)].sum()
                           for row, column in zip(x, y)], dtype=np.int64)
    if len(set(numerators)) not in (4, 5):
        raise ValueError("unexpected number of reports")
    report = numerators.reshape(-1, 1)
    data = pid.compute_categorical_sxpid2(report, x, target)
    actual = data.mi_s1_t_nats
    expected = {4: 0.16625281341025044, 5: 0.17133224072298592}[len(set(numerators))]
    if not isclose(actual, expected, rel_tol=0, abs_tol=1e-14):
        raise ValueError("information in the retained report")
    print("report MI", actual, "excess loss", actual - signed)


if __name__ == "__main__":
    check((17,)*6, [(9, 8, 1, 16, 1, 10), (16, 1, 1, 9, 8, 10)])
    check((6, 8, 3, 6, 8, 0), [(1, 2, 2, 2, 1, 0), (2, 1, 2, 1, 2, 0)])
