"""Reproduce the two printed comparisons and the worked Berlin table."""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[4]


def need(value, message):
    if not value:
        raise ValueError(message)


def pct(values):
    rows = list(values)
    need(len(rows) == 12, "equal visit weights")
    units = round(sum(rows)*1_000_000/12)
    return f"{units//10000}.{units%10000:04d}"


def row(*data):
    return "| " + " | ".join(map(str, data)) + " |"


def load(name, pin):
    raw = (HERE / name).read_bytes()
    need(sha256(raw).hexdigest() == pin, "source " + name)
    return json.loads(raw)


def printed():
    t = load("tables.json", "b6dbe89969ab7c37d4bcc1d393183690d178279de9bdd4f8a149161f60c518d1")
    b = load("scores.json", "65d38f3e8139709149924be3e56e435f8e4407de58839e82779e04d8d6c6bc18")
    need(t.keys()==b.keys() and len(t)==12,"visits")
    need([sum(x[k] for x in t.values()) for k in ("n","m","common","differing_indices")] ==
         [41329843,41250413,41061391,357], "position totals")
    text = [row("Band",0,1,2,3), "|---|---:|---:|---:|---:|"]
    c = t["BER_20181211/subject1"]["bands"]["4"]["covered"]
    for i in range(4):
        text.append(row(i,*(sum(s[j][i] for s in c) for j in range(4))))
    tables = ["\n".join(text)]
    text = [row("Bands","Same name","Permutation","Lookup","Contrast","All requests"),
            "|---:|---:|---:|---:|---:|---:|"]
    for k in ("2","4","8"):
        cases = [(v, b[w][k]) for w,v in t.items()]
        rates = [pct(Q(a[key][rule], v["m"]) for v,a in cases) for key, rule in (
            ("mpm","identity"), ("mpm","optimal"), ("mpm","lookup"), ("uni","reverse"))]
        text.append(row(k,*rates,pct(Q(a["mpm_total"],v["n"]) for v,a in cases)))
        for v,a in cases:
            h, q = a["bounds"], a["uni_bounds"]
            need(h["integer"]["inverse"] is None and h["integer"]["G2"] > h["integer"]["cell"]
                 and q["integer"]["inverse"] < q["integer"]["G2"], "limit comparisons")
            need(h["certifies"]["G2"] == h["certifies"]["random"] == ([50] if k=="2" else []),
                 "planned decisions")
            need(a["mpm"]["lookup"] == a["mpm"]["ordered"]["errors"] and
                 a["uni"]["lookup"] == a["uni"]["reverse"], "lookup comparison")
    tables.append("\n".join(text))
    text = [row("MPM coordinate","Covered","Common error","All errors"),"|---|---:|---:|---:|"]
    labels = [("Scanner","scanner"),("Alternate","alternate")]
    for j,key in enumerate(("Posterior","Superior","Right")):
        labels.extend([(key+" +1",str(j)+"+1"),(key+" −1",str(j)+"-1")])
    for name,key in labels:
        a = [(v["variants"][key],v["n"],v["common"]) for v in t.values()]
        text.append(row(name, pct(Q(x["states"][4],n) for x,n,d in a),
                        pct(Q(x["common_errors"],d) for x,n,d in a),
                        pct(Q(n+x["covered_errors"]-x["states"][4],n) for x,n,d in a)))
    tables.append("\n".join(text))
    return tables


def check(source, tables):
    for i, t in enumerate(tables):
        need(source.count(t)==1, "table " + str(i+1))


if __name__=="__main__":
    expected = printed()
    total = 0
    for p in (HERE/"README.md", PROJECT/"audit/formal/latex/mathematical-results-guide-current/print.md.in"):
        content = p.read_text()
        check(content,expected)
        for i,t in enumerate(expected):
            for bad in (t[:-2]+"8 |", t+"\n\n"+t):
                try:
                    check(content.replace(t,bad),expected)
                except ValueError as exc:
                    need(str(exc)=="table "+str(i+1), "wrong reason")
                else:
                    raise ValueError("missed table change")
                total+=1
    need(total==12, "control roster")
    print("36 paired settings, 96 coordinate choices, six printed tables and 12 changed tables refused")
