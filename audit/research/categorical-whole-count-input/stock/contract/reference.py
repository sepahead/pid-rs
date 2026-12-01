"""Cross-check the whole positive input grammar against the unchanged original byte decoder."""
from hashlib import sha256
from itertools import product
import json
from pathlib import Path
import runpy
import sys

SOURCE_SHA = "de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608"
CAP = 4194304
TOTAL = 2 ** 8192 - 1
DEFINITION = "makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1"
SCHEMA = "pid-rs/categorical-sxpid3-count-table/v1"

def need(condition, label):
    if not condition:
        raise ValueError(label)

def raw(rs):
    record = {"definition_revision":DEFINITION, "rows":[{"count":str(v), "source_states":k[:3], "target_state":k[3]} for k,v in rs], "schema":SCHEMA,"sources":3,"units":"nats"}
    return json.dumps(record,ensure_ascii=True,allow_nan=False,sort_keys=True,separators=(",",":")).encode("ascii")+b"\n"

def key(a="A", b="B", c="C", t="T"):
    return tuple((x,) if isinstance(x,str) else x for x in (a,b,c,t))

def exactly_size(size):
    cells = []
    for i in range(130):
        s = [["X"]*64 for _ in range(4)]
        s[0][0] = f"{i:04d}"
        cells.append(s)
    def rows():
        return tuple((tuple(tuple(st) for st in k),1) for k in cells)
    rem = size - len(raw(rows()))
    need(rem>=0,"size floor")
    for k in cells:
        for j,state in enumerate(k):
            for i in range(64):
                if i==0 and j==0:
                    continue
                ext=min(127,rem)
                state[i] += "X"*ext
                rem-=ext
                if not rem:
                    ans=rows();need(len(raw(ans))==size,"size witness");return ans
    raise ValueError("size ceiling")

def main(path):
    need(sha256(path.read_bytes()).hexdigest()==SOURCE_SHA,"original Python byte source")
    src=runpy.run_path(str(path)); enc,dec=src["encode"],src["decode"]
    case=[]
    def observe(name,data,rs=None):
        try: value=dec(data)
        except (ValueError,UnicodeError,RecursionError):
            if rs is not None:raise
            ok=False
        else:
            need(rs is not None and value==rs and enc(value)==data,"original erroneously accepted "+name)
            ok=True
        case.append([name,ok,len(data),sha256(data).hexdigest()])
    unit=((key(),1),);u=raw(unit)
    positive={"unit":unit,"nine":((key(),9),),"ten":((key(),10),),"one-hundred":((key(),100),),
              "prefix-key":((key(("A",)),1),(key(("A","A")),1),(key(("AA",)),9)),
              "both-same-positive-count":((key("A"),9),(key("B"),9)),
              "within-state-repeat":((key(("A","A")),3),),"all-token-symbols":((key("AZaz09._:-"),2),),
              "state-max":((key(("A"*128,)*64),1),),"total-max":((key(),TOTAL),),
              "separate-counts-reach-total":((key("A"),TOTAL-1),(key("B"),1)),
              "1024-rows":tuple((key(f"{j:04d}"),1) for j in range(1024))}
    for name,rs in positive.items():observe(name,raw(rs),rs)
    for k in (CAP-1,CAP,CAP+1):
        rs=exactly_size(k);observe("bytes-"+str(k),raw(rs),rs if k<=CAP else None)
    adverse={"empty":b"","empty-rows":raw(()),"partial":u[:36],"linefeed-absent":u[:-1],
             "double-linefeed":u+b"\n","extra-byte":u+b"x","second-input":u+u,
             "injected-non-ascii":u.replace(b'"A"',b'"\xff"'),"unicode-escape":u.replace(b'"A"',b'"\\u0041"'),
             "escaped-slash":u.replace(b'"A"',b'"\\/"'),"duplicate-top":u.replace(b'{"definition_revision"',b'{"sources":3,"definition_revision"'),
             "duplicate-row-member":u.replace(b'{"count":',b'{"count":"1","count":'),
             "unknown-top":u.replace(b'{"definition_revision"',b'{"x":0,"definition_revision"'),
             "unknown-row":u.replace(b'{"count":',b'{"o":0,"count":'),"unknown-identity":u.replace(b'v1"',b'v2"',1),
             "wrong-units":u.replace(b'nats"}',b'bits"}'),"source-bool":u.replace(b'"sources":3',b'"sources":true'),
             "negative":u.replace(b'"1"',b'"-1"'),"plus":u.replace(b'"1"',b'"+1"'),"empty-count":u.replace(b'"1"',b'""'),
             "leading-zero":u.replace(b'"1"',b'"01"'),"zero":u.replace(b'"1"',b'"0"'),"numeric":u.replace(b'"1"',b'1'),
             "float":u.replace(b'"1"',b'1.0'),"negative-zero":u.replace(b'"1"',b'"-0"'),
             "quoted-space":u.replace(b'"1"',b'"1 "'),"large-count":u.replace(b'"1"',b'"'+str(TOTAL+1).encode()+b'"'),
             "4096-digits-too-many-bits":u.replace(b'"1"',b'"'+b'9'*4096+b'"'),
             "4097-digits":u.replace(b'"1"',b'"'+b'9'*4097+b'"'),
             "count-total-plus-one":raw(((key("A"),TOTAL),(key("B"),1))),
             "1025-rows":raw(tuple((key(f"{j:04d}"),1) for j in range(1025))),
             "bad-sort":raw(((key("B"),1),(key("A"),2))),"bad-prefix-sort":raw(((key(("A","A")),1),(key("A"),2))),
             "duplicate-key":raw(((key(),1),(key(),2))),"empty-state":raw(((key(()),1),)),
             "state-too-long":raw(((key(("A",)*65),1),)),"token-too-long":raw(((key("A"*129),1),)),
             "empty-token":raw(((key(""),1),)),"two-sources":u.replace(b'["A"],["B"],["C"]',b'["A"],["B"]'),
             "four-sources":u.replace(b'["A"],["B"],["C"]',b'["A"],["B"],["C"],["D"]'),
             "insert-space":u.replace(b'":',b'": ',1),"initial-bom":b"\xef\xbb\xbf"+u}
    for name,b in adverse.items():observe(name,b)
    need(len({a[0] for a in case})==len(case),"unique case names")
    need(len({a[3] for a in case})==len(case),"distinct case bytes")
    need(len(u)==len(raw(((key(),9),))) and u!=raw(((key(),9),)),"counts distinct at one occupied key")
    need(10**4095>TOTAL and len(str(TOTAL))==2467,"admitted decimal maximum")
    return {"source_sha256":SOURCE_SHA,"accepted":sum(c[1] for c in case),"rejected":sum(not c[1] for c in case),"cases":case,
            "largest_decimal_digits_at_total_limit":2467}

if __name__=="__main__":
    print(json.dumps(main(Path(sys.argv[1])),sort_keys=True,separators=(",",":")))
