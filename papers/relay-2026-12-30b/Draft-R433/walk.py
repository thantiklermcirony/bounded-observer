"""Tiny exhaustive path recursion, direct matrix propagation, and trial budgets."""
import math
from fractions import Fraction as F
from itertools import product
from functools import reduce
from collections import defaultdict
import numpy as np
from scipy.linalg import expm

I,X,Y,Z=np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])
def mat(s):
    return reduce(np.kron,[I if p=="I" else {"X":X,"Y":Y,"Z":Z}[p] for p in s])
def pauli(a,b):
    out=""
    sign=1j
    for r,s in zip(a,b):
        if r==s:
            out+="I"
        elif r=="I" or s=="I":
            out+=s if r=="I" else r
        else:
            out+=next(x for x in "XYZ" if x!=r and x!=s)
            sign*=1j if r+s in ("XY","YZ","ZX") else -1j
    return out,int(sign.real)

def step(v,terms,j,J):
    out=defaultdict(F)
    for R,mass in v.items():
        assert sum(c!="I" for c in R)<=j+1
        live=F(0)
        for P,k in terms.items():
            S,sign=pauli(P,R)
            if not sign:
                continue
            prob=abs(k)/(J*(j+1))
            live+=prob
            out[S]+=mass*prob*sign*(1 if k>0 else -1)
        assert live<=1
    return {k:v for k,v in out.items() if v}

def op(v):
    return sum((float(a)*mat(P) for P,a in v.items()),np.zeros((8,8),complex))

def norm(a):
    return np.linalg.norm(a)/np.sqrt(len(a))

def main():
    strings=["I"*i+a+"I"*(2-i) for i in range(3) for a in "XYZ"]
    terms={"XXI":F(1,2),"YZI":F(-1,3),"IZZ":F(1,4),"ZIX":F(-1,2),"IIY":F(1,3)}
    J=max(sum(abs(k) for P,k in terms.items() if P[i]!="I") for i in range(3))
    h=1/(4*float(J))
    K=op(terms)
    H=np.kron(K,I)+.8*mat("YYYZ")+17*mat("IIIX")
    F0=0.5
    C=-math.log1p(-F0)/F0
    depth=12
    t,p=np.polynomial.legendre.leggauss(64)
    times=(t+1)*h/2
    p=p/2
    path=np.zeros((len(times),len(strings)))
    direct=np.zeros_like(path)
    evo=[expm(1j*r*H) for r in times]
    cand=[expm(1j*r*K) for r in times]
    for idx,P in enumerate(strings):
        A=mat(P)
        v={P:F(1)}
        curr=A
        table=[]
        for d in range(depth+1):
            B=op(v)
            assert norm(B-curr)<1e-12
            table.append(B)
            v=step(v,terms,d,J)
            curr=1j*(K@curr-curr@K)/(2*float(J)*(d+1))
        for i,(r,U,V) in enumerate(zip(times,evo,cand)):
            act=U@np.kron(A,I)@U.conj().T
            direct[i,idx]=np.vdot(act,np.kron(V@A@V.conj().T,I)).real/16
            for d,M in enumerate(table):
                mass=F0**d/((d+1)*C)
                density=(d+1)*(r/h)**d
                path[i,idx]+=C*mass*density*np.vdot(act,np.kron(M,I)).real/16
    qb=1-p@np.mean(direct,axis=1)
    observed=1-p@np.mean(path,axis=1)
    tail=F0**(depth+1)/((1-F0)*(depth+2))
    assert abs(observed-qb)<tail
    print("9 singleton starts x 13 depths checked by direct commutators.")
    print("Three active spins with a hidden spin, model deficit and capped path deficit")
    print(f"{qb:.10f}  {observed:.10f}")
    for T in [-1.7*h,.13*h,h,3*h]:
        U=expm(1j*T*H)
        V=expm(1j*T*K)
        limit=3*np.sqrt(3*qb)*max(1,abs(T/h))
        for S in product("IXYZ",repeat=3):
            A=mat(S)
            err=norm(U@np.kron(A,I)@U.conj().T-np.kron(V@A@V.conj().T,I))
            assert err<=limit+1e-12
    print("256 later string comparisons passed, including negative time.")
    for a in [1,1.5,3]:
        x=.001
        ratio=2*abs(np.sin(x*a/2))/(3*a*np.sqrt(2*(1-np.sinc(x/np.pi))/3))
        assert abs(ratio-1)<1e-6
        print(f"T/h={a:g}, one-spin sharpness ratio {ratio:.7f}")
    print(f"Fixed score multiplier {C:.7f}, mean depth plus one {2/C:.7f}")
    theta=.01/90
    count=lambda r:math.ceil(2*(C/r)**2*math.log(40))
    print("10 spins, h=T, error 0.1, 95 percent, conservative trial counts.")
    print("Ideal signed sampler",count(theta/2))
    print(f"Depth cap 12 bias allowance {tail:.9f}, capped count {count(theta/2-tail)}")
    assert tail<theta/2
    # Same target class and horizon. Use only n and J to upper bound the R432 constants.
    n=10
    g=math.pi/2
    kh=2*n/4
    mh=2*n*kh
    c=g*np.hypot(2+kh+g*mh,1)
    goal=(.1/c)**2
    d=1
    while 3*n*(1.5*d*d*2**(-d))**2*(1+(d+1)**2/4)>goal/4:
        d+=1
    trials=32*(78*n*d**4)**2*math.log(40)/goal**2
    print(f"R432 strict two-site universal bound, degree {d}, count {trials:.3e}")
    print("Different setting and analysis costs. No necessary trial count or measured speedup.")

if __name__=="__main__":
    main()
