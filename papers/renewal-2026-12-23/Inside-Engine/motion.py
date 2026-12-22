"""Exact (unaveraged Hamiltonian) block simulation. The pointer interaction is fixed."""
import numpy as np
from math import sqrt,pi
from scipy.linalg import eigh
from collections import Counter
from compare import labels,sectors,regular,sparse,optimum
def star(a,L,g,s):
    # One block entered from total energy s in the integer grid coordinate.
    n=len(a)
    c=s%n
    offsets=Counter(a[v]+a[(c-v)%n]-s for v in range(n))
    assert all(b%n==0 for b in offsets)
    size=1+len(offsets)*L
    H=np.zeros((size,size))
    for j,(k,mult) in enumerate(sorted(offsets.items())):
        lo=1+j*L
        H[0,lo]=H[lo,0]=sqrt(mult/n)
        for l in range(L):
            H[lo+l,lo+l]=2*pi*(k//n)/g
            if l:
                H[lo+l-1,lo+l]=H[lo+l,lo+l-1]=1
    return H
def curve(a,L,g,u):
    n=len(a)
    P=np.zeros(len(u))
    B=np.zeros(len(u))
    maxres=0
    for s,rows in sectors(a).items():
        H=star(a,L,g,s)
        levels,U=eigh(H,driver='evd')
        assert abs(np.sum(U[0]**2)-1)<1e-10
        c=(U[0]**2)@np.exp(-1j*np.outer(levels,u))
        q=abs(c)**2
        t=len(rows)
        P+=t**2/n**3*(1-q)
        B+=t/n**2*q
        maxres=max(maxres,float(np.max(q)))
    assert np.all(P+B<=1+1e-9)
    return P,B,maxres

def run():
    n=8;L=128;g=1/8192
    print('n=8, length=128, coupling 1/8192, pointer dimension',1+n*L)
    print('Unscaled dwell times 131072..262144. 257 sampled points, including endpoints.')
    print('Output score counts a blank as failure.')
    for pos in [regular,sparse]:
        a=labels(pos)
        u=np.linspace(16,32,257)
        P,B,Q=curve(a,L,g,u)
        ceiling=float(optimum(a)[0])
        assert P.max()<=ceiling+1e-9
        if pos==regular:assert P.min()>2/3
        print(pos,'ceiling %.6f   P in [%.6f, %.6f]  max blank %.6f'%(ceiling,P.min(),P.max(),B.max()))
        small,bl,_=curve(a,12,.05,np.array([0,1,2,6,10,24,48]))
        print('  short arm, lambda=.05, scaled time 0,1,2,6,10,24,48')
        print('  correct',' '.join('%.6f'%abs(x) for x in small))
        print('  blank  ',' '.join('%.6f'%abs(x) for x in bl))
if __name__=='__main__':run()
