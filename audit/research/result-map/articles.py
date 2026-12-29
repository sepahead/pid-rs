"""Place four complete articles in the current guide and check the exact projection."""
from __future__ import annotations

import argparse
from pathlib import Path
import re

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
PRINT=ROOT/"audit/formal/latex/mathematical-results-guide-current/print.md.in"
BASE="https://github.com/sepahead/pid-rs/blob/main/"
SEPARATOR="\n\n---\n\n"
ARTICLES={
    "wrist-command":(
        123,3,{0:"",9:"Which fields could come from a different step?",
               12:"Can a step number settle the question?",16:"",24:"",29:"How soon can another spike occur?",
               35:"Why does the spike limit determine the clean rows?",
               40:"",45:"",52:"",55:"",
               63:"",72:"",
               78:"",
               86:"When does the mean loss vanish?",89:"",91:"",
               97:"How much must the reader reject?",100:"How many errors can the reader resolve?",
               104:"",111:"",115:"",119:"What does it cost to check the export?"}),
    "spiking-readout":(
        198,7,{0:"",7:"",14:"",
               18:"How do spikes become an acceleration?",
               25:"Which cells fired at the first decision?",27:"",34:"",41:"",48:"",
               53:"Which settings did training select?",57:"",62:"",
               72:"When can a rounding step or a label change hide errors?",74:"",78:"",
               85:"Why does the velocity estimate change?",90:"",94:"",
               98:"How do constant and richer alternatives compare?",
               101:"",109:"",116:"",122:"",131:"",
               138:"Who pays less at the stated prices?",143:"",149:"",
               159:"",165:"",170:"How much does advance knowledge change the answer?",
               173:"",178:"What happens at the twelve starts?",181:"",
               185:"How often does the acceleration change?",188:"",191:"",
               195:"What must be stored during and after training?"}),
    "wrist-command/FEEDBACK.md":(
        96,3,{n:"" for n in (0,6,11,14,19,25,30,34,39,44,47,52,58,63,69,72,77,81,86,91)}),
    "result-map/ROOM.md":(22,1,{n:"" for n in (0,4,9,15,19)}),
}
EXTRA_IMAGES={
    "wrist-command/FEEDBACK.md":("world-returns","switch-histories","earliest-fields"),
    "result-map/ROOM.md":("room-match",),
}


def manuscript(folder):
    base=HERE.parent/folder
    return base if base.suffix==".md" else base/"RESULTS.md"


def need(ok,name):
    if not ok:
        raise ValueError(name)


def article(folder,text):
    count,images,heads=ARTICLES[folder]
    if folder=="wrist-command/FEEDBACK.md":
        scope=("Each table fixes the release, input and last step. "
               "It contains four equally weighted settings, with one history pair per setting.")
        need(text.count(scope)==1 and "fixes the input and setting within each table" not in text,
             "wrong setting comparison")
    parts=text.strip().split("\n\n")
    need(len(parts)==count and list(heads)==sorted(heads) and min(heads)==0 and max(heads)<count,
         "article structure "+folder)
    need(parts[0].startswith("# ") and parts[1].startswith("Sepehr Mahmoudian · "), "authorship")
    need(SEPARATOR not in text and text.count("![")==images==text.count('alt="Zoom in"'),"figures")
    source=manuscript(folder)
    observed=[]
    joins=[]
    for i,block in enumerate(parts):
        if i in heads:
            if joins:
                joins.append("---")
            if heads[i]:
                need(not block.startswith("#"),"two titles")
                joins.append("## "+heads[i])
            else:
                need(re.match("^#{1,3} ",block),"missing heading "+folder+" "+str(i))
                block="## "+block.lstrip("# ")
        need(not block.startswith("# "),"unexpected title")
        if block.startswith("![") and folder in EXTRA_IMAGES:
            pos=len(observed)
            sequence=EXTRA_IMAGES[folder]
            need(pos<len(sequence) and block.endswith("(figures/"+sequence[pos]+".svg)"),
                 "different picture sequence")
        if block.startswith("<a "):
            name=re.fullmatch(r"!\[[^\]\n]+\]\(figures/([-\w]+)\.svg\)",parts[i-1])
            need(name is not None,"caption position")
            observed.append(name[1])
            prefix=('<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/'
                    +name[1]+'.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a> ')
            need(block.startswith(prefix),"wrong button")
            block=block.removeprefix(prefix)
        if block.startswith("```math\n"):
            need(block.endswith("\n```"),"display delimiter")
            block="$$\n"+block[8:-4]+"\n$$"
        block=re.sub(r"\$`([^`\n]+)`\$",r"$\1$",block)
        need("```" not in block and "`$" not in block and "$`" not in block,"unconverted formula")

        def link(match):
            target=match[1]
            if target.startswith("https://"):
                return match[0]
            filename,sep,frag=target.partition("#")
            path=(source.parent/(filename or source.name)).resolve(strict=True)
            need(path.is_file() and path.is_relative_to(ROOT),"outside the repository")
            name=path.relative_to(ROOT).as_posix()
            return "]("+((BASE+name+sep+frag) if sep else name)+")"

        joins.append(re.sub(r"\]\(([^)\n]+)\)",link,block))
    body="\n\n".join(joins)
    need(len(body.split(SEPARATOR))==len(heads) and body.count("![")==images,
         "print page or figure loss")
    if folder in EXTRA_IMAGES:
        need(tuple(observed)==EXTRA_IMAGES[folder],"different picture sequence")
    return body


def compose():
    return SEPARATOR.join(article(folder,manuscript(folder).read_text())
                          for folder in ARTICLES)


def compare(print_text,body):
    pages=print_text.rstrip().split(SEPARATOR)
    need(len(pages)==245+sum(len(entry[2]) for entry in ARTICLES.values()),"page count")
    need(SEPARATOR.join(pages[245:])==body,"article text")


def controls(print_text,body):
    def reject(f,why):
        try:
            f()
        except ValueError as ex:
            need(str(ex)==why,"different error "+str(ex))
        else:
            raise ValueError("missed "+why)
    wrist=(HERE.parent/"wrist-command"/"RESULTS.md").read_text()
    old="wrist-labels.png"
    need(wrist.count(old)==1,"one button")
    reject(lambda:article("wrist-command",wrist.replace(old,"wrist-record.png")),"wrong button")
    reject(lambda:article("wrist-command",wrist.split("\n\n",1)[1]),"article structure wrist-command")
    for folder,names in EXTRA_IMAGES.items():
        name=names[0]
        original=manuscript(folder).read_text()
        need(original.count(name+".png")==1 and original.count(name+".svg")==1,"two destinations")
        redirect=original.replace(name+".png","wrist-labels.png")
        reject(lambda:article(folder,redirect),"wrong button")
        both=redirect.replace(name+".svg","wrist-labels.svg")
        reject(lambda:article(folder,both),"different picture sequence")
    name="wrist-command/FEEDBACK.md"
    full=manuscript(name).read_text()
    for before,after in [("It contains four equally weighted settings, with one history pair per setting.",
                          "The model fixes the input and setting within each table."),
                         ("It contains four equally weighted settings", "It contains four settings")]:
        need(full.count(before)==1 and before!=after,"unchanged design")
        reject(lambda:article(name,full.replace(before,after)),"wrong setting comparison")
    reject(lambda:compare(print_text.split(SEPARATOR+"## Can we recover the acceleration",1)[0],body),
           "page count")
    for before,after in [("16r=15m","16r=16m"),("9,812","9,182"),("wrist-record.svg","wrist-labels.svg"),
                         ("114 of 640","115 of 640"),("thirteen changes","zero changes")]:
        need(before in body and before!=after and print_text.count(body)==1,"test text "+before)
        changed=print_text.replace(body,body.replace(before,after,1))
        reject(lambda:compare(changed,body),"article text")


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--print",action="store_true",dest="emit")
    options=parser.parse_args()
    pages=compose()
    if options.emit:
        print(pages)
    else:
        stored=PRINT.read_text()
        compare(stored,pages)
        controls(stored,pages)
        print(len(pages.split(SEPARATOR)),"pages, four articles, fourteen figures and fourteen adverse checks.")
