"""Two-reading intervention as one clocked reversible program."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
from math import sqrt, pi, log2
import numpy as np
from scipy.linalg import expm
from history import time_left

def bit_flip(v,c):
    return v^int(c) if v<2 else v

def gate(i,state,inverse=False):
    h,c,e1,e2,f,w,d,y,z,m,s=state
    if i==1:
        y=bit_flip(y,(h==1)^(e1==0))
    if i==2:
        m=(m+(-1 if inverse else 1)*y)%6
    if i==3:
        if w==1: m=(2,5,0,3,4,1)[m]
        if w==2: m=(4,3,2,1,0,5)[m]
    if i==4:
        proposal=((m==1)^(f==0)) if m in (0,1) else (c==1) if m in (2,5) else (m==4)
        src=proposal if d==1 else h==1
        z=bit_flip(z,src^(e2==0))
    if i==5:
        s=bit_flip(s,y==z)
    return h,c,e1,e2,f,w,d,y,z,m,s

def run(seed,w,d):
    initial=(*seed,w,d,0,0,0,0)
    x=initial
    for i in range(1,6):
        x=gate(i,x)
    saved=x
    for i in reversed(range(1,6)):
        x=gate(i,x,True)
    assert x==initial
    assert saved[:7]==initial[:7] and saved[-1]==int(saved[7]==saved[8])
    return saved

def H(p):
    return -sum(float(t)*log2(float(t)) for t in (p,1-p) if t>0)

def information(p,q):
    return H((p+q)/2)-(H(p)+H(q))/2

if __name__=="__main__":
    seeds=list(product(range(2),range(2),range(5),range(5),range(5)))
    assert len(seeds)==500
    print('instruction, fixed count, feedback count, fixed match, feedback match, success, setting information (bits)')
    for w,label in enumerate(['keep','erase','opposite']):
        laws=[]
        counts=[]
        for d in (0,1):
            out=[run(seed,w,d) for seed in seeds]
            assert len(set(out))==len(seeds)
            laws.append(Counter(x[7:9] for x in out))
            counts.append(sum(x[-1] for x in out))
            assert all(laws[-1][(y,z)]==laws[-1][(1-y,1-z)] for y,z in laws[-1])
        if w==0:assert laws[0]==laws[1]
        p,q=(F(n,len(seeds)) for n in counts)
        assert p==F(17,25) and q==[p,F(1,2),F(1,5)][w]
        print(label,*counts,p,q,(1+p-q)/2,'%.9f'%information(p,q))
    L=5
    omega=4/(L+1)
    T=pi/omega
    R=11+L*omega/2
    hops=[omega*sqrt((j+1)*(L-j))/2 for j in range(L)]
    K=np.diag(hops,1)+np.diag(hops,-1)+omega*L/2*np.eye(L+1)
    assert abs(np.linalg.eigvalsh(K)[0])<1e-12 and max(hops)==1
    assert np.max(abs(np.linalg.eigvalsh(K)-omega*np.arange(6)))<1e-12
    assert abs(abs(expm(-1j*T*K)[-1,0])**2-1)<1e-12
    eta=time_left(R)
    assert eta>T
    print('tested',6*len(seeds),'histories, including reversal')
    print('data energy, clock energy, total, transfer, horizon: 11 %.9f %.9f %.9f %.9f'%(R-11,R,T,eta))
