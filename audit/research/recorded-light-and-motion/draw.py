"""Draw the two observed shared-rule changes and the later four-class scores."""
import argparse
from decimal import Decimal
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
from xml.etree import ElementTree as E

ROOT=Path(__file__).resolve().parent
NAMESPACE="http://www.w3.org/2000/svg"
E.register_namespace("",NAMESPACE)
INK,BLUE,TEAL,BRONZE,LINE="#2C3E50","#1F3F60","#1F6968","#916400","#D2E0E2"
RESULT="452bd766540d8bec7647b8961634b449ece6d35ccec61892c79df3700f7b679e"
DETAIL="b0b614efee7b100c91cb3421ef7a3703b954266032f3172f4d23afd35f711a96"


def node(parent,tag,**attr):
    return E.SubElement(parent,"{"+NAMESPACE+"}"+tag,{k.replace("_","-"):str(v) for k,v in attr.items()})


def label(r,x,y,msg,size=16,ink=INK,anchor="start",heavy=False):
    node(r,"text",x=x,y=y,fill=ink,text_anchor=anchor,font_size=size,
         font_family="Liberation Sans, Arial, sans-serif",font_weight="bold" if heavy else "normal").text=msg


def line(r,x1,y1,x2,y2,colour=LINE,width=1):
    node(r,"line",x1=x1,y1=y1,x2=x2,y2=y2,stroke=colour,stroke_width=width)


def mark(r,x,y,square):
    if square:
        node(r,"rect",x=round(x-5,3),y=y-5,width=10,height=10,
             fill="white",stroke=TEAL,stroke_width=2.5)
    else:
        node(r,"circle",cx=round(x,3),cy=y,r=5,fill=BLUE)


def mid(bounds):
    if not (len(bounds)==2 and all(type(x) is int for x in bounds) and 0<=bounds[1]-bounds[0]<=1):
        raise ValueError("unusable count interval")
    return Decimal(sum(bounds))/Decimal(2*10**12)


def load_file(source,name,identity):
    raw=(source/name).read_bytes()
    if sha256(raw).hexdigest()!=identity:
        raise ValueError("changed complete source "+name)
    return json.loads(raw)


def picture(source):
    j=load_file(source,"RESULT.json",RESULT)
    d=load_file(source,"DETAILS.json",DETAIL)
    for sample in ("whole","later"):
        if (j[sample]["A_or_B"]!=d[sample]["nodes"]["A+B"][2] or
                j[sample]["X_or_A_or_B"]!=d[sample]["nodes"]["X+A+B"][2]):
            raise ValueError("the two named shared changes are not the actual returned values")
    r=E.Element("{"+NAMESPACE+"}svg",{"width":"1090","height":"345","viewBox":"0 0 1090 345",
                "role":"img","aria-labelledby":"title description"})
    node(r,"title",id="title").text="Measured light, motion and simultaneous occupant count"
    node(r,"desc",id="description").text=(
        "Left, the mean signed atoms for either motion and for light or either motion decrease "
        "by approximately 0.03435 and 0.07292 nats on all 10,129 rows, and by 0.04189 and 0.04494 "
        "on the 5,888 later rows. Right, four-class mean log loss on those same later rows "
        "is 0.556, 0.367 and 0.222 nats per row without sensors, with light and with light "
        "plus both motion bits. The counts of correct labels are 5,594, 5,594 and 5,738.")
    node(r,"rect",x=0,y=0,width=1090,height=345,fill="white")
    line(r,542,14,542,304)
    label(r,16,31,"(a) Two shared atom changes",22,BLUE,heavy=True)
    label(r,16,57,"Decrease after setting both motion bits to zero (nats)",16)
    mark(r,21,84,False);label(r,35,90,"Either motion",15)
    mark(r,176,84,True);label(r,190,90,"Light or either motion",15)
    for sample,title,y in (("whole","All rows",151),("later","Later rows",235)):
        z=j[sample]
        label(r,16,y-1,title,17,heavy=True);label(r,16,y+19,f"{z['rows']:,}",15)
        a,b=mid(z["A_or_B"]),mid(z["X_or_A_or_B"])
        start=134
        x1=start+float(a)*4730;x2=start+float(b)*4730
        line(r,x1,y,x2,y,INK,2)
        mark(r,x1,y,False);mark(r,x2,y,True)
        label(r,x1,y-12,f"{a:.5f}",15,BLUE,anchor="middle")
        label(r,x2,y+22,f"{b:.5f}",15,TEAL,anchor="middle")
    y=279
    line(r,134,y,512.4,y,INK)
    for value in (0,.02,.04,.06,.08):
        x=134+4730*value;line(r,x,y,x,y+5,INK);label(r,x,y+23,f"{value:.2f}",14,anchor="middle")
    label(r,561,31,"(b) Classify the same 5,888 later rows",22,BLUE,heavy=True)
    label(r,561,57,"Probability loss and correct counts use four target classes.",16)
    label(r,561,91,"Input",15,heavy=True)
    label(r,930,91,"Log loss (nats/row)",15,anchor="end",heavy=True)
    label(r,1073,91,"Correct",15,anchor="end",heavy=True)
    for model,title,y in (("none","No sensor",133),("light","Light",189),("light_motion","Light + motion",245)):
        z=j["forecasts"][model]
        val=mid(z["mean_log_loss"]);x=713+float(val)*310
        label(r,561,y+4,title,16,heavy=(model=="light_motion"))
        line(r,713,y,x,y,BRONZE,3)
        node(r,"circle",cx=round(x,3),cy=y,r=4.5,fill=BRONZE)
        label(r,960,y+5,f"{val:.3f}",16,anchor="end")
        label(r,1073,y+5,f"{z['correct']:,}",17,anchor="end")
    line(r,713,279,899,279,INK)
    for v in (0,.2,.4,.6):
        x=713+310*v;line(r,x,279,x,284,INK);label(r,x,302,f"{v:.1f}",14,anchor="middle")
    line(r,16,314,1073,314)
    label(r,16,336,"Decimal labels are approximate. Log loss uses the fitted probability assigned to the recorded class on each later row.",15)
    return E.tostring(r,encoding="utf-8",xml_declaration=True)+b"\n"


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out",type=Path)
    parser.add_argument("--source",type=Path,default=ROOT)
    args=parser.parse_args()
    raw=picture(args.source)
    args.out.mkdir(parents=True,exist_ok=True)
    target=args.out/"measured-light-and-motion.svg"
    target.write_bytes(raw)
    subprocess.run(["rsvg-convert","--format=pdf","--output",str(target.with_suffix(".pdf")),
                    str(target)],check=True,env=dict(os.environ,SOURCE_DATE_EPOCH="1795737600",TZ="UTC"))
