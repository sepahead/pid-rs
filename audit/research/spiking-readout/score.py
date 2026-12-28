"""Summarize paired starts. Fixed teacher paths and each rule's feedback paths are distinct."""
from __future__ import annotations

from collections import Counter
from itertools import combinations
from math import fsum, sqrt
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import audit
import model as m
import train


def on(row, t, condition):
    return not (condition!="clean" and t in m.MISSES)


def mode_keys(train_set):
    pairs,eight = Counter(),Counter()
    for vec,label in train.samples(train_set):
        pairs[m.features(vec)] += 1
        eight[vec] += 1
    return pairs,eight


def labels(series):
    return [series.count(a) for a in m.ACTIONS]


def decision(target, prediction):
    matrix = [[0]*3 for _ in range(3)]
    for y,p in zip(target,prediction,strict=True):
        m.need(y in m.ACTIONS and p in m.ACTIONS,"three actions")
        matrix[p+1][y+1] += 1
    totals = labels(target)
    failures = [v-matrix[i][i] for i,v in enumerate(totals)]
    balanced = [z/n for z,n in zip(failures,totals,strict=True) if n]
    return dict(n=len(target),matrix=matrix,actual=totals,predicted=labels(prediction),
                by_class=failures,errors=sum(failures),missed=matrix[1][0]+matrix[1][2],
                false_move=matrix[0][1]+matrix[2][1],opposite=matrix[0][2]+matrix[2][0],
                mean_error_present_classes=fsum(balanced)/len(balanced))


def measured(rows, pairs, eight, inputs):
    p_seen,e_seen = set(),set()
    items = Counter()
    unseen_p,unseen_e = set(),set()
    for row,(x,v) in zip(rows,inputs,strict=True):
        key = tuple(row[3])
        pair = m.features(key)
        p_seen.add(pair)
        e_seen.add(key)
        items["ties"] += int(abs(-x-2*v)==1)
        if pair not in pairs:
            items["unseen_pair"] += 1
            unseen_p.add(pair)
        if key not in eight:
            items["unseen_eight"] += 1
            unseen_e.add(key)
    return dict(n=len(rows),ties=items["ties"],unseen_rows=[items["unseen_pair"],items["unseen_eight"]],
                keys=[len(p_seen),len(e_seen)],unseen_keys=[len(unseen_p),len(unseen_e)])


def imitation(group, fit, pairs, eight):
    condition = group[0]["condition"]
    result, starts, targets, predictions, sources, pooled = {},[],[],{},[],[]
    for name in m.POLICIES:
        if name!="continuous":
            predictions[name] = []
    observed, joint = [],[]
    for run in group:
        m.need(run["condition"] == condition and run["method"] == "teacher","teaching path")
        predictors = {method:m.ControllerRule(method,fit) for method in predictions}
        counts = {name:Counter() for name in predictions}
        given, states, replies = [],[],[]
        for t,row in enumerate(run["rows"]):
            x,v,_,vec,_,action,_,_ = row
            present = on(row,t,condition)
            if present:
                y = m.quantize(-x-2*v)
                m.need(action == 2*y,"teacher")
                replies.append(y)
                targets.append(y)
                given.append(row)
                states.append((x,v))
                sources.append(m.features(vec))
                pooled.append(tuple(vec))
            for name, predictor in predictors.items():
                a = predictor.choose(x if present else None, v if present else None, tuple(vec))
                if not present:
                    m.need(m.pack(a)==m.pack(0.),"skipped decision")
                    continue
                m.need(a in (-2.,0.,2.),"matched action")
                pred = int(a/2)
                predictions[name].append(pred)
                counts[name]["errors"] += int(y!=pred)
        m.need(len(replies)==(300 if condition=="clean" else 270),"denominator")
        starts.append(dict(x=run["x"],v=run["v"],labels=labels(replies),
                      exposure=measured(given,pairs,eight,states),
                      errors={key:counts[key]["errors"] for key in predictions}))
        observed.extend(given)
        joint.extend(states)
    for name, guesses in predictions.items():
        tab = decision(targets,guesses)
        masks = {}
        for tag,values,domain in (("pair",sources,pairs),("eight",pooled,eight)):
            seen = [i for i,val in enumerate(values) if val in domain]
            known = sum(guesses[i]!=targets[i] for i in seen)
            masks[tag] = dict(seen=[known,len(seen)],unseen=[tab["errors"]-known,len(guesses)-len(seen)])
        tab["by_exposure"] = masks
        if name in m.FIT:
            chosen = fit["rules"][name]
            table = [[0]*3 for _ in m.ACTIONS]
            for (p,q),target in zip(sources,targets,strict=True):
                symbol = m.sign_symbol(m.SETTINGS[chosen["setting"]],p,q)
                table[symbol+1][target+1] += 1
            _,det = train.objectives(table,fit["rules"]["mode"]["mode"])
            chosen_index = m.MAPS.index(tuple(chosen["actions"]))
            m.need(det["costs"][chosen_index]==tab["errors"],"fixed assignment loss")
            tab["one_refit_for_diagnosis"] = det
        result[name] = tab
    methods = tuple(predictions)
    differences = [[sum(x!=y for x,y in zip(predictions[a],predictions[b],strict=True))
                    for b in methods] for a in methods]
    return dict(per_start=starts,exposure=measured(observed,pairs,eight,joint),methods=methods,
                scores=result,action_differences=differences)


def physical(run):
    rows = run["rows"]
    pos = [row[6] for row in rows]
    vel = [row[7] for row in rows]
    action = [row[5] for row in rows]
    mask = [i for i,r in enumerate(rows) if on(r,i,run["condition"])]
    metrics = dict(rms=sqrt(fsum(x*x for x in pos)/len(pos)),terminal=abs(pos[-1]),
                   speed=abs(vel[-1]),peak=max(map(abs,pos)),effort=fsum(map(abs,action))/len(rows),
                   changes=sum(a!=b for a,b in zip(action,action[1:])))
    targets = [m.quantize(-rows[i][0]-2*rows[i][1]) for i in mask]
    own = None if run["method"]=="continuous" else [int(action[i]/2) for i in mask]
    gap = [(t,row) for t,row in enumerate(rows) if t not in mask]
    return dict(x=run["x"],v=run["v"],measure=metrics,n=len(mask),skipped=len(gap),
                skipped_with_spikes=sum(sum(row[3])>0 for _,row in gap),
                carried_spikes=sum(sum(row[3]) for _,row in gap),
                own=None if own is None else decision(targets,own),
                speed_error=[[abs(rows[t][1]-vel[t-1]),abs(rows[t+11][1]-vel[t+10])]
                             for t in (39,109,179)])


def relation(a,b,tol):
    return 0 if abs(a-b)<=tol else (-1 if a<b else 1)


def paired(first,second,tolerance):
    tests = [relation(a,b,tolerance) for a,b in zip(first,second,strict=True)]
    return dict(wins=tests.count(-1),ties=tests.count(0),losses=tests.count(1),
                order=relation(fsum(first)/len(first),fsum(second)/len(second),tolerance))


def peaks(values):
    return dict(mean=fsum(values)/len(values),maximum=max(values),minimum=min(values))


def feedback(group):
    single = [physical(run) for run in group]
    aggregate = {field:peaks([s["measure"][field] for s in single]) for field in single[0]["measure"]}
    return dict(per_start=single,summary=aggregate,n=sum(s["n"] for s in single),
                skips=sum(s["skipped"] for s in single),with_spikes=sum(s["skipped_with_spikes"] for s in single),
                carried_spikes=sum(s["carried_spikes"] for s in single),
                own_errors=(None if single[0]["own"] is None else sum(s["own"]["errors"] for s in single)))


def grid_compare(details):
    conflict = []
    tally = Counter()
    for a,b in combinations(details["rows"],2):
        s,t = (relation(a[z],b[z],0) for z in ("capped","errors"))
        label = ("both_tie" if not s and not t else "bound_tie" if not s else "cost_tie"
                 if not t else "agree" if s==t else "reverse")
        tally[label] += 1
        if label=="reverse":
            conflict.append([a["index"],b["index"]])
    return dict(tally=tally,strict_reversals=conflict)


def same_trajectory(a,b):
    return a["rows"]==b["rows"] and a["final"]==b["final"] and a["events_sha256"]==b["events_sha256"]


def gap_comparison(drop,mask):
    answer=[]
    for a,b in zip(drop,mask,strict=True):
        diffs = list(zip(a["rows"],b["rows"],strict=True))
        m.need(all(x[3:]==y[3:] for x,y in diffs[:50]),"before first new reading")
        pos,vel,act = (max(abs(x[j]-y[j]) for x,y in diffs) for j in (6,7,5))
        if a["method"]=="observer":
            m.need(max(pos,vel,act)<=1e-10,"observer gap paths")
        answer.append(dict(x=a["x"],v=a["v"],first_different_action=next(
            (k+1 for k,(x,y) in enumerate(diffs) if x[5]!=y[5]),None),max_position=pos,
            max_speed=vel,max_action=act))
    return answer


def flipped(row):
    x,v,r,vec,p,a,pos,vel = row
    return [None if x is None else -x,None if v is None else -v,r,
            [vec[i^1] for i in range(8)],p,-a,-pos,-vel]


def mirrors(group):
    m.need(len(group)==12,"mirrors")
    return [all(flipped(a)==b for a,b in zip(r["rows"],s["rows"],strict=True)) and
            r["final"]==[-s["final"][0],-s["final"][1],s["final"][2]]
            for r,s in zip(group[:6],reversed(group[6:]),strict=True)]


def score(train_set, test_set, fit, details):
    pairs,eight = mode_keys(train_set)
    report = dict(train=imitation(train_set,fit,pairs,eight),training_symmetry=mirrors(train_set),
                  singleton=[sum(n==1 for n in group.values()) for group in (pairs,eight)],
                  decisions=grid_compare(details),evaluation={},drop_mask={})
    m.need(len(test_set)==468,"evaluation size")
    bank = {}
    for cond in m.CONDITIONS:
        runs = {t:[e for e in test_set if (e["condition"],e["method"])==(cond,t)] for t in m.POLICIES}
        bank[cond] = runs
        for method,group in runs.items():
            for e,start in zip(group,audit.TEST,strict=True):
                audit.check_run(e,method,cond,start,fit)
        matched = imitation(runs["teacher"],fit,pairs,eight)
        closed = {method:feedback(group) for method,group in runs.items()}
        paired_tests = {}
        for a,b in combinations(m.POLICIES,2):
            fore = None
            if "continuous" not in (a,b):
                fore = paired(*([s["errors"][k] for s in matched["per_start"]] for k in (a,b)),0)
            move = paired(*([s["measure"]["rms"] for s in closed[k]["per_start"]] for k in (a,b)),1e-10)
            equal = sum(same_trajectory(x,y) for x,y in zip(runs[a],runs[b],strict=True))
            if ({a,b}<={"bound","information","error","majority"} or {a,b}=={"mode","zero"}):
                m.need(equal==12 and fore["ties"]==move["ties"]==12 and
                       matched["action_differences"][matched["methods"].index(a)][matched["methods"].index(b)]==0,
                       "identical learned functions")
            paired_tests[a+"/"+b] = dict(matched=fore,physical=move,equal_paths=equal,
                                          same_order=fore["order"]==move["order"] if fore else None)
        report["evaluation"][cond] = dict(matched=matched,physical=closed,comparisons=paired_tests,
                                           mirror={name:mirrors(group) for name,group in runs.items()})
    for key in m.POLICIES:
        report["drop_mask"][key] = gap_comparison(bank["drop"][key],bank["mask"][key])
    return report
