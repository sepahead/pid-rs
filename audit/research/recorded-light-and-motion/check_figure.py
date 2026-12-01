"""Check the actually printed decimals, raw-count roles and three changed-source refusals."""
from decimal import Decimal
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
from xml.etree import ElementTree as ET


HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("reviewed_chart",HERE/"draw.py")
draw=importlib.util.module_from_spec(spec)
spec.loader.exec_module(draw)


def roles(svg,pdf,report):
    xml=ET.fromstring(svg)
    ns={"s":"http://www.w3.org/2000/svg"}
    labels=[e.text for e in xml.findall("s:text",ns)]
    alt=xml.findtext("s:desc",namespaces=ns) or ""
    physical=subprocess.check_output(["pdftotext","-layout",str(pdf),"-"]).decode()
    raw=[]
    for sample in ("whole","later"):
        for rule in ("A_or_B","X_or_A_or_B"):
            lo,hi=report[sample][rule]
            raw.append(f"{Decimal(lo+hi)/Decimal(2*10**12):.5f}")
    for model in ("none","light","light_motion"):
        info=report["forecasts"][model]
        lo,hi=info["mean_log_loss"]
        raw.extend([f"{Decimal(lo+hi)/Decimal(2*10**12):.3f}",f"{info['correct']:,}"])
    for word in raw:
        if word not in labels or word not in alt or word not in physical:
            raise ValueError("a displayed or accessible number differs: "+word)
    if not any("fitted probability assigned to the recorded class" in x for x in labels):
        raise ValueError("the fitted-probability qualifier disappeared")
    return raw


if __name__=="__main__":
    result=json.loads((HERE/"RESULT.json").read_bytes())
    original=(HERE/"figures/measured-light-and-motion.svg").read_bytes()
    pdf=HERE/"figures/measured-light-and-motion.pdf"
    if draw.picture(HERE)!=original:
        raise ValueError("selected source did not reproduce the actual vector")
    raw=roles(original,pdf,result)
    refused=[]
    for label,path,change in (
            ("different hard counts","RESULT.json",lambda j:j["forecasts"]["light_motion"].update(correct=5594)),
            ("interchanged shared atom","DETAILS.json",lambda j:j["whole"]["nodes"]["X+A+B"].__setitem__(2,j["whole"]["nodes"]["A+B"][2])),
            ("different loss denominator","RESULT.json",lambda j:j.update(denominator=10**9))):
        with tempfile.TemporaryDirectory() as name:
            dst=Path(name)
            for file in ("RESULT.json","DETAILS.json"):
                src=(HERE/file).read_bytes()
                if file==path:
                    payload=json.loads(src);change(payload)
                    altered=(json.dumps(payload,indent=2,sort_keys=True)+"\n").encode()
                    if altered==src: raise ValueError("adverse input must actually change")
                    src=altered
                (dst/file).write_bytes(src)
            try: draw.picture(dst)
            except ValueError: refused.append(label)
            else: raise ValueError("altered complete source stayed eligible: "+label)
    try: roles(original.replace(b"0.07292",b"0.07219"),pdf,result)
    except ValueError: refused.append("altered displayed decimal")
    else: raise ValueError("incorrect plotted atom remained eligible")
    print(json.dumps({"values_in_vector_text_and_native_pdf":raw,"refused":refused,
                      "svg":sha256(original).hexdigest(),"native":sha256(pdf.read_bytes()).hexdigest()},
                     sort_keys=True))
