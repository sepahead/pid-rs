from itertools import product
from math import log
def scores(v,k):
 a,b,c,d,e,f=v
 rows=(a+b+c,d+e+f)
 cols=(a+d,b+e,c+f)
 t=sum(v)/(6*k)
 r=0
 for i,y in enumerate(v):
  p=(rows[i//3]+cols[i%3]-y)/(4*k)
  if y:r+=y*log(p/t)
  if k-y:r+=(k-y)*log((1-p)/(1-t))
 return r/(6*k)
for k in range(2,31):
 top=[(0,None)]*6
 for a in range(1,k):
  for b in range(1,k):
   for j in range(1,min(b,k-a)):
    if a+j<=b: continue
    for c in range(1,k-1):
     for f in range(c+1,k):
      v=(a,b,c,a+j,b-j,f)
      w=(a+j,b-j,c,a,b,f)
      if len({2*a+j,2*b-j,c+f})!=3:continue
      if sum(v)>3*k:continue
      r=scores(v,k); s=scores(w,k)
      if r*s>=0:continue
      same=(2*a-k)*(2*(a+j)-k)>0 and (2*b-k)*(2*(b-j)-k)>0 and 2*c!=k and 2*f!=k
      nontie=(a+b+c)*2!=3*k and (a+b+f)*2!=3*k and k not in (2*a+j,2*b-j,c+f) and sum(v)!=3*k
      for idx,test in enumerate([True,same,same and nontie,same and nontie and min(v)*2<k<max(v)*2,sum(v)==3*k,same and sum(v)==3*k]):
       if test:top[idx]=max(top[idx],(min(abs(r),abs(s)),(v,r,s)))
 print(k,top,flush=True)
