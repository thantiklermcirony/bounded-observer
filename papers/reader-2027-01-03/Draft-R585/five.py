"""Five probes, exact parity contrast, timing tolerance and randomized histories."""
from fractions import Fraction as F
from itertools import product
from math import pi, log, comb
import numpy as np
from chain import path,system,near

def data():
    H,U=system(path(5))
    E,Q=np.linalg.eigh(H)
    g=np.exp(-.01*E);g/=g.sum()
    G=(Q*g)@Q.T
    Z=np.diag([(-1.)**i.bit_count() for i in range(32)])
    L=G-3*Z/128
    assert np.linalg.eigvalsh(L).min()>0
    return E,Q,H,U,Z,G,L

def evolve(E,Q,t):
    return (Q*np.exp(-1j*t*E))@Q.T
def det(times):
    n=len(times)
    V=np.exp(2j*pi*np.outer(times,np.arange(n))/n)/np.sqrt(n)
    return abs(np.linalg.det(V))**2

def law(E,Q,times,rho):
    # Unnormalized post-measurement branches for every binary string.
    seq=[rho];last=0.
    for t in times:
        U=evolve(E,Q,t-last);last=t
        a=[]
        for f in seq:
            g=U@f@U.conj().T
            for b in (0,1):
                x=np.zeros_like(g);x[b::2,b::2]=g[b::2,b::2];a.append(x)
        seq=a
    return np.array([np.trace(f).real for f in seq])

def tail(n,k,p):
    a,b=p.numerator,p.denominator
    return F(sum(comb(n,i)*a**i*(b-a)**(n-i) for i in range(k,n+1)),b**n)

def rule(lo,hi):
    for n in range(1,160):
        for k in range(int(lo*n),int(hi*n)+2):
            a,b=tail(n,k,lo),1-tail(n,k,hi)
            if max(a,b)<F(1,100):
                print("trials, threshold",n,k,"bounds",f"{float(a):.10f} {float(b):.10f}")
                return
    raise AssertionError("No threshold")
def main():
    rng=np.random.default_rng(58513)
    E,Q,H,U,Z,G,L=data()
    odd=np.where(Z.diagonal()<0)[0]
    for rho in (G,L):
        en=np.trace(H@rho)
        w=en-E@np.linalg.eigvalsh(rho)[::-1]
        print("energy, work, min population",f"{en:.9f} {w:.9f} {np.linalg.eigvalsh(rho).min():.9f}")
    ev=[]
    for times in [np.arange(5),2*np.arange(5),5*np.arange(5)]+[np.sort(rng.uniform(0,25,5)) for _ in range(80)]:
        f=law(E,Q,times,G);g=law(E,Q,times,L)
        near(f-g,np.diag(Z)*(3/128)*det(times))
        if len(ev)<3:
            print("spacing, determinant², odd prob G and L",times[1],f"{det(times):.9f} {sum(f[odd]):.9f} {sum(g[odd]):.9f}")
        ev.append(g)
    # Unrestricted local Kraus words: span all ancilla matrix entries
    # by comparing complex matrix units on the two histories independently.
    count=0
    for length in range(1,5):
        for _ in range(120):
            a=b=np.eye(32)
            for t in rng.uniform(0,500,length):
                W=evolve(E,Q,t)
                X,Y=rng.normal(size=(2,2,2))+1j*rng.normal(size=(2,2,2))
                a=np.kron(np.eye(16),X)@W@a/np.linalg.norm(X)
                b=np.kron(np.eye(16),Y)@W@b/np.linalg.norm(Y)
            near(np.trace(a@Z@b.conj().T),0)
            count+=1
    print("General complex path pair controls",count)
    print("minimum determinant² for 32 corners of the timestamp box")
    for eps in [0,.01,.05,.1,.2,.3]:
        x=min(det(np.arange(5)+eps*np.array(signs)) for signs in product([-1,1],repeat=5))
        print(eps,f"{x:.10f}")
    print("TV bound to uniform via spectrum",f"{.01*np.linalg.norm(1+2*pi*np.arange(5)/5)/4:.8f}")
    rule(F(1,2),F(87499,100000))
    rule(F(54,100),F(77,100))
if __name__=='__main__':main()
