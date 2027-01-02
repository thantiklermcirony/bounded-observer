"""Reconstruct local cone differences from endpoint order ratios.
Independent ray intercepts by bisection, exact rational failure controls."""
from math import sqrt,comb
from fractions import Fraction as F
from itertools import product
import numpy as np

def square(R,S,x,p,q):
    return R(x,p)*S(x+p,q)-S(x,q)*R(x+q,p)

def gauge(form):
    def cost(x,p):
        assert x[0]>0 and x@form@x>0
        def inside(t):
            y=x-t*p
            return y[0]>0 and y@form@y>=0
        lo=0.;hi=1.
        while inside(hi):hi*=2
        for _ in range(54):
            mid=(hi+lo)/2
            if inside(mid):lo=mid
            else:hi=mid
        return 1+1/lo
    return cost

def random_cone(rng,n):
    root=np.eye(n)
    root[0,1:]=rng.uniform(-.10,.10,n-1)
    root[1:,1:]=np.eye(n-1)+rng.uniform(-.085,.085,(n-1,n-1))
    form=root.T@np.diag([1]+[-1]*(n-1))@root
    while True:
        axes=rng.normal(size=(n-1,n))
        axes/=np.linalg.norm(axes,axis=0)
        P=np.linalg.solve(root,np.vstack([np.ones(n),axes]))*.055
        if np.linalg.cond(P)<14:return form,P

def hess(A):
    return 2*A-4*np.outer(A[0],A[0])

def compare(A,B,P,Q):
    n=len(A)
    e=np.eye(n)[0]
    R,S=gauge(A),gauge(B)
    h=np.zeros_like(A)
    m=0
    for i,p in enumerate(P.T):
        for j,q in enumerate(Q.T):
            assert abs(p@A@p)<1e-13 and abs(q@B@q)<1e-13
            for X in [A,B]:
                for w in [4*p,4*q,-4*p,-4*q,4*(p+q)]:
                    assert (e+w)[0]>0 and (e+w)@X@(e+w)>0
            for t in [1,2,3,4]:
                a,b=e+t*p,e+t*q
                value=square(R,S,e,t*p,t*q)
                h[i,j]+=(-1)**(t+1)*comb(4,t)*(a@B@a)*(b@A@b)*value/t**2
                m=max(m,abs(value))
    direct=P.T@(hess(B)-hess(A))@Q
    assert abs(h-direct).max()<3.e-12
    assert abs(direct).max()<=811/36*m+1.e-13
    inferred=np.linalg.solve(P.T,h)@np.linalg.inv(Q)
    assert abs(inferred-hess(B)+hess(A)).max()<1.e-8
    assert abs(.5*(hess(B)+np.outer(hess(B)[0],hess(B)[0]))-B).max()<1e-12
    return m

def examples():
    coef=sum(comb(4,t)*(1+F(t,4))**4/t**2 for t in (1,2,3,4))
    assert coef==F(811,36)
    print('Exact four-scale error multiplier',coef)
    # The first spatial component is a fastest direction of the fast species.
    # R measures the ratio of maximum advances along the corresponding ray.
    def plane(c):
        return lambda x,p:1+max((p[0]-s*p[1]/c)/(x[0]-s*x[1]/c) for s in (1,-1))
    p=np.array([F(1,8),F(1,8)])
    q=np.array([F(1,8),F(1,16)])
    x=np.array([F(1),F(0)])
    R,S=plane(F(1)),plane(F(1,2))
    value=square(R,S,x,p,q)
    assert value
    print('Two-speed example, F then S',R(x,p)*S(x+p,q),'S then F',S(x,q)*R(x+q,p),'difference',value)
    # Square velocity section: a spanning set of boundary directions contains an interior sum.
    def box(x,p):
        return 1+max((p[0]+s*p[j])/(x[0]+s*x[j]) for j in (1,2) for s in (1,-1))
    u=np.array([F(1),F(1),F(0)])
    v=np.array([F(1),F(0),F(1)])
    w=np.array([F(1),F(-1),F(0)])
    start=np.array([F(3),F(1),F(0)])
    for a,b in product([u,v,w],repeat=2):
        value=square(box,box,start,a,b)
        if value:
            print('Square velocity section fails at',tuple(map(int,start)),tuple(map(int,a)),tuple(map(int,b)),'difference',value)
            break
    else:raise AssertionError('expected failure')
    # No interior sum of two of the three chosen rays in the positive octant.
    R=lambda x,p:1+max(a/b for a,b in zip(p,x))
    frame=np.eye(3,dtype=int).astype(object)
    for a,b in product(frame,repeat=2):
        assert square(R,R,np.array([F(1),F(2),F(3)]),a,b)==0
    print('Octant extreme rays pass all coordinate squares, radial multiplier at doubling 8, not 4')
    p=np.array([1,1,0],dtype=object)
    q=frame[1]
    gap=square(R,R,np.array([F(1),F(1),F(1)]),p,q)
    print('Adding a boundary ray sharing a face gives defect',gap)
    assert gap!=0

def main():
    examples()
    rng=np.random.default_rng(5901)
    tests=0
    for n in range(2,7):
        for i in range(8):
            a,p=random_cone(rng,n)
            b,q=random_cone(rng,n)
            m=compare(a,b,p,q)
            assert m>1e-6
            assert compare(a,a,p,p)<2e-13
            tests+=8*n*n
    print('Reversal comparisons using bisection',tests)
    print('40 unequal and 40 equal pairs in event dimensions 2 to 6, entry reconstruction checked')

if __name__=='__main__':main()
