"""Preserve clean positive cases and reject changed histories and claims."""
from copy import deepcopy
from fractions import Fraction
import json
from pathlib import Path
import runpy
import tempfile

HERE = Path(__file__).resolve().parent
study = runpy.run_path(str(HERE / "worlds.py"))
lib, dst, sw, need = (study[k] for k in ("lib", "dst", "sw", "need"))
FLAGS = lib["FLAGS"]
BUILD = lib["BUILDS"][0]


def verify_totals(record):
    # A hand-sized set of necessary fields, event times and lower bounds.
    for build in lib["BUILDS"]:
        result = record["builds"][build]
        out = result["destinations"]["part"]
        need([out[k]["queries"] for k in ("wrist", "elbow", "lift", "all")] ==
             [1280, 1280, 640, 3200], "projection total")
        for part, wrong, east in [("wrist", 640, 64), ("elbow", 640, 640), ("lift", 0, 0)]:
            row = out[part]
            need(row["conflict_keys"] == row["errors"] == wrong and
                 row["declines"] == wrong*2 and row["east_errors"] == east and
                 row["west_errors"] == wrong-east, "lookup count")
        need(out["wrist"]["first"] == dict(run="00", tick=1, east=0, west=2000),
             "first request")
        er = result["returns"]
        for source, on, off in (("east", 114, 112), ("west", 79, 79)):
            for flag, steps in [("1", on), ("0", off)]:
                q = er[source+"-other-"+flag]
                need(q["matched_steps"] == 640 and q["totals"]["other_request"] == steps
                     and q["other_mean_steps"] == [steps, 10], "effect size")
        st = result["switches"]
        need(len(st["prefixes"]) == 64 and
             all(r["atom_products"][-1] == [1, 1] for r in st["prefixes"]), "nonzero factor")
        end = st["prefixes"][-1]
        need(end["counts"] == [[28, 12, 20], [26, 14, 24], [30, 10, 16]], "guessing cost")
        need(end["atom_products"] == [[2**44, 1], [2**8, 1], [2**4, 1], [1, 1]],
             "cumulative product")
        rule = st["choices"]
        need(rule["losses"] == [[10, 16, 128], [12, 20, 384], [14, 24, 384], [16, 28, 128]]
             and len(rule["preserves_all"]) == 16 and rule["preserves_all"][0] == "EEEWEEEWEE",
             "policy")
        choices = st["subsets"]
        need(len(choices) == len({tuple(q["selected"]) for q in choices}) == 32, "field coverage")
        for row in choices:
            fields = set(row["selected"])
            need((not row["missed"]) == ({1, 8} <= fields), "final subset")
            need((not row["delayed"] and not row["missed"]) ==
                 ({1, 3, 8} <= fields), "timely subset")
        pair, = [r for r in choices if r["selected"] == [1, 8]]
        need(pair["delayed"] == [
            ["04", "11", "10", 17, 19], ["04", "11", "00", 17, 19],
            ["04", "01", "10", 17, 19], ["04", "01", "00", 17, 19],
            ["07", "11", "10", 15, 16], ["07", "01", "00", 15, 16]], "delay")
        need(st["by_input"]["04"]["first_differences"][-1] == [49, 54, 49], "late pair")


def replace(obj, path, value):
    for k in path[:-1]:
        obj = obj[k]
    k = path[-1]
    need(obj[k] != value or type(obj[k]) is not type(value), "inert change")
    obj[k] = value


def rejects(call, reason):
    try:
        call()
    except ValueError as exc:
        need(str(exc) == reason, f"unexpected diagnostic: {exc}")
    else:
        raise ValueError(f"unrejected: {reason}")


def test_histories():
    data = lib["load"](seals=study["SEALS"])
    refs = json.loads((HERE/"observations.json").read_bytes())
    inputs = lib["design"]()
    base = data[BUILD]
    e0 = base["00"]["11"]
    test = []
    step = ["rows", 0]
    for path, value, reason in [
        (["plan"], base["00"]["01"]["plan"], "route identity"),
        (step+[0], 0, "step"),
        (step+[1, 1], 4, "spikes per cell"),
        (step+[2, 0], 2000, "named command"),
        (step+[2, 2], 10, "unused axis"),
        (step+[2, 3], 2500, "named command"),
        (step+[2, 4], 300, "named command"),
        (step+[2, 8], 1, "named command"),
        (step+[3, 1], 1, "current adjustment"),
        (["rows", 3, 4, 0], 0, "current adjustment"),
        (["rows", 4, 3, 0], 0, "current adjustment"),
        (["rows"], e0["rows"][:-1], "step total"),
        (["spike_steps", 0], [1], "silent cell"),
        (["spike_steps", 1, 0], 0, "spike time"),
        (["spike_steps", 1, 1], 40, "spacing"),
        (["spike_steps", 1, 0], 39, "earlier events"),
    ]:
        entry = deepcopy(e0)
        replace(entry, path, value)
        rejects(lambda: lib["validate"](entry, "11", inputs["00"], refs[BUILD+"-00"]), reason)
        test.append(reason)

    # Move a real end-of-window spike after the cutoff in a return-disabled case.
    # Require the spacing guard still to hold so it is the count comparison that fails.
    found = False
    for label, src in base.items():
        trial = deepcopy(src["00"])
        for train in trial["spike_steps"]:
            for i, t in enumerate(train):
                if t % 200 == 190 and t < 12790 and (i+1 == len(train) or train[i+1]-t > 40):
                    train[i] += 1
                    found = True
                    break
            if found:
                break
        if found:
            break
    need(found, "no boundary case")
    rejects(lambda: lib["validate"](trial, "00", inputs[label], None), "spikes per cell")
    test.append("boundary")

    # The final output of the first over-limit contribution can be inside the range.
    plan = lib["plan"](inputs["00"], "11")
    altered = deepcopy(plan)
    altered["routes"][0], altered["routes"][3] = altered["routes"][3], altered["routes"][0]
    counts = [0, 4, 4, 3, 0]
    need(lib["commands"](plan, counts)[0] == -1000 and
         lib["commands"](altered, counts)[0] == -3000, "ordered limit control")
    need(dst["choose"]([2000, 0]) == dst["choose"]([0, 2000]) == 0, "tie control")
    need([lib["correction"](v) for v in (0.025, -0.075, 7, -7)] == [0, 2, -100, 100],
         "adjustment limits and ties")
    bad = deepcopy(plan)
    bad["worlds"][0]["parts"][1]["name"] = "wrist"
    rejects(lambda: lib["slots"](bad), "duplicate destination")
    bad = deepcopy(plan)
    bad["worlds"][1]["parts"][1]["axis"] = "x"
    rejects(lambda: lib["slots"](bad), "duplicate destination")
    need(sw["local"]("0101", "0011", 0)[1][-1] == Fraction(4, 3), "strict control")
    need(sw["local"]("0012", "0122", 0)[1][-1] == 1, "nested control")

    # A missing run, reordered run or re-encoded object must not acquire credit.
    with tempfile.TemporaryDirectory() as work:
        root = Path(work)
        path = root/f"returns-{BUILD}.json"
        copy = json.loads((HERE/path.name).read_bytes())
        key = BUILD+"-00-00"
        item = copy.pop(key)
        path.write_text(lib["encode"](copy)+"\n")
        rejects(lambda: lib["load"](root), "build, schedule and switch order")
        copy[key] = item
        path.write_text(json.dumps(copy, separators=(",", ":"))+"\n")
        rejects(lambda: lib["load"](root), "not the complete canonical input")
        path.write_text(lib["encode"](copy)+"\n")
        raw = path.read_bytes()
        swapped = json.loads(raw)
        swapped[key], swapped[BUILD+"-00-01"] = swapped[BUILD+"-00-01"], swapped[key]
        path.write_text(lib["encode"](swapped)+"\n")
        rejects(lambda: lib["load"](root), "route identity")
        rejects(lambda: lib["load"](root, study["SEALS"]), "changed "+path.name)
    print(len(test), "altered runs, 2 address and 4 inventory failures. Tie, clipping and sign controls.")
    return data


def test_results(data):
    record = study["calculate"](data)
    need(lib["encode"](record)+"\n" == (HERE / "worlds.json").read_text(), "published bytes")
    verify_totals(record)
    part = ["destinations", "part"]
    effects = ["returns", "east-other-1"]
    match = ["switches", "prefixes", -1]
    sub = record["builds"][BUILD]["switches"]["subsets"]
    pos = next(i for i, row in enumerate(sub) if row["selected"] == [1, 8])
    cases = [
        (part+["all", "queries"], 1280, "projection total"),
        (part+["wrist", "errors"], 0, "lookup count"),
        (part+["elbow", "declines"], 640, "lookup count"),
        (part+["wrist", "first", "west"], 2500, "first request"),
        (effects+["totals", "other_request"], 112, "effect size"),
        (effects+["matched_steps"], 1280, "effect size"),
        (match+["atom_products", 3], [4, 3], "nonzero factor"),
        (match+["atom_products", 2], [1, 1], "cumulative product"),
        (match+["counts", 2, 1], 0, "guessing cost"),
        (["switches", "choices", "losses", 3, 2], 0, "policy"),
        (["switches", "subsets"], sub[:-1], "field coverage"),
        (["switches", "subsets", 0, "missed"], [], "final subset"),
        (["switches", "subsets", pos, "delayed"], [], "timely subset"),
        (["switches", "subsets", pos, "delayed", 1, 4], 20, "delay"),
        (["switches", "by_input", "04", "first_differences", -1, 1], 49, "late pair"),
    ]
    for path, value, reason in cases:
        bad = deepcopy(record)
        replace(bad["builds"][BUILD], path, value)
        rejects(lambda: verify_totals(bad), reason)
    print(len(cases), "altered totals and decisions rejected.")


if __name__ == "__main__":
    test_results(test_histories())
