"""R297. Exact checks and high precision finite mixtures for Split.md."""
from fractions import Fraction as F
from itertools import product
import mpmath as mp


def f(q, x):
    return (1-x)/(1+q*x)


def gain(q, u):
    return (2-(1-q)*u)/(1+q*u*u)


def price(q, x, k):
    return q*f(q,x**k)


def exact_checks():
    q = F(1,2)
    s = q*q
    u = f(q,F(1,4))
    w = f(s,F(1,2))
    assert u*u == w
    print('False pass at two, direct = split =',s*w)
    print('At four, direct =',s*f(s,F(1,4)),'split =',q*q*f(q,F(1,16))**2)
    assert s*f(s,F(1,4)) < q*q*f(q,F(1,16))**2
    a = F(4,3)
    def poly(b):
        return 35*b**3-38*b**2+66*b-60
    for b in [F(96,100),F(97,100)]:
        delta = gain(q,a)*gain(q,b)-gain(s,a*b)
        assert delta*poly(b)>0
        assert -s < f(s,a*b) < 1 and -q < f(q,b) < 1
    assert poly(F(96,100))<0<poly(F(97,100))
    print('One and two contacts can falsely pass. Root isolated in (0.96,0.97).')
    n = 0
    for q,r in product((F(1,4),F(1,2),F(3,4)),repeat=2):
        s=q*r
        for x,y,z in product(*[[-h,-h/2,F(0),F(1,3),F(2,3),F(9,10)] for h in (q,r,s)]):
            d2,d4 = [price(s,z,k)-price(q,x,k)*price(r,y,k) for k in (2,4)]
            u,v=f(q,x*x),f(r,y*y)
            assert (d2==d4==0) == (x==y==z==0)
            assert s*(q-s)*u*u*v*x**4 <= 4*(abs(d4)+2*abs(d2))
            assert s*(r-s)*u*v*v*y**4 <= 4*(abs(d4)+2*abs(d2))
            n+=1
    print(n,'rational contacts checked including both stability bounds.')


def branch(q,t):
    return f(q,mp.sqrt(f(q*q,t)))


def mixture(m, q, t):
    # Endpoint Radau rule for the law of t^K. Weights from moments,
    # checked again against the pooled, separately calibrated counts.
    mu=[branch(q,t**j) for j in range(2*m+2)]
    H=mp.matrix([[mu[i+j+1] for j in range(m)] for i in range(m)])
    G=mp.matrix([[mu[i+j+2] for j in range(m)] for i in range(m)])
    A=mp.cholesky(H)**-1
    eig=mp.eigsy(A*G*A.T,eigvals_only=True)
    nodes=[mp.mpf(0)]+list(eig)
    weights=list(mp.lu_solve(mp.matrix([[x**i for x in nodes] for i in range(m+1)]),
                             mp.matrix(mu[:m+1])))
    assert 0 < min(eig) and max(eig)<t and min(weights)>0
    assert abs(sum(weights)-1)<mp.mpf('1e-83')
    def moment(j):
        return sum(w*x**j for w,x in zip(weights,nodes))
    for j in range(2*m+1):
        assert abs(moment(j)-mu[j])<mp.mpf('1e-83')
    return nodes,weights
def mixture_check():
    # X,Y,Z denote squared factors. Use exact blended populations.
    from random import Random
    rng=Random(297)
    def one(q):
        a,b,h=[F(rng.randrange(0,100),100) for _ in range(3)]
        x,xx=(h*a**i+(1-h)*b**i for i in (1,2))
        u=f(q,x)
        cov=(q/(1+q))**2*(xx-x*x)
        d=q*(f(q,x*x)-f(q,xx))
        upper=(1+q)**3/q*cov
        assert 0<=d<=upper
        return x,u,q*f(q,xx),upper
    for _ in range(2000):
        q,r=(F(rng.randrange(1,100),100) for _ in range(2))
        s=q*r
        x,u,a,h=one(q)
        y,v,b,j=one(r)
        z,w,c,_=one(s)
        d2=s*(w-u*v)
        d4=c-a*b
        rhs=4*(-d4+2*abs(d2)+r*h+q*j)
        assert s*(q-s)*u*u*v*x*x<=rhs
        assert s*(r-s)*u*v*v*y*y<=rhs
        assert z<=(1+q)*x+(1+r)*y+abs(d2)/s
    print('2000 held-setting mixture bounds checked with exact rational arithmetic.')



def examples():
    mp.mp.dps=130
    q,t=mp.mpf('0.5'),mp.mpf('0.8')
    for i in range(301):
        a=t**i
        b=branch(q,a)
        c=((1+q*q)*a+2*q*(1-q)*a*b+2*q*q*a*b*b+(1-q*q)*b*b)/(2*(1+q))
        assert abs(b-c)<mp.mpf('1e-120')
        assert abs(f(q,b)**2-f(q*q,a))<mp.mpf('1e-120')
    print('Tree equation and count identity checked at 301 arguments.')
    print('m  last equal contact  first unequal contact  split minus direct  paired covariance')
    for m in range(1,9):
        nodes,weights=mixture(m,q,t)
        def averaged(j):
            return sum(w*(q/(1+q))*(1-x**j) for w,x in zip(weights,nodes))
        def gap(j):
            p=averaged(j)
            return (p/(1-p))**2 - q*q*f(q*q,t**j)
        assert max(abs(gap(j)) for j in range(1,2*m+1))<mp.mpf('1e-82')
        delta=gap(2*m+1)
        cov=sum(w*((q/(1+q))*(1-x)-averaged(1))**2 for w,x in zip(weights,nodes))
        assert delta>0 and cov>0
        print(m,4*m,4*m+2,mp.nstr(delta,10),mp.nstr(cov,10))
        if m==1:
            print('Single positive squared factor',mp.nstr(nodes[1],14),'weight',mp.nstr(weights[1],14))


if __name__=='__main__':
    exact_checks()
    mixture_check()
    examples()
