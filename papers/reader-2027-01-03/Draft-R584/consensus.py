"""R584. Independent checks of a common count-preserving design.
Python 3.11 and NumPy. No hardware or service calls.
"""
from fractions import Fraction as F
from math import asin, comb, pi, sin
import numpy as np


def binomial(n,q):
    if isinstance(q,F):
        u,v=q.numerator,q.denominator
        a=(v-u)**n
        b=v**n
        result=[F(a,b)]
        for j in range(1,n+1):
            a=(a*(n-j+1)*u)//(j*(v-u))
            result.append(F(a,b))
        return result
    return [comb(n,j)*q**j*(1-q)**(n-j) for j in range(n+1)]


def fibers(n):
    levels=[[] for _ in range(n+1)]
    for x in range(1<<n):
        levels[x.bit_count()].append(x)
    return levels


def matching(level):
    # Independent augmenting paths; dictionary labels are actual bit strings.
    taken={}
    def place(a,seen):
        for b in level:
            if b in seen or a & b:
                continue
            seen.add(b)
            if b not in taken or place(taken[b],seen):
                taken[b]=a
                return True
        return False
    for a in level:
        assert place(a,set())
    assert set(taken)==set(level)==set(taken.values())
    assert all(not a&b for b,a in taken.items())
    return {a:b for b,a in taken.items()}


def build(d,t):
    n=d+t
    s=list(range(1<<n))
    maps=[matching(level) for level in fibers(d)[:d//2+1]]
    for level in fibers(t):
        for l,r in zip(level[::2],level[1::2]):
            for mapping in maps:
                for x,z in mapping.items():
                    u=(l<<d)+x
                    v=(r<<d)+z
                    assert u!=v and s[u]==u and s[v]==v
                    s[u]=v
                    s[v]=u
    assert all(s[s[x]]==x and s[x].bit_count()==x.bit_count() for x in range(len(s)))
    return s


def pairs(t,q):
    return 1-sum(q**k*(1-q)**(t-k) for k in range(t+1) if comb(t,k)%2)


def scalar(m,lam):
    if lam<=2*m:
        return 0.
    z=pi-asin(2*m/lam)
    return max(0.,lam*sin(z/2)**2-m*z)


def envelope(p,c,W,n,q,m):
    # Always compare in angular units at T=1. p,c are means across all sites.
    correction=W*float(max(binomial(n-1,q)))
    for lam in (0.,m,2*m,2.1*m,2.8*m,4*m,20*m,100*m):
        assert lam*float(p)-float(c)<=scalar(m,lam)+correction+1.e-9


def aggregate(d,t,q,m):
    # Mean C/y=m-1/(2n) d Pr(transposed)/dq. Differentiate both factors.
    # Each moved loaded configuration loses at least one tag one.
    n=d+t
    B=binomial(d-1,q)
    A=pairs(t,q)
    p=A*sum(B[:d//2])
    derivative=sum((comb(t,i)%2)*(i/q-(t-i)/(1-q))*q**i*(1-q)**(t-i)
                   for i in range(t+1))
    data=sum(binomial(d,q)[:d//2+1])
    avg=m+(A*d*B[d//2]+data*derivative)/(2*n)
    return p,avg,(d*p+A*data/q)/n


def exact(d,t,q,m):
    n=d+t
    s=build(d,t)
    # The gain in units of sin^2(y/2) and the cost in units of y
    # are rational for rational q. Fixed-point diagonal cost is m times count.
    w=[q**k*(1-q)**(n-1-k) for k in range(n)]
    ar=[int(i!=j) for i,j in enumerate(s)]
    p=[]
    c=[]
    for i in range(n):
        bit=1<<i
        loaded=[x for x in range(len(s)) if x&bit]
        p.append(sum((w[x.bit_count()-1] for x in loaded if not s[x]&bit),F(0)))
        c.append(m-F(1,2)*sum(w[x.bit_count()-1]*(ar[x]-ar[x^bit]) for x in loaded))
    tag=pairs(t,q)
    b=binomial(d-1,q)
    prob=tag*sum(b[:d//2])
    cost=m+tag*b[d//2]/2
    assert all(x==prob for x in p[:d])
    assert all(x==cost for x in c[:d])
    # W/y=1 if any pairing exists. An active transposition contributes
    # both signs to that total-count fiber, while fixed vectors have sign +.
    widths=[int(any(ar[x] for x in level)) for level in fibers(n)]
    assert max(widths)==1
    assert min(m-j for j in widths[1:])==m-1
    avg=sum(c)/n
    test,mean,lower=aggregate(d,t,q,m)
    assert test==prob and avg==mean and sum(p)/n>=lower
    assert abs(avg-m)<=max(binomial(n-1,q))/2
    for y in (.39,pi/2,2.88,pi,4.5):
        envelope(sum(p)/n*sin(y/2)**2,avg*y,y,n,q,m)
    return s,p,c


def read(H,n,q,m):
    levels=fibers(n)
    U=np.zeros_like(H,dtype=complex)
    lo,hi=[],[]
    for level in levels:
        ix=np.ix_(level,level)
        e,V=np.linalg.eigh(H[ix])
        lo.append(e[0])
        hi.append(e[-1])
        U[ix]=(V*np.exp(-1j*e))@V.conj().T
    W=max(np.subtract(hi,lo))
    assert min(np.subtract(lo[1:],hi[:-1]))>=(m-1)*W-2.e-10
    # Independent m-copy ordering by dynamic programming over total count.
    mn=mx=np.array([0.])
    for _ in range(m):
        a,b=np.full(len(mn)+n,np.inf),np.full(len(mx)+n,-np.inf)
        for j in range(n+1):
            sl=slice(j,j+len(mn))
            a[sl]=np.minimum(a[sl],mn+lo[j])
            b[sl]=np.maximum(b[sl],mx+hi[j])
        mn,mx=a,b
    assert min(mn[1:]-mx[:-1])>=-3.e-10
    weights=np.array([q**k*(1-q)**(n-1-k) for k in range(n)])
    N=np.arange(len(H))
    P=[]; C=[]
    for i in range(n):
        loaded=N[(N&(1<<i))!=0]
        empty=loaded^(1<<i)
        w=weights[[int(x).bit_count() for x in empty]]
        P.append(w@np.sum(abs(U[np.ix_(empty,loaded)])**2,axis=0))
        C.append(w@(H.diagonal()[loaded]-H.diagonal()[empty]).real)
    envelope(np.mean(P),np.mean(C),W,n,q,m)
    return P,C,W


def dense(d,t,m,y):
    n=d+t
    s,p,c=exact(d,t,F(1,3),m)
    S=np.eye(1<<n)[s,:]
    N=np.diag([x.bit_count() for x in range(1<<n)])
    assert np.array_equal(S,S.T) and np.array_equal(N@S,S@N)
    H=m*y*N-y/2*(np.eye(len(S))-S)
    P,C,W=read(H,n,1/3,m)
    assert abs(W-y)<1.e-10
    assert np.max(abs(P-np.array(p,float)*sin(y/2)**2))<1.e-11
    assert np.max(abs(C-np.array(c,float)*y))<1.e-11
    print("%2d %2d %2d %.6f %.8f %.8f %.8f %.8f"%
          (d,t,m,y,min(P[:d]),np.mean(P),np.mean(C)/y,W))


def rivals():
    # Nonuniform widths, arbitrary eigenvectors, extra positive gaps.
    rng=np.random.default_rng(584045)
    cases=0
    for n in range(2,8):
        for m in (1,2,4):
            for q in (.07,.26,.49):
                for scale in (.01,1.,3.5,8.):
                    H=np.zeros((1<<n,)*2,complex)
                    for j,level in enumerate(fibers(n)):
                        k=len(level)
                        V=np.linalg.qr(rng.normal(size=(k,k))+1j*rng.normal(size=(k,k)))[0]
                        span=scale*(1. if j==1 else rng.random())
                        base=m*scale*j-scale+(scale-span)*rng.random()
                        e=base+span*np.linspace(0,1,k)
                        H[np.ix_(level,level)]=(V*e)@V.conj().T
                    read(H,n,q,m)
                    cases+=1
    print("Other dense ordered Hamiltonians",cases,"with 8 prices per case")


def scaleup():
    # No enumeration: exact rational guaranteed all-site mean for q=1/3,
    # m=2 at y=pi-asin(2m/lambda), lambda=8, so sin^2(y/2)=(2+sqrt(3))/4.
    q=F(1,3)
    y=pi-asin(.5)
    m,lam=2,8
    top=scalar(m,lam)
    print("q=1/3, m=2, lambda=8; target %.9f; y %.9f"%(top,y))
    print("   d  t  data p   mean p floor  mean C/y error cap  score floor  upper")
    for d,t in ((8,4),(32,6),(128,8),(512,10),(2048,12),(4096,16)):
        n=d+t
        p,avg,lower=aggregate(d,t,q,m)
        atom=max(binomial(n-1,q))
        assert abs(avg-m)<=atom/2
        floor=float(lower)*sin(y/2)**2
        score=lam*floor-float(avg)*y
        upper=top+y*float(atom)
        assert score<=upper
        print("%4d %2d %.7f %.7f %.8f %.8f %.8f"%
              (d,t,float(p)*sin(y/2)**2,floor,float(atom/2),score,upper))
    assert score>top-.04


if __name__=="__main__":
    cases=0
    for d in range(2,9):
        for t in (2,3,4):
            for q in (F(1,5),F(1,3),F(49,100)):
                exact(d,t,q,2)
                cases+=1
    print("Exact per-site rational checks on complete permutation models",cases)
    print("d  t  m  y         data p     mean p    mean C/y   W")
    for case in ((2,2,1,pi/2),(3,3,2,pi),(5,2,3,2.8),(4,4,4,4.1)):
        dense(*case)
    rivals()
    scaleup()
    print("PASS")
