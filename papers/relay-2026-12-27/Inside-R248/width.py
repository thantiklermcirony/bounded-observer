"""Exact integer certificates of the first widths meeting each target.
Run without options with the Python standard library. Optional --propose
uses SciPy to generate independent witness vectors in memory.
"""
import json,sys
from pathlib import Path
from math import comb
plans=[
    (16, (5,17,60),  (6,17,61)),
    (64, (9,33,119), (11,35,121)),
    (256,(17,65,238),(21,69,242)),
]
def col(n,w):
    return [comb(2*n,n-j) if j<=n else 0 for j in range(w)]
def propose(n,w):
    from scipy.linalg import toeplitz,eigh
    m=toeplitz([c/4**n for c in col(n,w)])
    x=eigh(m,subset_by_index=[w-1,w-1])[1][:,0]
    return [round(abs(z)*10**15) for z in x]
def bound(n,w,v):
    assert len(v)==w and all(type(x) is int and x>0 for x in v)
    c=col(n,w)
    a=[sum(c[abs(i-j)]*v[j] for j in range(w)) for i in range(w)]
    d=4**n
    s=10**9
    lo=min(z*s//(q*d) for z,q in zip(a,v))
    hi=max(-((-z*s)//(q*d)) for z,q in zip(a,v))
    assert all(lo*d*q<=z*s<=hi*d*q for z,q in zip(a,v))
    return lo,hi
if __name__=="__main__":
    path=Path(__file__).with_name("vectors.json")
    make="--propose" in sys.argv
    vec={} if make else json.loads(path.read_text())
    def certify(n,w):
        key=f"{n}/{w}"
        if make:vec[key]=propose(n,w)
        return bound(n,w,vec[key])
    print("Ticks   Receiver    Goal   First W   Upper at W-1   Lower at W")
    for t,full,pair in plans:
        for e,row in enumerate([full,pair],start=1):
            n=t//e
            for goal,w in zip([50,90,99],row):
                _,a=certify(n,w-1)
                b,_=certify(n,w)
                s=10**(9*e)
                assert 100*a**e<goal*s<=100*b**e
                top=-((-a**e*10**8)//s)
                low=b**e*10**8//s
                assert top<goal*10**6<=low
                name='whole' if e==1 else 'paired'
                print(f"{t:5d}   {name:9s} {goal:3d}%   {w:5d}        0.{top:08d}     0.{low:08d}")
    print("18 adjacent-width pairs passed integer tests.")
