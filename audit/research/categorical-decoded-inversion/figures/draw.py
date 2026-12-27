"""Worked pictures. Run reference.py and compare matrices.json before generating."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from itertools import product
from math import log
from pathlib import Path
import runpy
import struct

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE.parents[1] / "symmetric-response/figures/draw.py"))
Canvas, NAVY, INK, TEAL, WINE, GREY, RULE, GOLD, BRONZE = (
    BASE[k] for k in ("Canvas", "NAVY", "INK", "TEAL", "WINE", "GREY", "RULE", "GOLD", "BRONZE")
)
PALE, SKY, PINK, WHITE = "#F7F3E9", "#E6ECF2", "#F8EDE9", "#FFFFFF"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def get_inputs():
    raw = (HERE.parent / "checks/matrices.json").read_bytes()
    need(sha256(raw).hexdigest() == "f644a85655cb6afa514cca9cedff7ffabe69ef7efdbc72e3d0bab017ac24d0fe",
         "matrix and product identity")
    return json.loads(raw)


def edges(n):
    return [(x, y) for x in range(2**n) for y in range(2**n)
            if x != y and x & y == x and (y ^ x).bit_count() == 1]


def rules(n):
    graph = edges(n)
    tables = [t for t in range(2 ** (2**n))
              if all(((t >> x) & 1) <= ((t >> y) & 1) for x, y in graph)]
    return sorted(tables, key=lambda x: (x.bit_count(), x))


def rule_counts(matrices):
    counts = [matrices[str(k)]["monotone_nodes_forward_inverse"] for k in (2, 3, 4)]
    tables = [rules(k) for k in (2, 3, 4)]
    for tbl, (all_count, proper, _, _) in zip(tables, counts, strict=True):
        need(len(tbl) == all_count == proper + 2, "count")
    three = tables[1]
    n = len(three)
    ok = {(i, j) for i, j in product(range(n), repeat=2) if three[i] & three[j] == three[i]}
    need({three[i] | (three[j] << 8) for i, j in ok} == set(tables[2]), "fourth bit")
    constants = {(0, 0), (n - 1, n - 1)}
    outer = {(i, j) for i, j in ok if i == 0 or j == n - 1}
    core = ok - outer
    need(constants <= outer and len(core) == counts[1][2] and
         len(outer) == n + n - 1 and len(ok) == counts[2][0], "slices")
    cols = ("Inputs", "All tables", "Monotone", "PID rules")
    pic = Canvas(257, "COUNTING RULES    /    WHAT THE FOURTH SOURCE CHANGES",
                 f"Exactly {len(ok)} pairs of three-source truth tables define a monotone rule on four inputs. "
                 f"Exclude the two constant answers. The report with {counts[1][1]*6} entries concerns three sources.")
    pic.text(14, 35, "The fourth source either differs from the query or matches it.", 9.5, NAVY, bold=True)
    pic.text(14, 48, "Choose one rule for each case. Every pattern accepted without a fourth match must still pass with it.", 7.7)
    pic.text(24, 66, "Column   /   Fourth matches", 7.6, NAVY, bold=True)
    pic.text(14, 147, "Row   /   Fourth differs", 7.6, NAVY, anchor="middle", bold=True,
             extra=' transform="rotate(-90 14 147)"')
    x0, y0, step = 32, 75, 7.0
    for i, j in product(range(n), repeat=2):
        x, y = x0 + j * step, y0 + i * step
        p = (i, j)
        color = TEAL if p in core else GOLD if p in outer else SKY
        pic.box(x, y, step - .65, step - .65, color)
        if p in constants:
            pic.box(x, y, step - .65, step - .65, WINE)
            pic.lines.append(f'    <path d="M{x+1.3},{y+1.3}l3.75,3.75m0,-3.75l-3.75,3.75" '
                             'stroke="#FFFFFF" stroke-width="1.15"/>')
    for k in (1, 5, 10, 15, n):
        pic.text(x0 - 4, y0 + (k - .24) * step, k, 6.9, GREY, "end")
        pic.text(x0 + (k - .55) * step, y0 + n * step + 9, k, 6.9, GREY, "middle")
    pic.box(182, 59, .7, 167, RULE)
    for x, name in zip((192, 283, 354, 416), cols, strict=True):
        pic.text(x, 66, name, 7.2, GREY, "start" if name == cols[0] else "end", True)
    for row, (s, (monotone, proper, _, _)) in enumerate(zip((2, 3, 4), counts, strict=True)):
        y = 81 + row * 14
        pic.box(190, y - 10, 228, 13, PALE if row == 1 else SKY)
        for x, value in zip((204, 283, 354, 416), (s, 2 ** (2**s), monotone, proper), strict=True):
            pic.text(x, y, f"{value:,}", 8.5, TEAL if x == 416 else NAVY, "end", x == 416)
    pic.text(192, 130, f"Read the {n} by {n} grid", 8.6, NAVY, bold=True)
    for line, (color, count, text) in enumerate((
        (TEAL, len(core), "pairs with both rules nonconstant"),
        (GOLD, len(outer - constants), "further rules in the top row or last column"),
        (WINE, len(constants), "crosses for the excluded constant answers"),
        (SKY, n * n - len(ok), "pairs that can reject an added match"),
    )):
        y = 144 + line * 12
        pic.box(192, y - 6, 6.3, 6.3, color)
        pic.text(222, y, count, 7.8, NAVY, "end", True)
        pic.text(230, y, text, 7.45, INK)
    pic.box(190, 191, 228, 35, PALE)
    nodes = counts[1][1]
    pic.text(196, 203, "A three-source report counts entries", 8.0, BRONZE, bold=True)
    pic.text(196, 218, f"{nodes} rules  ×  3 components  ×  2 stages  =  {nodes * 6}", 8.8, NAVY, bold=True)
    return pic.finish("pid-rs   ·   Each axis lists rules by increasing number of accepted patterns, then by the binary truth table. Both start at 1.")


def name(groups):
    text = ["+".join(str(i + 1) for i in range(3) if mask & (1 << i)) for mask in groups]
    return " or ".join(text)


def worked(data):
    item = data["examples"]["revealing"]
    matrix = data["matrices"]["3"]
    groups = matrix["groups"]
    a, b = ([Fraction(v[2]) for v in item[k]] for k in ("cumulative", "atom"))
    rows = item["rows"]
    n = sum(rows.values())
    need(rows == {"0000": 2, "0101": 1}, "example")
    selected = {i for i, g in enumerate(groups) if all(mask & 2 for mask in g)}
    contributor = groups.index([2])
    source = Fraction(1)
    for count in rows.values():
        source *= Fraction(n, count) ** count
    need({i for i, val in enumerate(a) if val != 1} == selected and
         all(a[i] == source for i in selected), "cumulative values")
    need({i for i, val in enumerate(b) if val != 1} == {contributor} and
         b[contributor] == source, "only atom")
    levels = {i: (set(matrix["forward"][i]) & selected) - {i} for i in selected}
    covers = {(i, j) for i in levels for j in levels[i]
              if not any(j in levels[k] for k in levels[i])}
    names = ([7], [3], [6], [3, 6], [2])
    order = [groups.index(g) for g in names]
    need(set(order) == selected and len(covers) == 5, "five nodes and covers")
    positions = dict(zip(order, [(92, 82), (50, 119), (134, 119), (92, 157), (92, 195)], strict=True))
    pic = Canvas(256, "ONE TARGET    /    WHICH MATCH ACTUALLY ADDS INFORMATION?",
                 f"The same {len(selected)} rules reveal the middle source on this file. "
                 f"After subtraction only the middle source by itself retains the mean of {log(source)/n:.4f} nats.")
    pic.text(14, 35, "Several rules select the same records. Only one contributes a new part.", 9.5, NAVY, bold=True)
    example = "    ".join(f"{r[:3]}  with target {r[3]}  ({v} " + ("copies)" if v != 1 else "copy)")
                          for r, v in rows.items())
    pic.text(14, 49, example + "     A plus sign means both sources must match.", 7.6)
    pic.text(92, 65, "Fewer patterns above", 7.45, GREY, "middle", True)
    for i, j in sorted(covers):
        ax, ay = positions[i]
        bx, by = positions[j]
        need(ay < by, "order")
        pic.lines.append(f'    <path d="M{ax},{ay}L{bx},{by}" stroke="{NAVY}" stroke-width="1.15"/>')
    for i in order:
        x, y = positions[i]
        w = 72 if len(groups[i]) > 1 else 45
        pic.box(x - w/2, y - 9, w, 18, TEAL if i == contributor else SKY)
        pic.text(x, y + 3, name(groups[i]), 8.6, WHITE if i == contributor else NAVY, "middle", True)
    pic.box(180, 59, .7, 149, RULE)
    pic.text(191, 67, "Signed products", 8.4, NAVY, bold=True)
    for x, text in zip((191, 349, 410), ("Match rule", "Cumulative", "Atom"), strict=True):
        pic.text(x, 83, text, 7.4, GREY, "start" if x == 191 else "end", True)
    for k, i in enumerate(order):
        y = 99 + k * 17
        pic.box(190, y - 11, 227, 16, TEAL if i == contributor else SKY if k % 2 == 0 else PALE)
        for x, val in zip((195, 349, 410), (name(groups[i]), a[i], b[i]), strict=True):
            pic.text(x, y, val, 8.5, WHITE if i == contributor else NAVY, "start" if x == 195 else "end", True)
    other = len(groups) - len(selected)
    pic.text(191, 187, f"Product {source} gives ln({source}) / {n} = {log(source)/n:.4f} nats after rounding.", 7.35, INK)
    pic.text(191, 201, f"Product 1 gives zero. Both products are 1 for the other {other} rules.", 7.35, INK)
    pic.box(14, 214, 403, 17, PALE)
    pic.text(20, 225.5, "Start at source 2. At each higher rule divide by every lower atom product once, including indirect ones.",
             7.5, NAVY, bold=True)
    return pic.finish("pid-rs   ·   Categorical shared exclusions. Five of 18 rules shown. The lines show immediate steps between these five rules.")


def cutoff():
    def read(name, tag):
        raw = (HERE.parent / "checks" / name).read_bytes()
        need(sha256(raw).hexdigest() == tag, name)
        return json.loads(raw)

    trace = read("residue.json", "962bf09811850355983fd917f52b436ad7eee5f67522589d110bf5d2f74b446a")
    large = read("small.json", "961e041599a5c3db36f8ae28e0f5095162d0035b41dbae6895374687e903f4fc")["examples"][-1]
    a, b, d = struct.unpack(">ddd", bytes.fromhex(trace["bits"]))
    need(d == a - b < 0 and trace["rule"] == [6] and len(set(trace["columns"][3])) == 1, "observed zero")
    factor = Fraction(large["signed_atom"])
    need(factor == Fraction(9, 16) and large["n"] == 3*(large["m"]+1), "negative")
    # Use positive bar lengths for absolute values. Both signed values are negative.
    scale = 10**18
    zero = abs(d)*scale
    true = -log(factor)*scale/large["n"]
    need(0 < true < 3 < zero < 45, "ordered magnitudes")
    pic = Canvas(160, "EXACT SIGN    /    WHY ONE FIXED CUTOFF CAN FAIL",
                 "Two categorical tables. Absolute sizes of negative mean atoms. The rounding "
                 "error at zero is larger than a real signal on a different table.")
    pic.text(14, 34, "Absolute size of a signed mean atom", 10.1, NAVY, bold=True)
    pic.text(415, 34, "One unit is 10 to the power −18 nats.", 8, GREY, "end")
    x0, delta = 162, 5.2
    for j in range(0, 41, 10):
        x = x0 + j*delta
        pic.box(x, 54, .7, 63, RULE if j else NAVY)
        pic.text(x, 50, str(j), 7.7, NAVY, "middle")
    for n, (heading, detail, value, color) in enumerate((
        ("A   Computed error at zero", "Three rows. Constant target.", zero, WINE),
        ("B   Exact negative mean", "Five rows. Two target labels.", true, TEAL)
    )):
        y = 67 + n*34
        pic.text(14, y, heading, 8.8, color, bold=True)
        pic.text(14, y+10, detail, 7.45)
        pic.box(x0, y-5.5, delta*value, 11, color)
        pic.text(x0 + delta*value + 5, y+3, f"{value:.2f}", 8.7, color, bold=True)
    pic.box(14, 121, 403, 16, PALE)
    pic.text(19, 132, "A cutoff large enough to remove A would also erase B, even if B were computed exactly.", 8.3, NAVY, bold=True)
    return pic.finish("pid-rs   ·   A uses the Rust result for 2 AND 3. B uses the analytic value for 2 OR 3. Both magnitudes are rounded for display.")


def figures():
    data = get_inputs()
    return {"count-rules": rule_counts(data["matrices"]), "middle-source": worked(data),
            "small-sign": cutoff()}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    for name, figure in figures().items():
        target = HERE / (name + ".svg")
        if args.write:
            target.write_bytes(figure.encode())
        need(target.read_bytes() == figure.encode(), "stale " + name)
        print(name, sha256(figure.encode()).hexdigest())
