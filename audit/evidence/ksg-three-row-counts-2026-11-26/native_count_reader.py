"""Read the fixed native wheel and calculate the geometry directly on three rows."""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from struct import pack,unpack
from zipfile import ZipFile
import json,math,sys
src=Path(sys.argv[1]);pub=Path(sys.argv[2])
native=json.loads((src/'binding-build-wheel-r2/RESULT.json').read_bytes())
def require(ok,msg):
    if not ok:raise ValueError(msg)
def h(b):return sha256(b).hexdigest()
package=src/'binding-build-wheel-r2';wheel=package/native['wheel'];mod=package/'extracted';direct={}
require(h(wheel.read_bytes())==native['wheel_sha256']=='860d42953cc2f58a5d42c6f4eb9bd401ef82bed48af3dba429c52b428eaed3ad','original wheel')
with ZipFile(wheel) as z:
    for n in z.namelist():
        if not n.endswith('/'):require(z.read(n)==(mod/n).read_bytes(),'installed '+n)
import subprocess
ref='89d2051396a5159feaa00569363ca72267c4ae44'
for name in ['Cargo.toml','Cargo.lock','crates']:
    require(subprocess.check_output(['git','-C',str(pub),'rev-parse',ref+':'+name])==
            subprocess.check_output(['git','-C',str(pub),'rev-parse',native['source']+':'+name]),'source '+name)
sys.path.insert(0,str(mod))
import numpy as np
import pid_core_rs as pid
require(Path(pid.__file__).resolve().is_relative_to(mod.resolve()),'module')
H=lambda v:sum((Fraction(1,z) for z in range(1,v+1)),Fraction(0))
def count(rows):
    out=[]
    for i,q in enumerate(rows):
        ds=[(abs(float(x)-q[0]),abs(float(y)-q[1])) for j,(x,y) in enumerate(rows) if j!=i]
        joint=list(map(max,ds));eps=min(joint)
        if eps<=0 or joint.count(eps)!=1:raise ValueError('nonunique positive kth boundary')
        cutoff=math.nextafter(eps,0.0); nx,ny=(sum(z[k]<=cutoff for z in ds) for k in range(2))
        require([nx,ny]==[sum(z[k]<eps for z in ds) for k in range(2)],'strict binary64 counts')
        out.append((eps,nx,ny,H(len(rows)-1)-H(nx)-H(ny)))
    return out
prov=dict(support_assertion='regular_full_dimensional_absolutely_continuous',preprocessing_description='Identity on both fixed scalar coordinates.',observation_model_description='Explicit finite software exercise. Regular continuous support is an API assumption; these coordinates do not establish it.',dependence_model_description='Fixed deterministic numerical inputs. No sample inference or population accuracy calculation.')
def report(rows):
    x=np.asarray([q[0] for q in rows],dtype=np.float64).reshape(-1,1)
    y=np.asarray([q[1] for q in rows],dtype=np.float64).reshape(-1,1)
    return pid.compute_mi_report(x,y,k=1,**prov)
rows=[(0.,0.),(1.,.5),(3.,4.)]
for label,sample in [('as_drawn',rows),('swapped',[(y,x) for x,y in rows])]:
    values=count(sample);result=report(sample);m=Fraction(sum(z[3] for z in values),len(values));diag=result.local_diagnostics
    def limits(x):return [x.min,x.median,x.max]
    require(float(m)==result.value_nats and m==Fraction(1,3),'actual full-sample mean')
    require(limits(diag.x_marginal_count)==sorted(z[1] for z in values) and limits(diag.y_marginal_count)==sorted(z[2] for z in values),'all three native count quantiles')
    direct[label]=dict(mean_exact=str(m),binary64=result.value_nats.hex(),anchor_counts=[list(x[:3])+[str(x[3])] for x in values],x_count_quantiles=limits(diag.x_marginal_count),y_count_quantiles=limits(diag.y_marginal_count))
require(direct['as_drawn']['anchor_counts'][0][:3]==[1.,0,1] and direct['swapped']['anchor_counts'][0][:3]==[1.,1,0],'counterexamples')
bad=[(0.,0.),(1.,.5),(.5,1.)]
try:report(bad)
except Exception as e:
    msg=str(e);require('tie' in msg.lower() or 'shell' in msg.lower(),('incompatible failure',msg));direct['tied_raw_error']={'class':type(e).__name__,'text':msg}
else:raise ValueError('nonunique shell was accepted')
eta=math.ulp(0.);prev=math.nextafter(eta,0.0);require(eta.hex()=='0x0.0000000000001p-1022' and pack('>d',prev)==bytes(8),'least-positive binary64 predecessor')
direct['smallest_positive_binary64']=dict(radius=eta.hex(),predecessor=prev.hex())
try:small=report([(0.,0.),(eta,eta)])
except Exception as e:
    direct['native_two_subnormal_rows']={'class':type(e).__name__,'text':str(e),'scope':'The native report refused the whole observation. The finite binary64 predecessor check and Rust unit test have separate scope.'}
else:
    require(small.value_nats==1.0 and small.local_diagnostics.joint_radius.min.hex()==eta.hex() and small.local_diagnostics.x_marginal_count.max==small.local_diagnostics.y_marginal_count.max==0,'two subnormal rows')
    direct['native_two_subnormal_rows']=dict(mean=small.value_nats.hex(),joint_radius=small.local_diagnostics.joint_radius.min.hex(),counts_at_both_rows=[0,0])
print(json.dumps(dict(source=ref,wheel=native['wheel_sha256'],rows=rows,k=1,results=direct),sort_keys=True,indent=2))
