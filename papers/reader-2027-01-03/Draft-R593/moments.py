"""Exact Taylor comparisons for a gas with equal energies. No fitting."""
from math import comb
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
from random import Random
import sys
import numpy as np
from closed import I,U,evolve
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'Draft-R592'))
from relation import rank

eye=np.array([[F(int(i==j)) for j in range(3)] for i in range(3)],dtype=object)
def dyad(x,y,z,r2=3):
    v=np.array([F(x),F(y),F(z)],dtype=object)
    return np.outer(v,v)*F(r2,sum(t*t for t in v))
def sources(r,sign):
    # Equatorial finite difference, completed to an isotropic second moment.
    N=2*r+1
    w=[(-1)**j*comb(N,j)*(1+j*j)**r for j in range(N+1)]
    s=F(4,3*(N+1))
    C=[(F(4,3),dyad(0,0,1))]
    for j in range(N+1):
        C.extend([(s*(1+sign*F(w[j],2*max(map(abs,w)))),dyad(1,j,0)),
                  (s,dyad(-j,1,0))])
    assert all(a>0 for a,_ in C) and sum(a for a,_ in C)==4
    assert (sum(A*w for w,A in C)==4*eye).all()
    return C

def invroot_next(z,R):
    k=len(z)
    # Coefficient of R z^2=1. The term containing z_k is removed.
    v=sum(R[k-a-b]*z[a]*z[b] for a in range(k) for b in range(min(k,k+1-a)))
    return -v*z[0]/2
def cm(X,Y,k):return sum(X[a]@Y[k-a] for a in range(k+1))
def jets(sources,n,order):
    # Independent reduction with inverse metric L and B, D.
    # Unit-mass streams, one resting controller, and energy 7 in opposed null beams.
    beam=dyad(*n,1)
    streams=sources+[(F(1),eye*0),(F(7),beam)]
    z=[[F(1,2)] for _ in sources]+[[F(1)],[F(1)]]
    energy=[[F(4)] for _ in sources]+[[F(1)],[F(1)]]
    L=[eye];B=[eye*F(4,3)];D=[F(1)];Q=[];theta=[]
    for k in range(order):
        theta.append(B[k].trace())
        dens=[w*sum(D[t]*a[k-t] for t in range(k+1)) for a,(w,M) in zip(z,streams)]
        Q.append(sum(M*w for w,(_,M) in zip(dens,streams)))
        x=cm(L,Q,k)+eye*(sum(dens[:-1])/2)
        B.append((x*F(1,3)-sum(B[t]*theta[k-t] for t in range(k+1)))*F(1,k+1))
        D.append(-sum(D[t]*theta[k-t] for t in range(k+1))/(k+1))
        L.append(cm(B,L,k)*F(-2,k+1))
        assert (L[-1]==L[-1].T).all()
        for i,(w,M) in enumerate(streams):
            energy[i].append((M*L[-1]).sum())
            z[i].append(invroot_next(z[i],energy[i]))
    return [sum(z[-1][j]*energy[-1][k-j] for j in range(k+1)) for k in range(order+1)]

def polynomials(d):
    return [(i,j,d-i-j) for i in range(d+1) for j in range(d+1-i)]
def angular(d,directions):
    cols=polynomials(d)
    table=[]
    for alpha in polynomials(d-2):
        row=[0]*len(cols)
        for j in range(3):
            v=list(alpha);v[j]+=2
            row[cols.index(tuple(v))]=1
        table.append(row)
    assert rank(np.array(table))==len(table)
    for a,b,c in directions[:2*d+1]:
        table.append([comb(d,i)*comb(d-i,j)*a**i*b**j*c**k for i,j,k in cols])
    assert rank(np.array(table))==len(cols)
    return len(cols)
def main():
    rng=Random(5931)
    dirs=[tuple(rng.randint(-5,5) for _ in range(3)) for j in range(21)]
    assert all(any(d) for d in dirs)
    print('Directions',dirs)
    for d in [4,6,8,10]:
        print('Degree',d,'directions',2*d+1,'with traces rank mod 1009',angular(d,dirs))
    n=(1,2,3)
    nn=dyad(*n,1)
    for r in range(1,5):
        A=sources(r,1);B=sources(r,-1)
        moments=lambda C,j:sum(w*((M*nn).sum())**j for w,M in C)
        assert all(moments(A,j)==moments(B,j) for j in range(r+1))
        delta=moments(A,r+1)-moments(B,r+1)
        assert delta!=0
        x=jets(A,n,2*r+2)
        y=jets(B,n,2*r+2)
        coefficient=-F(1,3)*F(comb(2*r,r),4**r)*F(7,3)**r*delta/((2*r+1)*(2*r+2)*2**(2*r+1))
        assert x[:-1]==y[:-1] and x[-1]-y[-1]==coefficient
        print('First frequency difference at order',2*r+2,'exact coefficient',coefficient)
    h,_,a=evolve(4,1,direction=(4,2,1),order=6,report=True)
    _,_,b=evolve(4,1,direction=(1,0,0),order=6,report=True)
    w=np.array([1,-2,0],object)@h@np.array([4,2,1],object)
    assert w.b<0 and (b-a).a*5000000>U
    print('Tetrahedron. Intervals over',U,'oblique',a,'axial',b,'difference',b-a)
    print('Transverse metric contrast',w)
if __name__=='__main__':main()
