"""Corners, equality families and signed tilt measurements."""
from itertools import product,combinations_with_replacement
from math import prod,sqrt,acos,pi
import numpy as np
def corners(m,a,b,c):
    C={s:-m+sum(x*y for x,y in zip((a,b,c),s)) for s in product((-1,1),repeat=3)}
    return min(map(abs,C.values())),sum(prod(s) for s,u in C.items() if u>0)
def probability(w,B,k):
    m=1-sum(w)
    return (-m+np.cos(k)@w)**2+np.sum(((np.sin(k)*w)@B)**2,axis=-1)
if __name__=="__main__":
    count=valid=0
    freq={j:0 for j in (1,-1,-2)}
    equal=set()
    for a,b,c in combinations_with_replacement(range(1,23),3):
        for m in range(23):
            count+=1
            d,j=corners(m,a,b,c)
            if not d or not j:continue
            valid+=1
            freq[j]+=1
            n=m+a+b+c
            assert a>=d
            assert n>=d*(5 if abs(j)==1 else 3)
            if n==d*(5 if abs(j)==1 else 3):
                assert (m,a,b,c)=={1:(2*d,d,d,d),-1:(d,d,d,2*d),-2:(0,d,d,d)}[j]
                equal.add(j)
            if j==1:
                assert 2*(b+c)+d<=n and 2*c<=2*d+n-5*d
                assert 2*(a+b+c-m)<=2*d+n-5*d
    assert equal=={1,-1,-2}
    print("integer weight vectors",count,"nonzero winding with gapped corners",valid)
    print("branches",freq,"all three equality ratios found")
    pts=np.array(list(product(np.linspace(-pi,pi,33),repeat=3)))
    for j,w,B in [(1,[1,1,1],np.eye(3)),(-1,[1,1,2],np.eye(3)),
                  (-1,[1,1,2],np.diag([1,1,1/sqrt(2)])),(-2,[1,1,1],np.eye(3))]:
        w=np.array(w)/(5 if abs(j)==1 else 3)
        p=probability(w,B,pts)
        assert abs(p.min()-min(w)**2)<1.e-12
        p0=probability(w,B,np.zeros(3))
        print("d=%+d last length %.7f  least %.8f  origin %.8f"%(j,B[2,2],p.min(),p0))
    for D in (0,.01,.1,.24,.5,.75,.99):
        w=np.ones(3)/5
        B=np.array([[1,0,0],[D,sqrt(1-D*D),0],[0,0,1]])
        angle=acos(1/(1+D))
        p=probability(w,B,[angle,-angle,0])
        assert abs(25*p-(1-2*D**2/(1+D)))<1.e-12
        assert probability(w,B,pts).min()>=p-1e-12
        contrast=probability(w,B,[pi/2,pi/2,0])-probability(w,B,[pi/2,-pi/2,0])
        assert abs(contrast-4/25*D)<1.e-12
        print("tilt %.2f  least %.9f  contrast %.8f"%(D,p,contrast))
    d=.1998
    e=1-5*d
    eta=1.5*e/d
    z=eta-eta*eta/2
    limit=(z+sqrt(z*z+4*z))/2
    assert limit<.091 and 4*(d+e/2)**2*limit<.015
    print("at amplitude 0.1998   dot < %.8f   contrast < %.8f"%(limit+1e-8,4*(d+e/2)**2*limit+1e-8))
