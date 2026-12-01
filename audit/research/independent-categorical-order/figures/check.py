"""Exercise the actual figure entry with correct and changed scientific inputs."""
import argparse,hashlib,json,shutil,subprocess,sys,tempfile
from pathlib import Path

HERE=Path(__file__).resolve().parent
S=HERE.parent


def insist(t,msg):
    if not t:raise ValueError(msg)


def raw(obj):
    return (json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode()


def source_counts(rows,required):
    return [sum(int(r["count"]) for r in rows if r["target_state"]==[t]
                and all(r["source_states"][i]==["0"] for i in required)) for t in ("0","1")]


def main():
    py=[sys.executable,"-I","-S","-B"]+(["-O"] if sys.flags.optimize else [])
    receipts={}
    with tempfile.TemporaryDirectory(prefix="product-order-figure-") as temp:
        w=Path(temp)
        def call(label,extra,rejection=None):
            dest=w/("out-"+label)
            r=subprocess.run(py+[str(HERE/"generate.py"),"--output",str(dest)]+[str(v) for v in extra],capture_output=True,timeout=35)
            if rejection:
                insist(r.returncode!=0 and rejection.encode() in r.stderr and not dest.exists(),"wrong or late refusal "+label)
                receipts[label]="refused before output"
            else:
                insist(r.returncode==0 and not r.stderr,"render succeeded")
                for name in ("product-source-counts.svg","product-source-counts.pdf"):
                    data=(dest/name).read_bytes()
                    insist(data==(HERE/name).read_bytes(),"tracked vector or PDF differs")
                    receipts[name]=hashlib.sha256(data).hexdigest()
        call("positive",[])
        orig=S/"tables"
        tables=w/"same-markers"
        shutil.copytree(orig,tables)
        p=tables/"chain-1.json"
        original=json.loads(p.read_bytes());changed=json.loads(p.read_bytes())
        deltas={"001":1,"011":-1,"101":-1,"111":1}
        for row in changed["rows"]:
            if row["target_state"]==["0"]:
                key="".join(s[0] for s in row["source_states"])
                row["count"]=str(int(row["count"])+deltas.get(key,0))
        insist(all(int(row["count"])>0 for row in changed["rows"]),"all remain occupied")
        insist(all(source_counts(original["rows"],[i])==source_counts(changed["rows"],[i]) for i in range(3)),"all singleton counts still match at both targets")
        old=source_counts(original["rows"],[0,1]);new=source_counts(changed["rows"],[0,1])
        insist(new==[old[0]+1,old[1]],"another rule really changed")
        p.write_bytes(raw(changed))
        call("all-plotted-singletons-preserved",["--tables",tables],"Source identity differs for table 1")
        shutil.copytree(orig,w/"duplicate")
        shutil.copyfile(orig/"chain-2.json",w/"duplicate/chain-3.json")
        call("one-distribution-duplicated",["--tables",w/"duplicate"],"Source identity differs for table 3")
        copied=json.loads((S/"observed/three-tables.json").read_bytes())
        copied["true"]-=1
        record=w/"wrong-total.json";record.write_bytes(raw(copied))
        call("altered-full-numerical-record",["--record",record],"Source identity differs for the full order calculation")
        entries=(S/"observed/stock-108.txt").read_text().splitlines()
        head=entries[0].split();head[-1]=str(1+int(head[-1]));entries[0]=" ".join(head)
        altered=w/"wrong-native.txt";altered.write_text("\n".join(entries)+"\n")
        call("altered-native-count",["--native",altered],"Source identity differs for the 108 original counts")
        receipts["two-source-event-old-new"]=[old,new]
    print(json.dumps(receipts,sort_keys=True,indent=2))


if __name__=="__main__":main()
