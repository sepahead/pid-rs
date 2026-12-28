"""Draw the command figures from verified records and minimum certificates."""
from hashlib import sha256
import json
from pathlib import Path
import runpy
import sys

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE.parents[1] / "symmetric-response/figures/draw.py"))
Canvas, NAVY, INK, TEAL, WINE, GREY, RULE, GOLD, BRONZE = (
    BASE[k] for k in ("Canvas", "NAVY", "INK", "TEAL", "WINE", "GREY", "RULE", "GOLD", "BRONZE")
)
PALE, SKY, PINK, WHITE = "#F7F3E9", "#E6ECF2", "#F8EDE9", "#FFFFFF"


def need(ok, name):
    if not ok:
        raise ValueError(name)


def data():
    def read(name):
        return json.loads((HERE.parent / (name + ".json")).read_bytes())
    measures = read("observations")
    codes = read("classes")
    values = read("results")
    totals = read("totals")["runs_by_version_and_length"]
    rows = measures["3.10.0-00"]["ticks"][:3]
    need(rows == measures["3.11.0-00"]["ticks"][:3] and
         [r[3:] for r in rows] == codes["steps_1_to_3"], "recorded steps")
    need(all(r[0] == 0 and r[1] == r[4] == r[5] and r[2] * 10 == r[3]
             and r[6] == 50 - r[3] + 10*r[4] for r in rows), "step equation")
    copied = (rows[1][2], rows[0][1], rows[0][1], rows[1][6])
    need(copied == (rows[2][2], rows[2][1], rows[2][1], rows[1][6]) and
         [10 * copied[0], *copied[1:]] == codes["report"], "copied fields")
    levels = []
    for key in ("one", "any", "arbitrary"):
        r = codes[key]
        need(len(r["clique"]) == len(set(r["code_by_command"].values())) == r["symbols"], "minimum")
        levels.append(r["symbols"])
    limited = values["limited"]["codes"]
    broad = values["broad"]["codes"]
    levels.extend([limited["rank31"]["symbols"], broad["reserve"]["symbols"]])
    need(limited["rank31"]["recover"] and not limited["raw5"]["recover"] and
         broad["reserve"]["recover"] and not broad["raw6"]["recover"], "recovery")
    need(totals["3.10.0"] == totals["3.11.0"], "versions")
    scale = [values[q]["distinct_pairs"] for q in ("observed", "limited", "broad")]
    need([totals["3.10.0"][q]["pairs"] for q in ("64", "1")] == scale[:2], "pair counts")
    examples = [measures[f"3.10.0-u{k:02}-v0"]["ticks"][0] for k in (0, 32)]
    actual = [r[-1] for r in examples]
    mapping = sorted({s["ticks"][0][-1] for k, s in measures.items() if k.startswith("3.10.0-u")})
    ranked = [mapping.index(v) % levels[-2] for v in actual]
    bits = (levels[-2]-1).bit_length()
    raw = [v % 2**bits for v in actual]
    need(raw[0] == raw[1] and ranked[0] != ranked[1], "five bits")
    return rows, copied, levels, scale, actual, raw, ranked


def number(q):
    return f"{(q-50)/10:g}".replace("-", "−")


def steps(rows, copied):
    pic = Canvas(274, "DRONE SIMULATION    /    WHAT HAPPENS IF AN OLD VALUE FILLS A GAP?",
                 "Two simulated requests differ. Reusing earlier values can make the four displayed fields identical.")
    pic.text(14, 36, "Three successive steps from the same run", 12, NAVY, bold=True)
    pic.text(14, 49, "Drive cell 0 is silent. East and west both count spikes from drive cell 1.", 8.7)
    cols = (130, 213, 275, 368)
    pic.box(14, 59, 403, 18, NAVY)
    pic.text(22, 71, "Step", 8.4, WHITE, bold=True)
    for x, t in zip(cols, ("Brake spikes", "East count", "West count", "Request (m/s²)"), strict=True):
        pic.text(x, 71, t, 8.2, WHITE, "middle", True)
    for i, row in enumerate(rows):
        y = 77 + 16*i
        pic.box(14, y, 403, 16, PALE if i % 2 == 0 else WHITE)
        pic.text(22, y+11.4, f"{i+1}", 9.4, NAVY, bold=True)
        for x, value in zip(cols, (row[2], row[4], row[5], number(row[-1])), strict=True):
            pic.text(x, y+11.4, value, 9.6, INK, "middle", True)
    pic.text(14, 143, "Two separate tests on copies of these records", 11.7, NAVY, bold=True)
    pic.text(14, 156, "Only the analyst sees the step and the marks “old”. A reader sees four values.", 8.6)
    for k, altered in enumerate(((1, 2), (3,))):
        y = 164 + k*24
        pic.text(18, y+11.9, f"Step {2+k}", 9.2, NAVY, bold=True)
        for j, (x, val) in enumerate(zip(cols, (*copied[:3], number(copied[3])), strict=True)):
            if j in altered:
                pic.box(x-28, y, 56, 17, PINK)
                pic.box(x-28, y+15.4, 56, 1.6, WINE)
                pic.text(x, y+11.8, f"{val}  old", 9.2, WINE, "middle", True)
            else:
                pic.text(x, y+11.8, val, 9.4, INK, "middle", True)
    pic.box(14, 214, 403, 34, SKY)
    pic.box(14, 214, 2.5, 34, TEAL)
    a, b = (number(s[-1]) for s in rows[1:])
    pic.text(23, 227, f"Identical numbers. The correct requests were {a} and {b} m/s².", 9.7, NAVY, bold=True)
    pic.text(23, 240, "Here the east count minus the brake count gives the request in m/s². Keep the step on each field.", 8.05)
    return pic.finish("pid-rs   ·   CREBAIN and NEST 3.10 and 3.11. The tests replace the marked values with those from the preceding step.")


def labels(levels, scale, actual, raw, ranked):
    pic = Canvas(282, "COMMAND RECOVERY    /    HOW MANY DIFFERENT LABELS ARE ENOUGH?",
                 "Minimum extra labels for five finite cases. A wider set of rows needs more labels.")
    pic.text(14, 36, "Replace at most one group. Keep every request recoverable.", 11.4, NAVY, bold=True)
    pic.text(14, 49, "Label only the request. Hide the changed group, the run, the step and the original log.", 8.25)
    for x, t, anchor in ((14,"Allowed clean inputs", "start"),(105,"What can replace a group?", "start"),
                         (307,"Labels", "middle"),(401,"Bits", "middle")):
        pic.text(x, 68, t, 8.25, NAVY, anchor, True)
    pic.box(14, 73, 403, .85, RULE)
    rows = ("Previous step of that run", "Any earlier step of that run", "Any allowed values",
            "Any allowed values", "Any allowed values")
    names = (f"{scale[0]} observed pairs", "", "", f"{scale[1]} circuit pairs", f"{scale[2]} model pairs")
    heights = (88, 105, 122, 145, 168)
    for j, (n, r, name, y) in enumerate(zip(levels, rows, names, heights, strict=True)):
        color = (TEAL,TEAL,TEAL,NAVY,WINE)[j]
        if j >= 3:
            pic.box(14, y-15, 403, .65, RULE)
        if name:
            pic.text(14, y, name, 8.3, color, bold=True)
        pic.text(105, y, r, 8.35)
        width = 123*n/max(levels)
        pic.box(241, y-7.2, width, 8, color)
        pic.text(246+width, y, str(n), 8.85, color, bold=True)
        pic.text(401, y, str((n-1).bit_length()), 9, INK, "middle", True)
    pic.box(14, 178, 403, .85, RULE)
    bits = (levels[-2]-1).bit_length()
    pic.text(14, 195, f"Two circuit requests. Both methods store {bits} bits.", 11, NAVY, bold=True)
    for x, title in zip((60,164,271,374),("Request (m/s²)","Shifted request",f"Last {bits} bits",f"Rank modulo {levels[-2]}"),strict=True):
        pic.text(x, 211, title, 8.1, GREY, "middle", True)
    for i, q in enumerate(actual):
        y = 218+19*i
        for j, (x, value) in enumerate(zip((60,164,271,374), (number(q),q,raw[i],ranked[i]),strict=True)):
            if j >= 2:
                pic.box(x-40,y,80,16,PINK if j == 2 else SKY)
                value = format(value, f"0{bits}b")
            pic.text(x, y+11.5, value, 9.8, (INK,NAVY,WINE,TEAL)[j],"middle",True)
    return pic.finish("pid-rs   ·   The first three minima use ten runs. Rank from zero in order of increasing request. Use the remainder after division.")


def rejection():
    result = json.loads((HERE.parent / "boundary.json").read_bytes())
    summary = json.loads((HERE.parent / "results.json").read_bytes())
    lag = summary["observed"]["codes"]["absent"]["same_run_stale"]
    rows = (("agreement", "Require agreement"),
            ("unequal_or_agreement", "Also use unequal counts"),
            ("limited", "Use the cell model"),
            ("exact_for_this_scheme", "Use these recordings only"))
    columns = (("one", "Previous step"), ("any", "Any earlier step"))
    pic = Canvas(243, "COMMAND RECOVERY    /    WHEN CAN THE READER ANSWER?",
                 "No extra bits. Rejections for two tests on ten recorded runs. Lower bars mean fewer refusals.")
    pic.text(14, 36, "How often must the reader decline to answer?", 11.6, NAVY, bold=True)
    pic.text(14, 50, "Copy one group from the same run. Hide the step. Keep no extra command label.", 8.7)
    pic.text(14, 70, "Rejections", 9.3, NAVY, bold=True)
    pic.text(14, 82, "Scale for all bars", 8.3)
    pic.text(14, 94, "0 to 50% of tests", 8.3)
    for i, (key, caption) in enumerate(columns):
        block = result[key]
        total = block["assignments"]
        refused = block["rejected"]
        need(block["wrong_acceptances"] == dict.fromkeys(refused, 0), "false positive")
        need(total == lag[key]["tried"] and
             refused[rows[-1][0]] == lag[key]["ambiguous"], "lag score")
        need(refused["broad"] == refused["limited"], "support contrast")
        start = 128 + i * 149
        pic.text(start, 70, caption, 9.3, NAVY, bold=True)
        pic.text(start, 82, f"{total:,} assignments", 8.3)
        for k in range(3):
            loc = start + 35*k
            pic.text(loc, 94, f"{25*k}%", 7.3, GREY, "middle")
            pic.box(loc-.3, 98, .6, 82, RULE)
        for j, (name, rule) in enumerate(rows):
            y = 110 + 21*j
            if i == 0:
                pic.text(14, y, rule, 8.75, INK)
            n = refused[name]
            need(0 <= 2*n <= total, "bar exceeds axis")
            color = (WINE, NAVY, TEAL, BRONZE)[j]
            pic.box(start, y-7, 140*n/total, 8, color)
            pic.text(start+80, y, f"{n:,}", 8.6, color, bold=True)
            pic.text(start+140, y, f"{n/total:.1%}", 8.6, INK, "end")
    pic.box(14, 187, 403, .8, RULE)
    gain = result["one"]["rejected"]["agreement"] - result["one"]["rejected"]["limited"]
    pic.text(14, 201, f"The cell model keeps {gain:,} more answers than agreement alone in the previous-step test.",
             8.85, NAVY, bold=True)
    pic.text(14, 214, "Every accepted answer is correct here. These substitutions give no estimate of real fault rates.", 8.3)
    return pic.finish("pid-rs   ·   One test per choice of run, step, earlier step and group. Both NEST releases gave the same rows.")


def drawings():
    r, c, *rest = data()
    return {"wrist-record": steps(r, c), "wrist-labels": labels(*rest),
            "wrist-rejection": rejection()}


if __name__ == "__main__":
    need(sys.argv[1:] in ([], ["--write"]), "use --write to replace all drawings")
    for name, text in drawings().items():
        dest = HERE / (name + ".svg")
        if sys.argv[1:]:
            dest.write_bytes(text.encode())
        need(dest.read_bytes() == text.encode(), "stale figure")
        print(name, sha256(text.encode()).hexdigest())
