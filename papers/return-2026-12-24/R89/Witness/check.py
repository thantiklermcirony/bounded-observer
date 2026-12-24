"""Check two exact constructions, including a coherent two-state measurement."""
from fractions import Fraction as F
from math import comb, sqrt, sin, cos, pi
import numpy as np

def dist(h,p):
    return [comb(h,j)*p**j*(1-p)**(h-j) for j in range(h+1)]

def total(a,b):
    return sum(abs(x-y) for x,y in zip(a,b))/2

def filter_checks():
    n=0
    for h in range(1,14):
        for a in (F(1,3),F(1),F(5,4),F(2)):
            lam=a*a
            for s in (F(0), F(1,8), F(2,5), F(1), F(4)):
                p=s*s/(1+s*s)
                p2=lam*p/(1-p+lam*p)
                z,b=2*p-1,(lam-1)/(lam+1)
                assert (z+b)/(1+z*b)==2*p2-1
                success=((1-p+lam*p)/max(1,lam))**h
                kept=[u*lam**j/max(1,lam)**h for j,u in enumerate(dist(h,p))]
                assert sum(kept)==success
                assert [u/success for u in kept]==dist(h,p2)
                n+=1
    print(f'{n} exact rational filter cases. Midpoint acceptance (5/8)^16 = {float(F(5,8)**16):.12f}')

def probes():
    h=16
    err=F(1,1000)
    ideal=dist(h,F(1,17))
    zero=[1]+[0]*h
    p=ideal[0]
    raw=dist(h,F(1,65))
    r=raw[0]
    goal1=[1-err]+[err*t/(1-p) for t in ideal[1:]]
    goal2=[p+err]+[(1-p-err)*t/(1-p) for t in ideal[1:]]
    assert total(goal1,zero)==total(goal2,ideal)==err
    c=(1-r)*(p+err)/(r*(1-p-2*err))
    d=1-r+r*c
    assert F(1729,10000)<c<F(173,1000)<d<1
    # A fixed stochastic rule on previously measured positions.
    tail=[0]+[t/(1-p) for t in ideal[1:]]
    obs=[r*c*x+(1-r)*y for x,y in zip(goal1,tail)]
    assert obs==[d*t for t in goal2]
    print(f'counted optimum min acceptance {float(c):.12f}, second acceptance {float(d):.12f}')
    # Construct an isometry on the actual clock span, add failure rows
    # for the orthogonal complement, verify positivity and completeness.
    ov=F(64,65)**8
    G=sqrt((1-err)*(p+err))+sqrt(err*(1-p-err))
    q=(1-float(ov))/(1-G)
    assert .32502<q<.32503
    def aim(goal):
        return np.sqrt([q*float(v) for v in goal]+[1-q])
    x=np.array(zero,complex)
    y=np.array([(-1j)**j*sqrt(t) for j,t in enumerate(raw)])
    X=np.column_stack((x,y))
    Y=np.column_stack((aim(goal1),aim(goal2)))
    gram=X.conj().T@X
    assert np.linalg.norm(gram-Y.T@Y)<1e-13
    project=np.linalg.solve(gram,X.conj().T)
    W=np.vstack((Y@project,np.eye(h+1)-X@project))
    assert np.linalg.norm(W.conj().T@W-np.eye(h+1))<1e-13
    for state,target in [(x,zero),(y,ideal)]:
        out=abs(W@state)**2
        accepted=out[:h+1].sum()
        assert abs(accepted-q)<1e-13
        assert abs(total(out[:h+1]/accepted,target)-float(err))<1e-13
    # Dephase the second input. The coherent detector is no longer calibrated.
    z=(abs(W)**2@np.array(raw,float))[:h+1]
    lost=total(z/z.sum(),ideal)
    assert lost>err
    print(f'coherent optimum min acceptance {q:.12f}, max conditional TV 0.001')
    print(f'same detector on dephased second input, conditional TV {lost:.9f}')
    # Verify an error budget for the proposed separating threshold.
    # Each input and outcome law may drift by TV 0.001. An actual
    # min probability of 0.25 would imply >= .249 and TV <= .006
    # on the nominal pair. This is impossible for the counted class.
    e=F(6,1000)
    assert (1-r)*(p+e)/(r*(1-p-2*e))<F(18,100)
    print('counted ceiling remains below 0.18 at conditional TV 0.006')

if __name__=='__main__':
    filter_checks()
    probes()
