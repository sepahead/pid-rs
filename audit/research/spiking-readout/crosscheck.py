"""Recount decisions from the public reduced rows. No use of the primary scorer."""
from __future__ import annotations

from collections import Counter
from decimal import Decimal, localcontext
from itertools import combinations
from math import isclose, nextafter
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit
from audit import equal
import controller
import filter_check
import model as m


def close(x,y,msg):
    m.need(isclose(x,y,abs_tol=1e-12,rel_tol=0),msg)


def count_histogram(events):
    # Compare independent integer counts. Items are teacher, proposal.
    true,guess = zip(*events,strict=True)
    by_target,by_choice = map(Counter,(true,guess))
    cnt = Counter(events)
    actual = [by_target[i] for i in audit.ABC]
    errors = [by_target[i]-cnt[i,i] for i in audit.ABC]
    return dict(n=len(events), matrix=[[cnt[y,k] for y in audit.ABC] for k in audit.ABC],
                actual=actual,predicted=[by_choice[i] for i in audit.ABC],
                by_class=errors,errors=sum(y!=k for y,k in events),
                missed=sum(y!=0 and k==0 for y,k in events),
                false_move=sum(y==0 and k!=0 for y,k in events),opposite=sum(y*k<0 for y,k in events))


def verify_histogram(events,result):
    summary = count_histogram(events)
    equal({k:result[k] for k in summary},summary,"discrete losses")
    m.need(sum(result[k] for k in ("missed","false_move","opposite"))==result["errors"],"loss partition")
    terms = [v/n for v,n in zip(summary["by_class"],summary["actual"],strict=True) if n]
    close(sum(terms)/len(terms),result["mean_error_present_classes"],"balanced errors")


def compare_keys(vecs,keys):
    return [len([v for v in group if v not in domain]) for group,domain in zip(vecs,keys,strict=True)]


def exposure(rows,keys):
    vec = [[audit.pair(row[3]) for row in rows],[tuple(row[3]) for row in rows]]
    return dict(n=len(rows),ties=sum((-x-v*2) in (-1,1) for x,v,*_ in rows),
                keys=[len(set(values)) for values in vec],unseen_keys=compare_keys(list(map(set,vec)),keys),
                unseen_rows=compare_keys(vec,keys))


def verify_matched(group,fit,summary,keys):
    methods = tuple(i for i in audit.METHODS if i!="continuous")
    equal(summary["methods"],methods,"methods")
    equal(sorted(summary["scores"]),sorted(methods),"imitation roster")
    domain = group[0]["condition"]
    events = {k:[] for k in methods}
    live = []
    for run,result in zip(group,summary["per_start"],strict=True):
        m.need((run["condition"],run["method"])==(domain,"teacher"),"teacher path")
        predictors = {k:audit.Predict(k,fit) for k in methods}
        truth,records = [],[]
        local = Counter({k:0 for k in methods})
        for i,row in enumerate(run["rows"]):
            observed = audit.policy_state(domain,i,row)
            guesses = {k:p.action(observed) for k,p in predictors.items()}
            if observed[2]<0:
                m.need(set(guesses.values())=={0.},"skips excluded")
                continue
            m.need(guesses["teacher"]==row[5],"actions from reference")
            y = int(row[5]//2)
            records.append(row)
            truth.append(y)
            for k,guess in guesses.items():
                m.need(guess in (-2.,0.,2.),"discrete predictions")
                choice = int(guess//2)
                events[k].append((y,choice))
                local[k] += int(choice!=y)
        live.extend(records)
        equal(result,dict(x=run["x"],v=run["v"],labels=[truth.count(t) for t in audit.ABC],
                          exposure=exposure(records,keys),errors=dict(local)),"per-start decisions")
    m.need(len(live)==(3600 if domain=="clean" else 3240),"available rows")
    equal(summary["exposure"],exposure(live,keys),"evaluation overlap")
    for k,outcomes in events.items():
        record = summary["scores"][k]
        verify_histogram(outcomes,record)
        for word,domain_set in zip(("pair","eight"),keys,strict=True):
            table = Counter()
            for row,(y,z) in zip(live,outcomes,strict=True):
                value = audit.pair(row[3]) if word=="pair" else tuple(row[3])
                table[int(value in domain_set),int(y!=z)]+=1
            for known,key in enumerate(("unseen","seen")):
                equal(record["by_exposure"][word][key],[table[known,1],table[known,0]+table[known,1]],
                      "seen and unseen errors")
        if k in audit.OBJECTIVES:
            setting = fit["rules"][k]["setting"]
            freq = Counter((audit.fire(setting,*audit.pair(row[3])),int(row[5]/2)) for row in live)
            ranks,mapping = audit.stats(freq,fit["rules"]["mode"]["mode"])
            diagnostic=record["one_refit_for_diagnosis"]
            equal({t:v for t,v in diagnostic.items() if t!="nats"},mapping,"one pooled remapping")
            for val,product in zip(diagnostic["nats"],ranks[:3],strict=True):
                z = Decimal(abs(product.numerator)).ln()-Decimal(product.denominator).ln()
                close(val,float(z/len(live)),"diagnostic logs")
        else:
            m.need("one_refit_for_diagnosis" not in record,"extra remap")
    equal(summary["action_differences"],
          [[sum(u!=v for u,v in zip(events[j],events[k],strict=True)) for k in methods] for j in methods],
          "sequence differences")
    return events


def dec(value):
    return Decimal.from_float(value)


def own(run,s):
    condition = run["condition"]
    rows = run["rows"]
    valid = [i for i in range(300) if condition=="clean" or i not in audit.GAPS]
    skipped = [sum(row[3]) for i,row in enumerate(rows) if i not in valid]
    equal([s["x"],s["v"],s["n"],s["skipped"],s["skipped_with_spikes"],s["carried_spikes"]],
          [run["x"],run["v"],len(valid),len(skipped),len(skipped)-skipped.count(0),sum(skipped)],
          "feedback starts and exclusions")
    if run["method"]!="continuous":
        verify_histogram([(audit.label(*rows[i][:2]),int(rows[i][5]/2)) for i in valid],s["own"])
    else:
        m.need(s["own"] is None,"continuous class")
    equal(s["speed_error"],[[abs(rows[t][1]-rows[t-1][-1]) for t in (b-11,b)] for b in (50,120,190)],
          "velocities on two sides of each gap")
    data = dict(rms=(sum(dec(row[6])**2 for row in rows)/300).sqrt(),terminal=abs(dec(rows[-1][6])),
                speed=abs(dec(rows[-1][7])),peak=max(abs(dec(row[6])) for row in rows),
                effort=sum(abs(dec(row[5])) for row in rows)/300,
                changes=Decimal(sum(rows[t-1][5]!=rows[t][5] for t in range(1,300))))
    for field,y in data.items():
        close(s["measure"][field],float(y),"physical "+field)
    return data


def verify_feedback(group,details):
    summaries = details["per_start"]
    report = [own(e,d) for e,d in zip(group,summaries,strict=True)]
    for name in report[0]:
        points = [s[name] for s in report]
        for tag,n in zip(("mean","minimum","maximum"),(sum(points)/12,min(points),max(points)),strict=True):
            close(float(n),details["summary"][name][tag],"aggregate "+name)
    costs = None if group[0]["method"]=="continuous" else sum(s["own"]["errors"] for s in summaries)
    equal(details["own_errors"],costs,"own errors")
    for label,metric in (("skips","skipped"),("n","n"),("with_spikes","skipped_with_spikes"),
                         ("carried_spikes","carried_spikes")):
        equal(details[label],sum(s[metric] for s in summaries),"skipped records")
    return [r["rms"] for r in report]


def how(first,second,position):
    epsilon = Decimal("1e-10") if position else Decimal(0)
    diffs = [Decimal(a)-Decimal(b) for a,b in zip(first,second,strict=True)]
    delta = sum(diffs)/12
    return dict(wins=sum(x < -epsilon for x in diffs),ties=sum(abs(x)<=epsilon for x in diffs),
                losses=sum(x > epsilon for x in diffs),order=0 if abs(delta)<=epsilon else 1 if delta>0 else -1)


def reversed_paths(group):
    def inverse(x,y):
        if x is None or y is None:
            return x is None and y is None
        return x+y==0
    def flipped(a,b):
        for x,y in zip(a["rows"],b["rows"],strict=True):
            if (not all(inverse(x[i],y[i]) for i in (0,1,5,6,7)) or (x[2],x[4])!=(y[2],y[4]) or
                    x[3][::2]!=y[3][1::2] or y[3][::2]!=x[3][1::2]):
                return False
        return all(inverse(i,j) for i,j in zip(a["final"][:2],b["final"][:2],strict=True)) and (
            a["final"][2]==b["final"][2])
    return [flipped(group[i],group[-i-1]) for i in range(6)]


def ranks_compare(details,summary):
    tally = Counter()
    pairs = []
    for i,a in enumerate(details["rows"]):
        for j in range(i+1,224):
            b = details["rows"][j]
            delta = a["capped"]-b["capped"]
            err = a["errors"]-b["errors"]
            if delta*err<0:
                tally["reverse"]+=1
                pairs.append([i,j])
            elif delta*err>0:
                tally["agree"]+=1
            elif delta:
                tally["cost_tie"]+=1
            elif err:
                tally["bound_tie"]+=1
            else:
                tally["both_tie"]+=1
    equal(summary["decisions"],dict(tally=tally,strict_reversals=pairs),"all pairwise rankings")
    m.need(sum(tally.values())==24976,"ranking comparisons")


def test_rows(episodes,fit,details,test,report):
    m.need(not set(audit.TEST).intersection(audit.TRAIN),"split overlap")
    keys = [Counter(audit.pair(row[3]) for e in episodes for row in e["rows"]),
            Counter(tuple(row[3]) for e in episodes for row in e["rows"])]
    equal(report["singleton"],[list(k.values()).count(1) for k in keys],"singleton keys")
    equal(report["training_symmetry"],reversed_paths(episodes),"training symmetry")
    ranks_compare(details,report)
    m.need(len(test)==468,"evaluation roster")
    with localcontext() as ctx:
        ctx.prec = 48
        verify_matched(episodes,fit,report["train"],keys)
        groups = {}
        for h,cond in enumerate(audit.CONDITIONS):
            part = report["evaluation"][cond]
            group = {}
            groups[cond] = group
            rms = {}
            for j,name in enumerate(audit.METHODS):
                first = 156*h+12*j
                runs = test[first:first+12]
                for e,start in zip(runs,audit.TEST,strict=True):
                    audit.check_run(e,name,cond,start,fit)
                    filter_check.verify(e)
                group[name] = runs
                equal(part["mirror"][name],reversed_paths(runs),"mirrors")
                rms[name] = verify_feedback(runs,part["physical"][name])
            verify_matched(group["teacher"],fit,part["matched"],keys)
            equal(len(part["comparisons"]),78,"paired comparisons")
            for a,b in combinations(audit.METHODS,2):
                counts = part["matched"]["per_start"]
                paired = None if "continuous" in (a,b) else how(*([e["errors"][k] for e in counts]
                                                                  for k in (a,b)),False)
                physical = how(rms[a],rms[b],True)
                same = sum(all(x[k]==y[k] for k in ("rows","final","events_sha256")) for x,y in
                           zip(group[a],group[b],strict=True))
                equal(part["comparisons"][a+"/"+b],dict(matched=paired,physical=physical,equal_paths=same,
                      same_order=None if paired is None else paired["order"]==physical["order"]),
                      "paired comparisons")
        for name in audit.METHODS:
            for a,b,r in zip(groups["drop"][name],groups["mask"][name],report["drop_mask"][name],strict=True):
                for i,tag in zip((6,7,5),("position","speed","action"),strict=True):
                    actual = [abs(x[i]-y[i]) for x,y in zip(a["rows"],b["rows"],strict=True)]
                    equal(r["max_"+tag],max(actual),"trajectory contrasts")
                first = next((k for k in range(1,301) if a["rows"][k-1][5]!=b["rows"][k-1][5]),None)
                equal(r["first_different_action"],first,"first different action")


def boundaries():
    signals = [v for k in (-1.,1.) for v in (nextafter(k,-2.),k,nextafter(k,2.))]
    expected = [-1,0,0,0,0,1]
    equal([m.quantize(v) for v in signals],expected,"teacher cuts")
    equal([audit.label(-v,0.) for v in signals],expected,"audit cuts")
    for i,k in enumerate((-1,1)):
        m.need(m.sign_symbol((3,1,18),6*k,0)==0 and m.sign_symbol((3,1,18),6*k,k)==k,
               "feature cuts")
    for x,v in ((0.,0.),(1.,-2.),(999.,-999.)):
        body=dict(estimate_available=[True],position_m=[x],velocity_mps=[v])
        equal(controller.inputs(body,False),[x,v],"ordinary wire")
        equal(controller.inputs(body,True),[None,None],"forced blind")
        body["estimate_available"]=[False]
        equal(controller.inputs(body,False),[None,None],"hidden prediction")
    equal(m.currents(None,None),[0.]*8,"skip")
    equal(m.currents(0.,0.),[600.]*4+[1000.]*4,"zero signal")
    m.need(m.pack(m.currents(-50.,50.))==m.pack((2500.,0.,0.,2500.)*2),"clipping")
    return 6
