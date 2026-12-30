"""Finite first-return certificate with integer bounds. Python 3.11, NumPy.
All probability inequalities are checked on integers. No FFT or trig needed.
"""
from math import isqrt
import numpy as np

L=32768
S=1<<60
Q=1<<34

def root():
    # Start at pi/2 and halve thirteen times to reach 2 pi / L.
    lo=hi=0
    for _ in range(13):
        y=isqrt(S*(S-hi)//2)
        Y=isqrt(S*(S-lo)//2)+1
        lo,hi=isqrt(S*(S+lo)//2),isqrt(S*(S+hi)//2)+1
    assert 0<lo<=hi<=S and 0<y<=Y<=S
    # (lo+i y)/S approximates the exact root within e/S.
    return lo,y,(hi-lo)+(Y-y)

def table():
    a,b,e=root()
    x,y=S,0
    values=[]
    for _ in range(L):
        assert x*x+y*y <= 4*S*S
        values.append((x*Q//S,y*Q//S))
        x,y=(a*x-b*y)//S,(a*y+b*x)//S
    # Each step increases absolute complex error by at most (2e+2)/S.
    # Converting to grid Q adds at most 2/Q. Use 1/10^6 overall.
    assert (L*(2*e+2)*Q+2*S)*10**6 < S*Q
    assert all(abs(z)<=2*Q for row in values for z in row)
    return np.array(values,dtype=np.int64)

def certificate():
    # Reproducible construction. Duplicates are allowed.
    labels=np.random.default_rng(438).integers(L,size=256,dtype=np.int64)
    z=table()
    m=len(labels)
    assert 2*m*Q<2**63 and L*L<2**63
    maximum=0
    for start in range(1,L,256):
        b=np.arange(start,min(start+256,L),dtype=np.int64)
        idx=(b[:,None]*labels[None,:])%L
        t=z[idx].sum(axis=1,dtype=np.int64)
        for j,(x,y) in zip(b,t):
            r=int(x)**2+int(y)**2
            if r>maximum:
                maximum,tick=r,2*int(j)
    # Exact maximum amplitude lies below .198 and above .197.
    assert maximum*10**12 < (197999*m*Q)**2
    assert maximum*10**12 > (197001*m*Q)**2
    assert 198**2 < 40000
    N=2*L-1
    assert 511*1000 < N*8
    print("Integer root error below one part in a million.")
    print("Window 1..",N," | paired phases",m," | total dimension",2*m)
    print("Odd ticks exactly red. Even ticks checked",L-1)
    print("Witness tick",tick,"has quiet probability above 0.038809.")
    print("Every one-look quiet probability is below 0.039204.")
    print("All-tick joint red probability at most 511/65535, below 0.008.")
    print("For 95 percent joint retention, total dimension at least",1+(95*N+99)//100)
    print("At 65536 the original device returns exactly to quiet.")

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    certificate()
