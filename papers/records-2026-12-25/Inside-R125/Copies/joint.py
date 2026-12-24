"""Finite radial envelope for two simultaneous qubit questions."""
from math import comb, hypot, sqrt
from itertools import product
from fractions import Fraction as F
import numpy as np

def envelope(n,c):
    # mean square radius and its tight adjacent chord
    r2=2*n*(1+(n-1)*c)
    levels=range(n%2,n+1,2)
    allowed={s*s+t*t:(s,t) for s in levels for t in levels}
    if r2<min(allowed)-1e-10 or r2>max(allowed)+1e-10:return None
    left=max(x for x in allowed if x<=r2+1e-10)
    right=min(x for x in allowed if x>=r2-1e-10)
    f=(r2-left)/(right-left) if right>left else 0.
    assert -1e-10<=f<=1+1e-10
    return ((1-f)*sqrt(left)+f*sqrt(right))/(2*n),[(1-f,*allowed[left]),(f,*allowed[right])]

def channel(n,c,d):
    maximum,pairs=envelope(n,c)
    assert d<=maximum+1e-12
    visibility=d/maximum if maximum else 0.
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    I=np.eye(2)
    povm=[]
    for w,s,t in pairs:
        if w<1e-15:continue
        for a,b in ((s,t),(t,s)):
            for ix,iz in product([-1,1],repeat=2):
                u,v=ix*a,iz*b
                E=w/8*(I+visibility*(u*X+v*Z)/(hypot(u,v) or 1))
                assert np.linalg.eigvalsh(E).min()>=-1e-12
                povm.append((E,u,v))
    assert np.allclose(sum(E for E,_,_ in povm),I)
    for i,axis in enumerate((X,Z)):
        for sign in (1,-1):
            P=np.zeros(n+1)
            for E,s,t in povm:
                j=(n+sign*(s,t)[i])//2
                P[j]+=np.trace(E@(I+sign*axis))/2
            assert abs(sum(P)-1)<1e-12 and min(P)>-1e-12
            assert abs(sum(j*x/n for j,x in enumerate(P))-(1+d)/2)<1e-12
            if n>1:
                bad=sum(x*comb(n-j,2)/comb(n,2) for j,x in enumerate(P))
                assert abs(bad-(1-2*d+c)/4)<1e-12
    return P

def limit(n):
    lo,hi=0.,1.
    for _ in range(60):
        d=(lo+hi)/2
        if envelope(n,d*d)[0]>=d:lo=d
        else:hi=d
    return lo

if __name__=='__main__':
    print("Readers per axis / best individual reliability when all within-axis pairs are independent")
    for n in [1,2,3,4,8,16,32,64,256]:
        d=limit(n); print("%3d  %.9f"%(n,(1+d)/2))
        assert d<=1/sqrt(n+1)+1e-10
        channel(n,d*d,d)
    assert limit(2)>.5 and limit(3)<.5
    assert abs(envelope(3,.25)[0]-(sqrt(2)+7*sqrt(10))/48)<1e-12
    n=16;c=F(7,15)
    assert abs(envelope(n,float(c))[0]-.5)<1e-12
    P=channel(n,float(c),.5)
    print("At 75% reliability on both axes with 16 readers per axis")
    print("H=8 or H=16",P[8],P[16])
    assert P[8]==P[16]==.5
    print("Both wrong",c/4,"independent",F(1,16),"excess",c/4-F(1,16))
    count=0
    for n in range(2,30):
        for c in np.linspace(0,1,41):
            d_max=envelope(n,c)[0]
            for v in (.25,1.):
                channel(n,c,v*d_max);count+=1
    print(count,"constructive POVMs checked on both axes and signs")
