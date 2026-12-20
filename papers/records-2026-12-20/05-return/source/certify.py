"""Finite precision certificates. Only the search for dual weights uses numpy.
Every weight is then rounded and checked by exact rational arithmetic.
"""
from fractions import Fraction as F
from math import comb
import csv
import numpy as np

cols=[(j,l) for j in range(3) for l in range(j-3,4-j)]
C=[comb(3,j) for j,l in cols]
rows=[(i,x) for i in range(3) for x in range(-5,6)]


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),F())


def bracket(a,p,geometry=False):
    den=2**p
    e=F(1,den)
    def amp(j,x):
        if j<0: return amp(-j,-x) # nominal data are real
        return F(round(den*a.get((j,x),0)),den)
    def err(j,x): return e*int(j!=0 and abs(x)<=abs(j))
    B=[[amp(j-i,x-l) for j,l in cols] for i,x in rows]
    b=[-amp(3-i,x) for i,x in rows]
    errvec=[err(3-i,x)+dot(C,[err(j-i,x-l) for j,l in cols]) for i,x in rows]
    # Exact constraints for a double root at y=z=1
    B+=[[1]*15,[j for j,l in cols],[l for j,l in cols]]
    b+=[-1,-3,0]
    errvec+=[0]*3
    def objective(L,offset):
        y=np.linalg.lstsq(np.array(B,float).T,L,rcond=None)[0]
        y=[F(round(float(v)*2**32),2**32) for v in y]
        rad=dot(C,[abs(q-dot(y,r)) for q,r in zip(L,zip(*B))])+dot(map(abs,y),errvec)
        center=offset+dot(y,b)
        return (center-rad,center+rad)
    yy=objective([j*(j-1) for j,l in cols],6)
    num=objective([-2*j*l for j,l in cols],0)
    assert yy[0]>0
    # tau is real. Re(-2 chi_yz)= tau Re(chi_yy)
    cand=[x/y for x in num for y in yy]
    tau=max(F(-1),min(cand)),min(F(1),max(cand))
    if not geometry: return tau
    zz=objective([l*(l-1) for j,l in cols],0)
    cand=[x/y for x in zz for y in yy]
    first=amp(1,1)-amp(1,-1)
    return (first-2*e,first+2*e),tau,(min(cand),max(cand))


def integrate(points,L=F(3,10)):
    # Piecewise nearest-node enclosures of the weighted integral.
    lo=hi=F()
    for i,(x,a,b) in enumerate(points):
        l=(points[i-1][0]+x)/2 if i else F()
        r=(points[i+1][0]+x)/2 if i+1<len(points) else F(1)
        def primitive(s):return s**3/3-x*s*s/2
        slack=L*(primitive(r)+primitive(l)-2*primitive(x))
        mass=(r*r-l*l)/2
        lo+=a*mass-slack
        hi+=b*mass+slack
    return lo*F(28,45),hi*F(28,45)


def getdata():
    data={}
    with open("source.csv") as f:
        for r in csv.DictReader(f):
            d=data.setdefault((int(F(r["eta"])),F(r["s"])),{})
            d[int(r["tick"]),int(r["site"])]=F(r["amplitude"])
    return data


def trim(x,sign):
    return int(sign*(x*10**9*sign//1))/10**9


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    data=getdata()
    out=[]
    for eta in (0,8):
        for p in [14,16,20,24]:
            pts=[(s,*bracket(a,p)) for (h,s),a in sorted(data.items()) if h==eta]
            lo,hi=integrate(pts)
            assert lo<=F(eta*4,625)<=hi
            print(eta,p,"work shortfall %",trim(100*lo,1),trim(100*hi,-1),
                  "first tau",trim(pts[0][1],1),trim(pts[0][2],-1))
            for s,a,b in pts:
                assert a<=b
                out.append([eta,p,str(s),trim(a,1),trim(b,-1),trim(100*lo,1),trim(100*hi,-1)])
                if p>=20 and eta: assert a>0 and lo>0
    with open("bounds.csv","w",newline="") as f:
        w=csv.writer(f)
        w.writerow("eta,bits,s,tau_lower,tau_upper,shortfall_pct_lower,shortfall_pct_upper".split(","))
        w.writerows(out)
    print("PASS  Rational enclosures with pointwise absolute amplitude error <= 2^(-bits).")
