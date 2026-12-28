"""Produce the public numerical projection from one checked training/evaluation pair."""
from __future__ import annotations

import argparse
from copy import deepcopy
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit
from challenge import error_on_exit, examples, reject
import collect
import crosscheck
import model as m
import recording as r
import reinforce
import score


def check_pins(training,test,version):
    pre,_ = reinforce.pins()
    for path,count,tag in ((training,12,"training"),(test,468,"evaluation")):
        info = r.read(path/"complete.json")
        agenda = r.read(path/"inputs.json")
        m.need(info["episodes"]==count and info["version"]==version and
               info["frozen"]==pre["frozen_sha256"][version] and
               info["receipts"]==m.digest(path/"receipts.json") and
               info["inputs"]==m.digest(path/"inputs.json") and
               info["dataset"]==m.digest(path/"records.jsonl.xz") and
               agenda["phase"]==tag and agenda["version"]==version and agenda["programs"]==collect.programs(),
               "phase inputs")
    m.need(m.digest(training/"frozen.json")==pre["frozen_sha256"][version] and
           m.digest(training/"ranks.json")==pre["ranks_sha256"] and
           m.digest(training/"records.jsonl.xz")==pre["training_records_sha256"],"training data")


def compute(training,test,fit,details,version):
    for episode in training:
        crosscheck.filter_check.verify(episode)
    audit.training(training,fit,details,version)
    value = score.score(training,test,fit,details)
    crosscheck.test_rows(training,fit,details,test,value)
    return value


def controls(training,test,fit,details,value):
    answers = [error_on_exit()]
    # Test the original recorded fields that the earlier subset of checks could not authenticate.
    base = training[0]
    audit.check_run(base,"teacher","clean",audit.TRAIN[0],None)
    for k in ("pending","estimate","last","events"):
        altered = deepcopy(base)
        if k=="pending":
            altered["rows"][1][4] += 1
        elif k=="estimate":
            altered["rows"][1][0] += .001
        elif k=="last":
            altered["final"][1] += .001
        else:
            altered["events_sha256"] = "0"*64
        audit.check_run(altered,"teacher","clean",audit.TRAIN[0],None)
        answers.append(reject("changed "+k,lambda:m.need(r.identity(base)==r.identity(altered),"changed "+k)))
    for i,truth in ((0,[0,5]),(15,[1,2])):
        line=details["rows"][i]
        audit.equal([line["permutations"],m.MAPS[line["permutations"][0]]],
                    [truth,audit.BIJECTIONS[min(truth)]],"permutation ties")
    altered=deepcopy(value["decisions"])
    altered["tally"]["reverse"] -= 1
    answers.append(reject("all pairwise rankings",lambda:crosscheck.ranks_compare(details,dict(decisions=altered))))
    zone=value["evaluation"]["drop"]
    corrupted = deepcopy(zone["physical"]["teacher"])
    corrupted["per_start"][0]["measure"]["rms"]+=.01
    answers.append(reject("physical rms",lambda:crosscheck.verify_feedback(test[156:168],corrupted)))
    sub = deepcopy(zone["matched"])
    sub["per_start"][0]["errors"]["bound"]+=1
    answers.append(reject("per-start decisions",lambda:crosscheck.verify_matched(
        test[156:168],fit,sub,score.mode_keys(training))))
    shortened = test[:467]
    answers.append(reject("evaluation size",lambda:score.score(training,shortened,fit,details)))
    for t in (40,49,110,119,180,189):
        copy=deepcopy(test[312])
        copy["rows"][t][5]=2.
        answers.append(reject("decision rule",lambda:audit.check_run(copy,"teacher","mask",audit.TEST[0],fit)))
    m.need(len(answers)==15,"all crosschecks")
    return dict(rejections=answers,cuts=crosscheck.boundaries(),tables=examples())


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version",choices=m.ENGINES)
    for name in ("training","evaluation","output"):
        parser.add_argument(name,type=Path)
    opt=parser.parse_args()
    check_pins(opt.training,opt.evaluation,opt.version)
    train=collect.decompress(opt.training/"records.jsonl.xz")
    test=collect.decompress(opt.evaluation/"records.jsonl.xz")
    fit=r.read(opt.training/"frozen.json")
    details=r.read(opt.training/"ranks.json")
    report=compute(train,test,fit,details,opt.version)
    adverse=controls(train,test,fit,details,report)
    dest=opt.output
    dest.mkdir(exist_ok=False,parents=True)
    m.save(dest/"metrics.json",report)
    m.save(dest/"adverse.json",adverse)
    for path in (dest/"metrics.json",dest/"adverse.json"):
        print(path.name,m.digest(path))
    for cond,block in report["evaluation"].items():
        print(cond,"matched",block["matched"]["exposure"])
        for name,closed in block["physical"].items():
            print(name,block["matched"]["scores"].get(name,{}).get("errors"),
                  closed["summary"]["rms"]["mean"],closed["own_errors"])
    print("All checks completed.")


if __name__=="__main__":
    main()
