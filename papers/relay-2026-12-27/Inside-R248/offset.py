"""All pass/fail tests below use integers or fractions, including cosine bounds.
The two positive test vectors are supplied. SciPy can propose new ones.
"""
from math import comb,factorial
from fractions import Fraction as Q
from pathlib import Path
import sys,json
W=242
b=[comb(256,128-i) if i<=128 else 0 for i in range(W)]
# Square the unscaled compressed kernel by displacing both indices.
B=[[0]*W for _ in range(W)]
for j in range(W):
    B[0][j]=B[j][0]=sum(b[k]*b[abs(k-j)] for k in range(W))
for i in range(1,W):
    for j in range(1,W):
        B[i][j]=B[i-1][j-1]+b[i]*b[j]-b[W-i]*b[W-j]
for i in range(0,W,11):
    for j in range(0,W,13):
        assert B[i][j]==sum(b[abs(k-i)]*b[abs(k-j)] for k in range(W))
def propose(d):
    import numpy as np
    from scipy.linalg import eigh
    a=np.array(B,dtype=float)/2.**512
    k=np.arange(W)
    M=a*np.cos(float(d)*np.subtract.outer(k,k))
    v=eigh(M,subset_by_index=[W-1,W-1])[1][:,0]
    return [round(abs(x)*10**16) for x in v]
def enclosure(x,s):
    assert 0<=x<=1
    a=sum((-1)**i*x**(2*i)/factorial(2*i) for i in range(8))
    z=a+x**16/factorial(16)
    l=a*s//1
    u=-((-z*s)//1)
    assert 0<l<=u<=s
    return l,u
def check(d,v):
    assert len(v)==W and all(type(x) is int and x>0 for x in v)
    s=10**19
    cos=[enclosure(j*d,s) for j in range(W)]
    assert all(k>=0 for row in B for k in row)
    D=s*2**512
    r=10**12
    lows=[];ups=[]
    for i,row in enumerate(B):
        low=sum(a*cos[abs(i-j)][0]*v[j] for j,a in enumerate(row))
        up=sum(a*cos[abs(i-j)][1]*v[j] for j,a in enumerate(row))
        lows.append(low*r//(D*v[i]))
        ups.append(-((-up*r)//(D*v[i])))
    return min(lows),max(ups)
if __name__=="__main__":
    make="--propose" in sys.argv
    vec={} if make else json.loads(Path(__file__).with_name("offsets.json").read_text())
    for m in [903504,903505]:
        d=Q(m,10**9)
        if make:vec[str(m)]=propose(d)
        lo,hi=check(d,vec[str(m)])
        assert lo<=hi
        if m==903504: assert lo>990000000000
        if m==903505: assert hi<990000000000
        print(f"Offset up to {m} nanoradians. Optimal worst-case acceptance lies in [0.{lo:012d}, 0.{hi:012d}].")
    print("One fixed unknown phase offset per trip. Paired apertures of 242 sites. 256 ticks.")
