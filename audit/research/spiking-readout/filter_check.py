"""Independent scalar filter for this diagonal, equal-variance, single-track simulation."""
from __future__ import annotations

from collections import Counter
from copy import deepcopy
from math import isfinite
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import model as m

TOLERANCE = 1e-10


def derive(episode):
    x = float(episode["x"])
    v = float(episode["v"])
    sensor_loss = episode["condition"] == "drop"
    track = 0
    misses = 0
    innovation = None
    projected = [(x,v)]
    projected.extend((row[6],row[7]) for row in episode["rows"])
    # The position and speed are a priori uncorrelated at birth.
    pos, vel, a, b, d = (None,)*5
    for k,(truth,speed) in enumerate(projected):
        observe = not sensor_loss or not any(start <= k < start+10 for start in (40,110,180))
        if pos is None:
            if observe:
                pos, vel = truth, speed
                a,b,d = .01,0.,400.
                track += 1
                misses = 0
            yield [pos,vel,0 if observe else -2], None
            continue
        pos += vel/50
        a, b, d = a+b/25+d/2500+.002, b+d/50, d+.02
        m.need(a>0 and d>0 and a*d>b*b,"filter prediction covariance")
        if not observe:
            misses += 1
            if misses == 5:
                pos = vel = None
                yield [None,None,-2], None
            else:
                yield [pos,vel,-1], None
            continue
        misses = 0
        residual = truth-pos
        variance = a+.01
        nis = residual*residual/variance
        m.need(nis < 11.345, "outside association threshold")
        innovation = residual,variance,nis
        pos += a*residual/variance
        vel += b*residual/variance
        # Schur complement. The simulator instead uses the Joseph update.
        a,b,d = .01*a/variance, .01*b/variance, d-b*b/variance
        m.need(a>0 and d>0 and a*d>b*b,"filter correction covariance")
        yield [pos,vel,track], innovation


def delta(x,y,what,stats):
    m.need(type(x) in (int,float) and isfinite(x) and abs(x-y)<=TOLERANCE,what)
    stats[what]=max(stats.get(what,0.),abs(x-y))


def numeric(estimate, predicted, stats):
    pos,vel,mark = predicted
    x,v,tag = estimate
    m.need(type(tag) is int and tag==mark,"track state")
    if mark==-2:
        m.need(x is None and v is None,"deleted values")
    else:
        delta(x,pos,"filter position",stats)
        delta(v,vel,"filter velocity",stats)


def sample_check(raw, expected, stats):
    if expected is None:
        m.need(raw is None,"extra innovation")
        return
    m.need(raw is not None, "lost innovation")
    r,s,z = expected
    for i,obs in enumerate(raw["innovation_m"]):
        delta(obs,r if i==0 else 0.,"innovation",stats)
    mat = raw["innovation_covariance_m2"]
    m.need(len(mat)==len(raw["innovation_m"])==3 and all(len(row)==3 for row in mat), "innovation shape")
    for i,row in enumerate(mat):
        for j,c in enumerate(row):
            delta(c,s if i==j else 0.,"innovation covariance",stats)
    delta(raw["nis"],z,"squared normalized innovation",stats)


def verify(e, raw=None):
    stats = {}
    counts = Counter()
    estimates = [row[:3] for row in e["rows"]]+[e["final"]]
    if raw is not None:
        m.need(len(raw)==301, "observation roster")
    for k,(observed,(value,innovation)) in enumerate(zip(estimates,derive(e),strict=True)):
        numeric(observed,value,stats)
        counts[value[2]] += 1
        if raw is not None:
            sample_check(raw[k],innovation,stats)
    m.need(len(estimates)==301,"filter length")
    expected = ({0:4,-1:12,-2:18,1:39,2:59,3:59,4:110} if e["condition"]=="drop" else {0:1,1:300})
    m.need(dict(counts)==expected,"update counts")
    return stats


def controls(e, raw):
    from challenge import reject
    verify(e,raw)
    failures=[]
    for field,i,reason in (("innovation_m",0,"innovation"),
                           ("innovation_covariance_m2",1,"innovation covariance"),
                           ("nis",0,"squared normalized innovation")):
        wrong = deepcopy(raw[1])
        if field=="innovation_m":
            wrong[field][i] += 1e-5
        elif field=="nis":
            wrong[field] += 1e-5
        else:
            wrong[field][i][i] += 1e-5
        failures.append(reject(reason, lambda:verify(e,[raw[0],wrong,*raw[2:]])))
    for k,field in ((0,1),(1,0),(2,1),(300,1)):
        altered = deepcopy(e)
        if k==300:
            altered["final"][field] += .001
        else:
            altered["rows"][k][field] += .001
        failures.append(reject("filter velocity" if field else "filter position", lambda:verify(altered)))
    if e["condition"]=="drop":
        for start in (40,110,180):
            for k in (start-1,start,start+3,start+4,start+9,start+10,start+11):
                altered = deepcopy(e)
                altered["rows"][k][2] += 1
                failures.append(reject("track state",lambda:verify(altered)))
            altered = deepcopy(e)
            altered["rows"][start][0] += .01
            failures.append(reject("filter position",lambda:verify(altered)))
    m.need(len(failures)==(31 if e["condition"]=="drop" else 7),"all filter controls")
    return dict(Counter(failures))
