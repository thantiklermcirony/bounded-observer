"""Synthesize the alternating memory bit and check the planar obstruction."""
import numpy as np
from fractions import Fraction as F
from itertools import product


def rotate(p,angle):
    x,y=np.sqrt(p),np.sqrt(1-p)
    return np.array([[x,y],[y,-x]])@np.diag([1,np.exp(1j*angle)])


def options(x,y,target):
    if abs(x*y)<1.e-12:
        assert abs(abs(x)**2+abs(y)**2-target)<1.e-9
        return [0.]
    c=(target-abs(x)**2-abs(y)**2)/(2*abs(x*y))
    assert abs(c)<1+1e-8
    return [np.angle(x)-np.angle(y)+sgn*np.arccos(np.clip(c,-1,1)) for sgn in (1,-1)]


def imitate(p,q,s,e):
    for beta in options(p,1-p,q):
        B=rotate(p,beta)
        vec=np.sqrt([p,1-p])
        x,y=vec*(B@vec)
        for alpha in options(x,y,s):
            A=rotate(p,alpha)
            zero=np.zeros((2,2))
            V=np.block([[zero,B],[A,zero]])
            assert abs(V.conj().T@V-np.eye(4)).max()<1e-8
            sign=np.diag([-1,1,-1,1])
            root=np.array([1,0,0,0])
            def P(v):return float((abs(v[::2])**2).sum())
            one=V@root
            two=V@one
            echo=V@sign@one
            out=P(one),P(two),P(V@two),P(echo)
            assert max(abs(a-b) for a,b in zip((p,q,s,e),out))<1.e-8
            yield P(V@echo),P(V@sign@echo)


def determinant(a,m):
    b=2*a*a-m
    c=m
    g=2*a*a-1-b*c
    d=-2*a*(m-a*a)
    det=(1-a*a)*((1-b*b)*(1-c*c)-g*g)-(1-c*c)*d*d
    assert det==4*a*a*(1-m)*((1-a*a)*(1-b)-(m-a*a)**2*(1+m))
    return det


def mixture(A,B,r):
    def step(X):return r*A@X@A.conj().T+(1-r)*B@X@B.conj().T
    first=step(np.diag([1,0]))
    second=step(first)
    Z=np.diag([-1,1])
    return tuple(float(X[0,0].real) for X in (first,second,step(second),step(Z@first@Z)))



def leading_minors():
    from itertools import permutations
    # Raw sign tolerances are 0.05 when yes probabilities move by 0.025.
    a=F(-53,100)
    c=F(13,40)
    b=2*a*a-c
    u=4*a**3-3*a*c
    v=a*c
    y=F(1,20)
    best=[F(1)]*4
    for A,B,C,U,V,D in product((-1,1),repeat=6):
        k=2*(a+A*y)**2-1
        d=(v+D*y)/(c+D*y)
        G=[[1,k,u+U*y,b+B*y],[k,1,v+V*y,c+C*y],
           [u+U*y,v+V*y,1,d],[b+B*y,c+C*y,d,1]]
        for n in range(1,5):
            det=0
            for p in permutations(range(n)):
                t=(-1)**sum(p[i]>p[j] for j in range(n) for i in range(j))
                for i in range(n):t*=G[i][p[i]]
                det+=t
            assert det>0
            best[n-1]=min(best[n-1],det)
    return best

if __name__=='__main__':
    a=F(-53,100)
    m=F(13,40)
    target=float((1+a*m)/2)
    print('Extra target return after a first sign: %.6f'%target)
    for s,t in imitate(.235,.6184,.460621,.6625):
        assert abs(s-target)>1e-3
        print('Two additional predictions %.6f %.6f'%(s,t))
    print('Target plane determinant',determinant(a,m))
    num=0
    for i,j in product(range(-20,21),repeat=2):
        a=F(i,20)
        m=a*a+F(j*j,400)
        if not i or m>=1:continue
        assert determinant(a,m)>0
        num+=1
    print(num,'rational planar contradictions.')
    rng=np.random.default_rng(357)
    for _ in range(200):
        A,B=[np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))[0]
             for _ in range(2)]
        assert list(imitate(*mixture(A,B,rng.random())))
    for p in (0.,1.):
        U=rotate(p,0)
        assert list(imitate(*mixture(U,U,.5)))
    print('200 random two-unitary mixtures and both deterministic boundaries copied.')

    print('Minimum leading minors over the 64 corners:',*leading_minors())
