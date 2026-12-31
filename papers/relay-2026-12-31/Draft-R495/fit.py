"""Floating-point concave value iteration, followed by a separate rational certificate."""
import numpy as np
from math import sqrt
c=1/sqrt(5);p=(1-c)/2;q=1-p

def mesh(n):
    s=(np.arange(n+1,dtype=float)/n)**4/2
    return np.r_[s,1-s[-2::-1]]

def apply(S,h):
    # evaluate each decision by bisection of the derivative over d
    slopes=np.diff(h)/np.diff(S)
    assert max(np.diff(slopes))<1e-3
    cuts=h[:-1]-S[:-1]*slopes
    def ix(u):
        return np.clip(S.searchsorted(u,side='right')-1,0,len(slopes)-1)
    def best(P):
        A=P*S+(1-P)*(1-S)
        cap=2*c*np.sqrt(S*(1-S))
        lo=np.zeros_like(S)
        hi=cap.copy()
        for _ in range(48):
            d=(lo+hi)/2
            sign=2+cuts[ix(A/(1+d))]-cuts[ix(A/(1-d))]>0
            lo=np.where(sign,d,lo);hi=np.where(sign,hi,d)
        d=(lo+hi)/2
        return d+sum((1+sig*d)/2*np.interp(A/(1+sig*d),S,h) for sig in [1,-1]),d
    v,d=best(p);w,e=best(q)
    return (v+w)/2,d,e
def fit(n):
    S=mesh(n)
    h=np.zeros_like(S)
    for it in range(28):
        V,d,e=apply(S,h)
        if np.ptp(V-h)<1e-9:break
        h=(V+V[::-1])/2-V[n]
    assert np.ptp(V-h)<1e-7
    return S,h,d,e
def propose(n=2000):
    s,h,d,e=fit(n)
    return [[round(float(col[j])*1e16) for col in [h,d,e]] for j in range(n+1)]
if __name__=='__main__':
    import json
    from pathlib import Path
    rows=propose()
    given=json.loads(Path(__file__).with_name("potential.json").read_text())
    assert len(rows)==len(given)==2001
    assert max(abs(a-b) for r,t in zip(rows,given) for a,b in zip(r,t))<10**9
    print("Floating-point proposal within 1e-7 of the recorded values. Use certify.py for bounds.")
