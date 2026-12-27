"""Boundary cases for the face-task extraction. No recordings are required."""

from fractions import Fraction as F
from pathlib import Path
import runpy
from tempfile import TemporaryDirectory
import numpy as np


HERE = Path(__file__).resolve().parent
T = runpy.run_path(str(HERE / "triggers.py"))
X = runpy.run_path(str(HERE / "extract.py"))
B = runpy.run_path(str(HERE / "fetch.py"))
need, align = T["need"], T["align"]


def check():
    failures = []

    def reject(reason, call, *args):
        try:
            call(*args)
        except ValueError as ex:
            if str(ex) != reason:
                raise
            failures.append(reason)
        else:
            raise ValueError(f"accepted {reason}")

    def pulse(i=400, n=900, j=3800, m=900):
        word = np.zeros(7000)
        word[i : i + n] = 17
        word[j : j + m] = 13
        return word

    trials = [(437, 17), (3837, 13)]
    correct = [(400, 17), (3800, 13)]
    word = pulse()
    word[399], word[1300] = 16, 1
    word[400] += 256
    word[4300] += 4096
    want = dict(
        onset_overlap=1,
        sample_overlap=2,
        edges=[[399, 16, 17, "leading"], [1300, 1, 17, "trailing"]],
        plateau=[900, 900],
        spacing=[3400, 3400],
    )
    need(align(word, trials) == (correct, want), "accepted pulse")
    plain = pulse(n=825, j=3150, m=1210)
    _, qc = align(plain, [(437, 17), (3187, 13)])
    need(
        qc
        == dict(
            onset_overlap=0,
            sample_overlap=0,
            edges=[],
            plateau=[825, 1210],
            spacing=[2750, 2750],
        ),
        "accepted boundary",
    )
    for bad in (word[:0], word.reshape((2, -1))):
        reject("trigger shape", align, bad, trials)
    for reason, offset, value in [
        ("digital values", 1, -1),
        ("digital values", 2, 0.1),
        ("digital values", 3, 65536),
        ("digital values", 4, np.nan),
        ("digital values", 5, np.inf),
        ("unrecognised high bits", 6, 512),
        ("non-subset edge", 399, 2),
        ("non-subset edge", 1300, 18),
        ("interior change", 398, 16),
        ("interior change", 889, 1),
        ("clipped pulse", 0, 17),
        ("clipped pulse", -1, 13),
        ("short pulse", 2100, 7),
        ("unknown pulse", 850, 10),
    ]:
        other = word.copy()
        other[offset] = value
        reject(reason, align, other, trials)
    for n in (824, 1211):
        reject("duration", align, pulse(n=n), trials)
    reject("gap", align, pulse(j=3149), [(437, 17), (3186, 13)])
    reject("trigger bounds", align, pulse(i=330), [(367, 17), (3837, 13)])
    for changed in (
        [(436, 17), (3837, 13)],
        [(438, 17), (3837, 13)],
        trials[::-1],
        [(437, 18), (3837, 13)],
    ):
        reject("stimulus alignment", align, word, changed)
    reject("stimulus count", align, word, trials[:1])
    reject("stimulus count", align, np.zeros(5), [])
    with TemporaryDirectory() as temp:
        path = Path(temp) / "table.tsv"
        source = (
            "trial_type\tvalue\tsample\tonset\tstim_file\n"
            "IniSF\t17\t440\t0.4\tA.bmp\n"
            "btnL\t256\t550\t0.5\tn/a\n"
            "IniUF\t13\t3850\t3.5\tB.bmp\n"
        )
        path.write_text(source)
        need(
            T["events"](path, "meg")
            == (
                [
                    (440, 17, "IniSF", "A.bmp", F(2, 5)),
                    (3850, 13, "IniUF", "B.bmp", F(7, 2)),
                ],
                {"btnL": 1},
            ),
            "events",
        )
        for before, after, reason in [
            ("0.4", "0.401", "onset precision"),
            ("btnL", "btnR", "button code"),
            ("IniSF", "IniFF", "stimulus code"),
            ("IniUF", "Unknown", "unknown event"),
            ("A.bmp", "n/a", "image identifier"),
            ("3850\t3.5", "110\t0.1", "stimulus order"),
        ]:
            path.write_text(source.replace(before, after))
            reject(reason, T["events"], path, "meg")
    files = list(B["paths"]())
    need([s[66:-1] for s in B["manifest"]()] == files, "manifest order")
    rows = [{"type": "blob", "path": p, "sha": "0" * 40} for p in files]
    info = dict(sha=B["REV"], truncated=False, tree=rows)
    need(list(B["index"](info)) == files, "file selection")
    reject("source tree", B["index"], dict(info, truncated=True))
    reject("source tree", B["index"], dict(info, sha="old"))
    reject("duplicate source path", B["index"], dict(info, tree=rows + [rows[0]]))
    # For 7 s the target is 13 s. The two nearest volumes start at 12 and 14.
    for t, k in [(F(6999, 1000), 6), (F(7), 6), (F(7001, 1000), 7)]:
        need(X["volumes"](t) == (k, 3, 2, -1), "response, baseline and exclusion")
    comparisons = 0
    for a in range(13):
        for b in range(13):
            for i in range(25):
                q = F(i, 2)
                for root in (False, True):
                    v, left, right = (q * q, a * a, b * b) if root else (q, a, b)
                    need(
                        X["signed"](v, left, right, root) == (i > a + b) - (i < a + b),
                        "radical comparison",
                    )
                    comparisons += 1
    reject("squared input", X["signed"], -1, 0, 1, True)
    reject("squared input", X["signed"], 1, 2, -1, True)
    arr = np.zeros((2, 198))
    arr[0, :88] = 2
    arr[1, 88:] = -4
    need(X["square_rms"](arr) == (F(1), 1.0), "mean subtraction")
    need(X["square_rms"](arr + 7) == (F(1), 1.0), "constant offset")
    reject("response shape", X["square_rms"], arr[:, :197])
    reject("response shape", X["square_rms"], arr.astype(np.float32))
    arr[1, 3] = 2.0**-257
    reject("response precision", X["square_rms"], arr)

    # Training gives the middle two values 1 and 3. Evaluation values must
    # not change the threshold. Both channels tie on the second evaluation trial.
    def trial(j, value):
        x = (F(value**2), float(value))
        fields = [[x, x], [x, x]]
        return (j, "IniSF" if j % 2 else "IniUF", f"{j}.bmp", fields, fields)

    rows = [trial(j, v) for j, v in enumerate([0, 1, 3, 4, 99, 2], 1)]
    table, labels = X["study"](rows, "e", "r", False)
    need(
        labels == [(0, 0, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1), (1, 1, 0), (0, 0, 1)]
        and table["test_ties"] == [1, 1]
        and table["thresholds"] == [2, 2],
        "fit split",
    )
    reject("split roster", X["study"], rows[:-1], "e", "r", False)
    reject("split", X["study"], rows[::-1], "e", "r", False)
    need(len(failures) == 42 and comparisons == 8450, "case count")
    print(
        "face-task", len(failures), "rejections", comparisons, "threshold comparisons"
    )


def history(root):
    """Repeat the old transition test on the first nine runs and compare all thirty."""
    import json
    import mne

    current = json.loads((HERE / "triggers.json").read_bytes())
    summary = []
    for person in range(1, 6):
        for run in range(1, 7):
            key = f"{person}{run}"

            def item(suffix):
                return T["path"](root, person, run, "meg", suffix)

            trials, _ = T["events"](item("events.tsv"), "meg")
            raw = mne.io.read_raw_fif(item("meg.fif"), preload=False, verbose="ERROR")
            try:
                _, trigger = T["channels"](raw, item("channels.tsv"))
                samples = raw.get_data(picks=[trigger])[0]
            finally:
                raw.close()
            trans, qc = align(samples, trials)
            need(all(current[key][k] == v for k, v in qc.items()), "retained timing")
            byte = samples.astype(np.int64) & 255
            changed = np.flatnonzero((byte != np.r_[0, byte[:-1]]) & (byte != 0))
            old = [(int(t), int(byte[t])) for t in changed]
            extra = sorted(set(old) - set(trans))
            need(
                extra == [(t, c) for t, c, _, _ in qc["edges"]]
                and len(old) == len(extra) + len(trans),
                "transition difference",
            )
            if extra:
                status = (
                    "extra trigger"
                    if any(c not in T["CODES"].values() for t, c in extra)
                    else "stimulus count"
                )
                summary.append((key, status, extra))
    observed = [r for r in summary if int(r[0]) <= 23]
    need(
        observed
        == [
            ("22", "extra trigger", [(181830, 16), (483000, 2)]),
            ("23", "stimulus count", [(490011, 5)]),
        ],
        "earlier failure",
    )
    need(len(current) == 30 and sum(len(r[-1]) for r in summary) == 15, "all runs")
    print("earlier rule", len(summary), "of 30 runs rejected", summary)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--history", type=Path, help="read timing from the verified release mirror"
    )
    args = parser.parse_args()
    check()
    if args.history:
        history(args.history)
