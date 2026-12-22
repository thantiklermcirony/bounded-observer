"""Determinant, noisy testing, primitive words and the three-tick cut."""
import itertools as it
from math import sqrt,log,atanh,acosh,ceil,log1p
import numpy as np
from numpy.linalg import eigvalsh,det
def exchange(a,b):
    return (1-np.trace(a@b).real)/2
def cubic(c,s):
    a=(1-c+sqrt(c*(2-3*c)))/2
    b=1-c-a
    t=(16*a*s*s-1/b)/(1/c-1/b)
    assert 0<t<1
    arm=np.array([[0,sqrt(1-t),sqrt(t)],[sqrt(1-t),0,0],[sqrt(t),0,0]])/4
    m=np.diag([a,b,c])
    return m+arm,m-arm
def ratio(a,b,x):
    # Direct positive part, no restriction to rank-one effects.
    lo,hi=1.,2.
    def cost(t):return eigvalsh(a-t*b).clip(min=0).sum()-x*(t-1)
    while cost(hi)>0:hi*=2
    for _ in range(62):
        t=(lo+hi)/2
        if cost(t)>0:lo=t
        else:hi=t
    return (lo+hi)/2
def metric(a,b,x):
    return (log(ratio(a,b,x))+log(ratio(b,a,x)))/2
def sample(n,rng):
    z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    a=z@z.conj().T
    return a/a.trace()
def h(p):
    return -p*log(p)-(1-p)*log(1-p)
def main():
    rng=np.random.default_rng(20261221)
    for _ in range(24):
        a,b=sample(2,rng),sample(2,rng)
        for x in [0,.001,.1,1,5]:
            y=x+x*x
            d=acosh((exchange(a,b)+y)/sqrt((exchange(a,a)+y)*(exchange(b,b)+y)))
            assert abs(metric(a,b,x)-d)<1e-8
        # Filter invariance
        k=sample(2,rng)+.2*np.eye(2)
        p=k@a@k; q=k@b@k
        assert abs(metric(p/p.trace(),q/q.trace(),0)-metric(a,b,0))<1e-8
    print('24 full-rank complex pairs, 120 detector settings and 24 invertible filters passed')
    print('third weight c, mean triple w, endpoint triple v, zero-event 95% exclusion trials w/v')
    for c in [.01,.001,.00001]:
        s=.99
        a,b=cubic(c,s)
        assert min(eigvalsh(a))>0
        assert np.allclose([exchange(a,a),exchange(b,b),exchange(a,b)],[3/16,3/16,5/16],atol=1e-13,rtol=0)
        assert abs(.5*abs(eigvalsh(a-b)).sum()-.5)<1e-12
        w,v=det((a+b)/2),det(a)
        assert abs(v-w*(1-s*s))<1e-15
        print(c,'%.10g'%w,'%.10g'%v,ceil(log(.05)/log1p(-w)),ceil(log(.05)/log1p(-v)))
        for x in [0,.00001,.0001,.001,.01,.1,1,10]:
            base=1/(4*(x+.5))
            lam=w/(w+x*(x+.5)**2)
            test=sqrt(base**2+lam*(s**2-base**2))
            ans=metric(a,b,x)
            assert abs(ans-2*atanh(test))<1e-7
            if c==.001:
                print(' floor %.6f flip %.6f d2 %.7f d3 %.7f'%(x,x/(1+2*x),2*atanh(base),ans))
    print('3-tick model. two antisymmetric rates, reconstructed minimum in nats')
    for a,b in [(977,989),(960,960),(945,861)]:
        x,y=[p*(2080-p)/2080**2 for p in [a,b]]
        u=(1-sqrt(1-4*min(x,y)))/2
        assert abs(h(u)-h(min(a,b)/2080))<1e-14
        print(a,b,'%.9f %.9f %.9f'%(x,y,h(u)))
    a,b=sample(3,rng),sample(3,rng)
    T=[.24*a,.21*b]
    exact=det(np.eye(3)-T[0]-T[1]).real
    prod=1.
    print('primitive cyclic words, lengths up to n, determinant product and error')
    for n in range(1,11):
        new=0
        for word in it.product(range(2),repeat=n):
            if any(word>=word[i:]+word[:i] for i in range(1,n)):continue
            p=np.eye(3)
            for k in word:p=p@T[k]
            prod*=det(np.eye(3)-p)
            new+=1
        if n in [1,2,3,5,10]:print(n,new,'%.11f %.3g'%(prod.real,abs(prod-exact)))
    assert abs(prod-exact)<1e-5
    print('direct determinant %.11f'%exact)
if __name__=='__main__': main()
