"""Spin correlators at two independent volumes. Gap and scale-free ratio checks."""
import numpy as np, json
from pathlib import Path
from scipy.optimize import brentq
from clusters import plan
from double import plan as doubled
from scale import gaps
def read(path,design):
    rows=[json.loads(s) for s in Path(path).read_text().splitlines()]
    assert [tuple(p) for p,d,l in rows]==list(design)
    for p,d,l in rows:
        assert np.shape(l)==(p[6],8) and np.array_equal(d,[0]+[round(p[3]*k/2) for k in range(1,7)])
    return [rows[i:i+8] for i in range(0,len(rows),8)]
def extract(row,k=2,cut=slice(None)):
    (M,T,*_),d,a=row
    c=np.array(a)[cut,1:].mean(0)
    i,j=k,k+3
    ratio=c[i]/c[j]
    def fun(u):
        return np.cosh(u*(T/2-d[i])/M)/np.cosh(u*(T/2-d[j])/M)-ratio
    return brentq(fun,.001,25)
def dist(g,k=2,cut=slice(None)):
    return np.array([extract(row,k,cut) for row in g])
def stats(z):
    return np.array([z.mean(),z.std(ddof=1)/np.sqrt(len(z))])
def measurements():
    r1=read('clusters.txt',plan())
    r2=read('double.txt',doubled())
    out={}
    for a,b in zip(r1,r2):
        (M,T,F,xi,*_),_,_=a[0]
        assert b[0][0][0]==2*M
        short,long=stats(dist(a)),stats(dist(b))
        val=8*short[0]/long[0]
        se=val*np.hypot(short[1]/short[0],long[1]/long[0])
        out[M]=(xi,short,long,val,se,a,b)
    return out
def main():
    rows=measurements()
    sizes=[M/d[0] for M,d in rows.items()]
    theory=gaps(sizes+[2*x for x in sizes]+[4.,8.],20,120,24,240)
    print("M U4 se4 U8 se8 ratio se_ratio ref_ratio ref_U4 ref_U8")
    for i,(M,(xi,s,l,v,e,a,b)) in enumerate(rows.items()):
        print(M,*[f"{z:.6f}" for z in (*s,*l,v,e,8*theory[i]/theory[i+4],theory[i],theory[i+4])])
    print("exact nominal mL ratios (reference and older lattice value with reference denominator)")
    print(*(f"{8*x/theory[-1]:.6f}" for x in (theory[-2],4.132)))
    print("M early default late cold hot first_half second_half")
    for M,(xi,s,l,v,e,a,b) in rows.items():
        for group in [a,b]:
            z=dist(group)
            values=[dist(group,1).mean(),z.mean(),dist(group,3).mean(),z[::2].mean(),z[1::2].mean(),
                    dist(group,2,slice(0,6)).mean(),dist(group,2,slice(6,None)).mean()]
            print(group[0][0][0],*[f"{u:.6f}" for u in values])
if __name__=="__main__":main()
