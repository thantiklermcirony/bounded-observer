"""Exact integer checks with pair Hamiltonians 2 g SWAP (scalar shifts cancel).
Floating point example at the end diagonalizes both pointer branches."""
from fractions import Fraction as Q
from math import factorial
import numpy as np

def swap(n,a,b):
    axes=list(range(n))
    axes[a],axes[b]=axes[b],axes[a]
    return np.eye(2**n,dtype=np.int64).reshape((2,)*2*n).transpose(axes+list(range(n,2*n))).reshape((2**n,)*2)

def rig(g):
    n=len(g)+1
    G=sum(2*x*(swap(2*n,i,i+1)+swap(2*n,n+i,n+i+1)) for i,x in enumerate(g))
    F=[swap(2*n,j,n+j) for j in range(n)]
    return G,F

def moments(G,F,B,mu,lam,k):
    # Multiply the skew generator by i for integer arithmetic.
    h=G+lam*B
    X=np.eye(len(G),dtype=np.int64)
    ans=[Q(1)]
    for j in range(k):
        # Every row/column has small absolute sum. Check products and squares.
        assert int(abs(X).max())<10**12 and int((abs(h)+abs(mu*F)).sum(axis=1).max())<100
        X=(h+mu*F)@X-X@(h-mu*F)
        assert int(abs(X).max()) < 10**9
        ans.append(Q(sum(map(int,(X*X).ravel())),len(X)))
    return ans

def trial(G,F,B,mu,lam,t):
    h=G+lam*B
    x,V=np.linalg.eigh(h+mu*F)
    y,W=np.linalg.eigh(h-mu*F)
    return np.sum((V.T@W)**2*np.cos(t*(x[:,None]-y)))/len(h)

tested=0
for g in [(1,),(-2,),(1,2),(-1,2),(2,-1),(1,-2,1)]:
    G,Fs=rig(g)
    r=len(g)
    mass=Q(3,4)*8**r*int(np.prod(g))**2*(2 if r==1 else 1)
    for side in (0,-1):
        F,B=Fs[side],Fs[-1-side]
        a,b=((1,2) if side==0 else (2,1))
        V=[moments(G,F,B,a,u,r+2) for u in (-b,0,b)]
        contrast=[(x+z)/2-y for x,y,z in zip(*V)]
        assert not any(contrast[:-1])
        assert contrast[-1]==16*a*a*b*b*mass
        # Oriented local bias. The unknown edge has a sign.
        local=[moments(G,F,F,a,u,3) for u in (-a,a)]
        diff=[x-y for x,y in zip(local[1],local[0])]
        assert not any(diff[:-1])
        assert -diff[-1]/factorial(6)==Q(16,15)*a**3*g[side]**3
        # Recover the quadratic coefficient from two nonzero amplitudes for k=2.
        Y=[moments(G,F,B,m,0,2)[2] for m in (1,2)]
        assert (16*Y[0]-Y[1])/12 == 4*(4*3*g[side]**2)
        tested+=1
    print("bonds",g,"distance",r,"mass",mass,"last sign coefficient", -diff[-1]/factorial(6))
print("Exact remote, local sign and return tests",tested)

G,Fs=rig((1,2))
for a,b,F,B in [(1,2,Fs[0],Fs[-1]),(2,1,Fs[-1],Fs[0])]:
    target=16*a*a*b*b*192/factorial(8)
    for t in (0.16,0.1,0.06,0.04):
        delta=(trial(G,F,B,a,b,t)+trial(G,F,B,a,-b,t))/2-trial(G,F,B,a,0,t)
        odd=trial(G,F,F,a,a,t)-trial(G,F,F,a,-a,t)
        print("probe",a,"delay",t,"remote/t^8",format(delta/t**8,".5f"),
              "odd/t^6",format(odd/t**6,".5f"))
    assert abs(delta/t**8/target-1)<.03 and abs(odd/t**6/(16/15*a**6)-1)<.03
print("Reference remote limit",Q(16*4*192,factorial(8)))
