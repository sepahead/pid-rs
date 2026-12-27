"""Fixed cases, three kinds of error and the recorded wrist table."""
from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
BASE = runpy.run_path(str(HERE.parents[1] / "symmetric-response/figures/draw.py"))
Canvas, NAVY, INK, TEAL, WINE, GREY, RULE, GOLD, BRONZE = (
    BASE[k] for k in ("Canvas", "NAVY", "INK", "TEAL", "WINE", "GREY", "RULE", "GOLD", "BRONZE")
)
PALE, SKY, PINK, WHITE = "#F7F3E9", "#E6ECF2", "#F8EDE9", "#FFFFFF"


def need(ok, what):
    if not ok:
        raise ValueError(what)


def record():
    raw = (HERE.parent / "robot/counts.json").read_bytes()
    need(sha256(raw).hexdigest() == "7519ab28fa5b9a6aa2903056e121bc8c210bf16c3a2b668dbf27a1747e7f96e0",
         "robot counts")
    return json.loads(raw)


def dot(pic, x, y, radius, color):
    pic.lines.append(f'    <circle cx="{x}" cy="{y}" r="{radius}" fill="{color}"/>')


def translation(item):
    # Assign in order of occurrence. Extend the smaller side with spare labels.
    x, y = item["x"], item["y"]
    labels = list(dict.fromkeys(x))
    codes = list(dict.fromkeys(y))
    choices = permutations(labels + [None] * max(0, len(codes) - len(labels)), len(codes))
    mappings = [dict(zip(codes, opt, strict=True)) for opt in choices]
    def misses(m):
        return [s != m[t] for s, t in zip(x, y, strict=True)]
    best = min(mappings, key=lambda m: sum(misses(m)))
    need(sum(misses(best)) == item["errors"], "example optimum")
    return best, misses(best)


def rename(rows):
    pic = Canvas(243, "ONE DICTIONARY    /    WHAT CAN A CHANGE OF NAMES FIX?",
                 "Cases stay in order. A merge loses an original label. A split needs two names for one original. "
                 "Both cost one case under the one-to-one rule. Only the merge prevents a free lookup of the original.")
    pic.text(14, 35, "Keep each case in its column. Give each label at most one partner.", 9.5, NAVY, bold=True)
    pic.text(14, 48, "The upper row gives the original labels. The lower row gives the recorded labels. A cross marks an error.", 7.7)
    for k, item in enumerate(rows[:3]):
        start = 14 + 137 * k
        if k:
            pic.box(start - 4.5, 58, .7, 126, RULE)
        title = ("Same groups", "Two groups merge", "One group splits")[k]
        pic.text(start, 65, title, 8.6, NAVY, bold=True)
        assignment, bad = translation(item)
        for i, (x, y) in enumerate(zip(item["x"], item["y"], strict=True)):
            cx = start + 15.5 + 32 * i
            for line, word, label, top in ((0, item["x"], x, 72), (1, item["y"], y, 108)):
                # One uninterrupted band for adjacent occurrences of one name.
                left = i > 0 and word[i - 1] == label
                right = i < len(word) - 1 and word[i + 1] == label
                pic.box(cx - (16 if left else 14.5), top, 29 + 1.5 * (left + right), 15,
                        NAVY if line == 0 else TEAL)
                pic.text(cx, top + 10.7, label, 9.4, WHITE, "middle", True)
            if bad[i]:
                pic.lines.append(f'    <path d="M{cx-3},94.5l6,6m0,-6l-6,6" stroke="{WINE}" stroke-width="1.7"/>')
            else:
                pic.box(cx - .55, 87, 1.1, 21, GREY)
                dot(pic, cx, 97.5, 1.85, BRONZE)
        mapping = "     ".join(f"{n} to {s}" for n, s in assignment.items() if s is not None)
        pic.text(start + 63.5, 136, mapping, 7.2, GREY, "middle", True)
        for j, (role, key) in enumerate((("One to one", "errors"), ("Read original from code", "y_to_x"),
                                         ("Read code from original", "x_to_y"))):
            value = item[key]
            y = 152 + 13 * j
            pic.text(start, y, role, 7.2, NAVY if not j else INK, bold=not j)
            pic.text(start + 126, y, f"{value} of {len(item['x'])}", 7.7, WINE if value else TEAL, "end", True)
    pic.box(14, 189, 403, 29, PALE)
    rotation, unrelated = rows[3:]
    need(rotation["x"] == unrelated["x"] and rotation["errors"] == unrelated["errors"] == 0 and
         rotation["literal_errors"] == unrelated["literal_errors"] == len(rotation["x"]), "identity")
    pic.text(20, 200, f"Original  {rotation['x']}       Rotated  {rotation['y']}       All new  {unrelated['y']}",
             8.1, NAVY, bold=True)
    pic.text(20, 212, f"Both changes give {rotation['errors']} errors after renaming and {rotation['literal_errors']} errors if the names must stay fixed.", 7.65)
    return pic.finish("pid-rs   ·   Constructed cases. All counts are errors out of four. The last two rules in each panel allow repeated answers.")


def robot(data):
    v = data["ordered"]
    t = v["counts"]
    n = sum(v["rows"])
    need(v == data["exchanged"] and data["labels"] ==
         [["normal", "front_col", "back_col", "right_col", "left_col"], ["ok", "slightly_moved", "moved", "lost"]],
         "trace join and order")
    scores = {p: sum(t[i][j] for j, i in enumerate(p)) for p in permutations(range(len(t)), len(t[0]))}
    top = max(scores.values())
    opt = [p for p, hits in scores.items() if hits == top]
    need(len(opt) == 1 and list(opt[0]) == v["optimal_rows_by_column"][0] and top == n - v["errors"], "optimum")
    pairing = opt[0]
    single = [max(r) for r in t]
    paired = [r[pairing.index(i)] if i in pairing else 0 for i, r in enumerate(t)]
    kept = sum(single)
    delta = [a - b for a, b in zip(single, paired, strict=True)]
    need(kept + v["row_to_column_errors"] == n and sum(paired) == top, "rows kept")
    pic = Canvas(255, f"ROBOT WRIST    /    TWO DESCRIPTIONS OF THE SAME {n} TRANSFERS",
                 "Rows describe the transfer. Columns describe the part position. A best one-to-one matching "
                 f"keeps {top}. Letting several event types predict the same position keeps {kept}.")
    pic.text(14, 35, "Why a one-to-one rule gives up correct answers", 10.0, NAVY, bold=True)
    pic.text(14, 48, "One dot per recorded transfer. Dark cells give the best pairing. Each row and column can use at most one.", 7.6)
    pic.text(14, 64, "Event", 7.5, GREY, bold=True)
    cell = 48
    origin = 81
    for i, label in enumerate(("OK", "Slight move", "Moved", "Lost")):
        pic.text(origin + cell * (i + .5), 64, label, 7.5, GREY, "middle", True)
    pic.box(284, 54, .7, 144, RULE)
    for x, name in ((310, "Paired"), (351, "Free"), (395, "Extra")):
        pic.text(x, 64, name, 7.5, GREY, "middle", True)
    for i, (name, row) in enumerate(zip(("Normal", "Front", "Back", "Right", "Left"), t, strict=True)):
        y = 70 + 21 * i
        pic.text(14, y + 12.5, name, 8.3, NAVY, bold=True)
        pic.text(74, y + 12.5, v["rows"][i], 7.3, GREY, "end")
        for j, count in enumerate(row):
            x = origin + j * cell
            selected = pairing[j] == i
            pic.box(x, y, cell - 1.6, 19.5, TEAL if selected else PALE if count else "#F1F4F7")
            if count:
                color = WHITE if selected else NAVY
                pic.text(x + 4, y + 13, count, 8.8, color, bold=True)
                need(count <= 20, "dot budget")
                for a in range(count):
                    dot(pic, x + 20 + 5.2 * (a % 5), y + 3.5 + 4.15 * (a // 5), 1.45, color)
            else:
                pic.text(x + 4, y + 13, count, 7.6, GREY)
        for x, num, color in ((310, paired[i], TEAL), (351, single[i], NAVY), (395, delta[i], WINE)):
            if x == 395 and num:
                pic.box(x - 14, y, 28, 19.5, PINK)
            pic.text(x, y + 13, num, 9.0, color if num or x != 395 else GREY, "middle", True)
    pic.box(14, 178, 403, .8, RULE)
    pic.text(14, 191, "Total", 8.2, NAVY, bold=True)
    pic.text(74, 191, n, 8.1, NAVY, "end", True)
    for x, v0 in enumerate(v["columns"]):
        pic.text(origin + cell * (x + .5), 191, v0, 8.4, NAVY, "middle", True)
    for x, value, color in ((310, top, TEAL), (351, kept, NAVY), (395, sum(delta), WINE)):
        pic.text(x, 191, value, 9.1, color, "middle", True)
    pic.text(14, 209, f"Paired   {top} correct", 8.3, TEAL, bold=True)
    pic.text(135, 209, f"Free   {kept} correct", 8.3, NAVY, bold=True)
    pic.text(257, 209, f"Extra   {delta[1]} front + {delta[3]} right = {sum(delta)}", 8.3, WINE, bold=True)
    pic.text(14, 223, "A free rule uses the largest count in each row. It can select Moved for several event types.", 7.6)
    return pic.finish("pid-rs   ·   Robot Execution Failures, LP2 and LP3. The four directions are collisions. These counts describe the recorded cases.")
