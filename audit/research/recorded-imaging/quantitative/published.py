"""Recompute the MRI results cited in the two reader documents.

No image data or Rust execution here. Use after the arithmetic and order checks.
"""
from fractions import Fraction as Q
from hashlib import sha256
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[3]
INPUT = {
    "tables": "9318f8283b867b7537739f50f74e268790df2c4e874199e281ebfa78487fd189",
    "results": "d8cff2776a33f1f7fe5c3b35fd1aac6a1512a6e842719986e2d4474ba0b67353",
    "order": "0226dba3171256dfc09371f07992a0196101baabe06566cf145e28c90b228258",
    "entropy": "70fc3f9d9270c88c7a1375dacc089aa2b771488f4a0b20cacac86b70e4778514",
}
COLUMNS = ["G2", "inverse", "cell", "entropy", "variation"]
MASKS = [("primary","Primary"),("nonzero","Both")]
HEADER = "| Mask | Bands | Actual | G2 | Inverse | Cells | Exponential | $V/\\ln4$ |"


def need(ok, explanation):
    if not ok:
        raise ValueError(explanation)


def read(name):
    raw = (HERE / (name+".json")).read_bytes()
    need(sha256(raw).hexdigest()==INPUT[name], "changed " + name)
    return json.loads(raw)


def percent(value):
    fixed = round(100*10_000*value)
    return f"{fixed//10000}.{fixed%10000:04d}"


def calculate():
    data = read("tables")
    before = read("results")["visits"]
    order, results = read("order"), read("entropy")
    expected = {f"{v}/{s}/{k}" for v in data for s,_ in MASKS for k in (4,2,8)}
    need(before.keys() == order.keys() == results.keys() == expected and len(expected) == 150,
         "keys")
    classes = [sum(x["states"][u][v] for x in data.values()) for u in range(4) for v in range(4)]
    need(classes == [0]*10+[409_218_210,745_590,0,0,0,86_164_200], "mask counts")
    need({k.split("/")[0].split("_")[0] for k in data} ==
         {"BER","BN","ERL","ES","HEI","JUL","MAG","WUE"}, "sites")
    need(max(Q(x["geometry"]["max_corner_mm"]) for x in data.values())<Q(24,10**6),
         "coordinates")
    for address,x in results.items():
        name,mask,bands = address.rsplit("/", 2)
        k = int(bands)
        group = data[name][mask]
        row = group["bands"][bands]
        n, table = group["n"], row["table"]
        need(all(row[code]["boundary"]==0 for code in ("contrast","time")), "cuts")
        need(sum(c>0 for r in table for c in r) == 2*k-1, "support")
        obs = before[address]
        e = obs["errors"]
        limits = x["limits"]
        need(x["n"]==n==e["n"]==order[address]["n"], "denominator")
        need(all(2*r[k-i-1]>sum(r) for i,r in enumerate(table)) and
             all(2*r[k-i-1]>sum(r) for i,r in enumerate(zip(*table,strict=True))), "majority")
        need(all(abs(i+j+1-k)<=1 for i,r in enumerate(table)
                 for j,c in enumerate(r) if c), "single boundary")
        need(order[address]["aligned"] and order[address]["unique_condition"], "order")
        need(e["lookup"]==e["back"]==e["optimal"]==e["reverse"]==x["errors"]==
             order[address]["cuts"]==order[address]["distance"] and e["ties"]==1, "error count")
        need(all(v==[5,10,20,30,50] for v in obs["certifies_percent"].values())
             and len(obs["certifies_percent"])==4, "planned budgets")
        need(x["mass_low"]>122_600_000_000 and x["conditional_high"]<19_300_000_000,
             "inverse domain")
        need(0 < x["errors"] <= limits["inverse"] < limits["G2"] <
             min(limits["entropy"],limits["variation"]) and
             max(limits.values())*20 < n, "comparison")
        need((limits["inverse"] == x["errors"]) == (k==2), "exact binary")
    exceptions = {key for key,v in results.items() if v["limits"]["G2"]>=v["limits"]["cell"]}
    need(exceptions == {"ERL_20190226/subject2/primary/4", "ES_20190813/subject2/primary/4"}
         and all(results[i]["limits"]["G2"]>results[i]["limits"]["cell"] for i in exceptions),
         "exceptions")
    averages = []
    for mask,title in MASKS:
        for k in (4,2,8):
            values = [v for i,v in results.items() if i.endswith(f"/{mask}/{k}")]
            need(len(values)==25,"scan count")
            a = sum(Q(x["errors"],x["n"]) for x in values)/25
            b = [sum(Q(x["limits"][col],x["n"]) for x in values)/25 for col in COLUMNS]
            averages.append("| " + " | ".join([title,str(k),*map(percent,[a,*b])])+" |")
    example = "BER_20181211/subject1"
    key = example+"/primary/4"
    raw = data[example]["primary"]["bands"]["4"]["table"]
    full = results[key]
    limits = full["limits"]
    need([full["n"],full["errors"],*[limits[t] for t in COLUMNS]] ==
         [3_284_501,1857,4532,2064,5495,18_156,20_797],"Berlin errors")
    need(sum(raw[1])+sum(r[1] for r in raw)-raw[1][1]==1_642_069,"Berlin union")
    need([full[x] for x in ("marginal_low","mass_low","conditional_high")] ==
         [1_386_293_895_475,249_517_483_217,4_388_771_789],"Berlin inverse inputs")
    pairs = [tuple(Q(results[i+"/"+s+"/4"]["errors"],data[i][s]["n"]) for s,_ in MASKS)
             for i in data]
    need(sum(a>b for a,b in pairs)==10 and sum(a<b for a,b in pairs)==15,"mask effect")
    single = [a for a,_ in pairs]
    need(percent(min(single))=="0.0196" and percent(max(single))=="0.1224", "range")
    people = [[a for i,(a,_) in zip(data,pairs,strict=True) if i.endswith(last)] for last in "12"]
    means=[sum(group)/len(group) for group in people]
    need(list(map(len,people))==[13,12] and list(map(percent,means+[sum(means)/2])) ==
         ["0.0628","0.0637","0.0633"],"people")
    example_rows = ["| " + " | ".join(map(str,[i,*row,sum(row)-max(row)]))+" |"
                    for i,row in enumerate(raw)]
    return averages,example_rows


def print_rows(text, averages, example_rows):
    header = "| Contrast | 0 | 1 | 2 | 3 | Errors |"
    for title,rows,why in [(HEADER,averages,"mean row"),(header,example_rows,"count row")]:
        need(text.count(title)==1, "table heading")
        section = text.split(title)[1].splitlines()
        need(section[2:2+len(rows)] == rows and section[2+len(rows)]=="",why)


def main():
    a,b = calculate()
    for path in (HERE/"README.md", PROJECT/"audit/formal/latex/mathematical-results-guide-current/print.md.in"):
        text=path.read_text(encoding="utf-8")
        print_rows(text,a,b)
        for before,after,reason in [(a[0],a[0].replace("0.0633","0.0634"),"mean row"),
                                    (a[2],a[2].replace("Primary","Both"),"mean row"),
                                    (a[-1],"","mean row"),
                                    (b[1],b[1].replace("68 |","69 |"),"count row"),
                                    (HEADER,HEADER.replace("Actual","Assumed"),"table heading")]:
            try:
                print_rows(text.replace(before,after,1),a,b)
            except ValueError as ex:
                need(str(ex)==reason,"unexpected failure")
            else:
                raise RuntimeError("missed edit to "+reason)
    print("150 cases, two documents, ten changed tables rejected")


if __name__=="__main__":
    main()
