"""Exercise the actual direct counter at interval boundaries with explicit test events."""
from __future__ import annotations

from pathlib import Path
import sys
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parent))
import challenge
import direct
import model as m


class Table:
    """A synthetic recorder for adverse tests. This is never used in data collection."""

    def __init__(self, emissions):
        self.events = emissions
        self.step = 0

    def get(self, name):
        if name=="n_events":
            return len(self.events[self.step])
        m.need(name=="events","recorder field")
        return {"times":[t for t,_ in self.events[self.step]],"senders":[s for _,s in self.events[self.step]]}


class Eight:
    def tolist(self):
        return list(range(11,19))

    def set(self,I_e):
        self.current=I_e

    def get(self,field):
        m.need(field=="I_e","drive field")
        return self.current


class Events:
    """Feed explicit event records through direct.replay without starting a neural simulator."""
    class VerbosityLevel:
        WARNING=1

    def __init__(self,events):
        self.__version__=next(k for k,(py,_) in m.ENGINES.items() if py==sys.version.split()[0])
        self.recorder=Table(events)

    def ResetKernel(self):
        self.recorder.step=0

    def SetKernelStatus(self,values):
        self.status=values

    def GetKernelStatus(self,k):
        return dict(self.status,biological_time=20*self.recorder.step,min_delay=1.)[k]

    def Create(self,model,*args,**kwargs):
        return Eight() if model=="iaf_psc_alpha" else self.recorder

    def Connect(self,*args,**kwargs):
        pass

    def Simulate(self,dt):
        m.need(dt==20,"test clock")
        self.recorder.step+=1


def exercise(raw):
    steps = [[]]+[[(time,sender) for time,sender in raw if time<=20*k] for k in range(1,301)]
    synthetic=Events(steps)
    with patch.dict(sys.modules,{"nest":synthetic}):
        return direct.replay(synthetic.__version__,[[0.]*8]*300)


def controls():
    valid=[(.1,11),(19.,12),(19.1,13),(20.,14),(39.,15),(39.1,16),(5999.,17),(5999.1,18)]
    result=exercise(valid)
    expected=[[0]*8 for _ in range(300)]
    expected[0][0:2]=[1,1]
    expected[1][2:5]=[1,1,1]
    expected[2][5]=1
    expected[-1][6]=1
    m.need(result["counts"]==expected and result["received"]==8 and
           result["pending"]==[2,1]+[0]*297+[1],"boundary intervals")
    for faults in ([(0.,11)],[(0.123,11)],[(19.,11),(19.,11)]):
        challenge.reject("sender or time",lambda:exercise(faults))
    moved=exercise([(.1,12),*valid[1:]])
    m.need(moved["events_sha256"]!=result["events_sha256"] and moved["counts"]!=result["counts"],
           "wrong sender")
    earlier=exercise([(.2,11),*valid[1:]])
    m.need(earlier["events_sha256"]!=result["events_sha256"] and earlier["counts"]==result["counts"],
           "counts do not identify all times")
    return result["events_sha256"]


if __name__=="__main__":
    print(controls())
