"""Synthetic checks for Majority.md. Run with Python 3, NumPy and SciPy."""
from fractions import Fraction as F
from itertools import product
from math import comb
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom

if not __debug__:
    raise RuntimeError("Enable Python assertions")


def catalan(j):
    return comb(2*j, j)//(j+1)


def mass(n, h, p):
    return comb(n,h)*p**h*(1-p)**(n-h)


def close(x,y):
    np.testing.assert_allclose(x,y,atol=2e-8,rtol=2e-8)


# All words on five slots and every choice of local axes.
# Letters I, X, Z, R are labelled 0, 1, 2, 3.
for word in product(range(4), repeat=5):
    mark=[j in (1,2) for j in word]
    k,r=sum(mark),word.count(3)
    c=sum(b != mark[0] for b in mark[1:])
    assert min(c,5-c)==min(k,5-k)
    freq=[0]*6
    for axes in product((1,2),repeat=5):
        h=sum(a not in (0,b) for a,b in zip(word,axes))
        freq[h]+=1
    for h in range(6):
        expected=comb(k,h-r)*2**(5-k) if r<=h<=r+k else 0
        assert freq[h]==expected
print("All 1,024 words on five slots and 32 local axis choices per word checked.")

cases=0
for k in range(2,15):
    n=2*k-1
    coeff=(2**k)*catalan(k-1)
    for j in range(n+1):
        h=F(max(2*j-n,0),n)
        for r in range(n-j+1):
            freq=[(r+i,F(comb(j,i),2**j)) for i in range(j+1)]
            fk=sum(w*comb(t,k)/comb(n,k) for t,w in freq)
            assert h<=coeff*fk
            if j==k and r==0:
                assert h==coeff*fk
            for s in (1,-1):
                correction=sum(w*max(F(4*(t if s==1 else n-t),n)-1,0) for t,w in freq)
                assert h<=correction
            cases+=1
print(cases,"exact word-count cases through 27 slots. Every Catalan coefficient attained.")

for k in range(2,15):
    n=2*k-1
    for i in range(33):
        p=F(i,32)
        q=p*(1-p)
        m=sum(mass(n,j,p)*min(j,n-j)/n for j in range(n+1))
        assert m==sum(catalan(j-1)*q**j for j in range(1,k))
print("429 exact conditional majority polynomials checked on a rational grid.")


def hist(n):
    types=[(j,r) for j in range(n+1) for r in range(n-j+1)]
    off=1+n//2
    A=np.zeros((off+n+1,len(types)))
    for i,(j,r) in enumerate(types):
        A[min(j,n-j),i]=1
        for t in range(j+1):
            A[off+r+t,i]=comb(j,t)/2**j
    return types,A,np.array([j/n for j,_ in types])


def interval(A,c,b):
    endpoints=[]
    for direction in (1,-1):
        res=linprog(direction*c,A_eq=A,b_eq=b,bounds=(0,None),method="highs")
        assert res.success
        close(A@res.x,b)
        assert res.x.min()>=-2e-8
        endpoints.append(direction*res.fun)
    return endpoints


rng=np.random.default_rng(506)
for n in (3,5,7):
    types,A,c=hist(n)
    for _ in range(12):
        w=rng.dirichlet(np.ones(len(types)))
        lo,hi=interval(A,c,A@w)
        assert lo-1e-8<=c@w<=hi+1e-8
    chosen=np.eye(len(types))[types.index(((n+1)//2,0))]
    other=sum(.5*np.eye(len(types))[types.index(((n-1)//2,r))] for r in (0,1))
    close(A@chosen,A@other)
    close(interval(A,c,A@chosen),[(n-1)/(2*n),(n+1)/(2*n)])
print("39 finite count histogram programs checked at both endpoints.")

# Adversarial channels. These two have equal laws for every even word.
d=F(2,5)
theta=(1-2*d,2*d)
g=[1-2*t for t in theta]
assert g[0]==-g[1]==4*d-1
for t in theta:
    weights=[1-d-t/2,t/2,t/2,d-t/2]
    assert min(weights)>=0 and sum(weights)==1
    assert weights[0]-weights[3]==1-2*d
for count in range(0,401,2):
    assert g[0]**count==g[1]**count
n=7
types,A,c=hist(n)
tables=[]
for t in theta:
    w=np.array([float(mass(n,j,t)*mass(n-j,r,(d-t/2)/(1-t))) for j,r in types])
    close(w.sum(),1)
    close(c@w,float(t))
    tables.append(A@w)
close(*tables)
lo,hi=interval(A,c,tables[0])
assert lo<=.2+1e-9 and hi>=.8-1e-9
print("Adversarial common histograms at d=0.4 admit the entire p interval [0.2,0.8].")

# Nonreal latent channels. The conjugate mixture of iid phase gates
# diag(1,+i) and diag(1,-i) has real Choi matrices and Pauli weights I,Z.
for n in (1,2,3,4):
    U=np.diag([1,1j])
    T=np.array([[1.]])
    for _ in range(n):
        T=np.kron(T,U)
    v=T.flatten()
    J=np.outer(v,v.conj())
    close(((J+J.conj())/2).imag,0)
    close(abs(np.trace(U)/2)**2,.5)
    close(abs(np.trace(np.diag([1,-1])@U)/2)**2,.5)
print("Complex-conjugate phase gates have a real mixed Choi matrix and d=1/4.")


# Exact conditional laws evaluated numerically for the disjoint-block test.
def compressed(n,t,d):
    count=np.arange(n+1)
    a=np.minimum(count,n-count)/n
    eps=n**(-1/3)
    p=binom.pmf(count,n,t)
    # Round inward to integer thresholds for 2 min(H,n-H)/n >= 1-a-3 eps.
    lower=np.maximum(0,np.ceil((1-a-3*eps)*n/2-1e-10))
    pass_prob=binom.cdf(n-lower,n,d)-binom.cdf(lower-1,n,d)
    m=p@a
    high=p@(a+(1-2*a)*pass_prob)+eps+4*np.exp(-2*n*eps**2)
    return m,high


for n in (11,101,1001,10001):
    for t,d in ((.2,.4),(.8,.4),(.2,.12),(.8,.6),(.5,.25),(0,0),(1,.5)):
        low,high=compressed(n,t,d)
        assert low<=t+1e-9 and t<=high+1e-9
for t,d in ((.2,.4),(.2,.12)):
    low,high=compressed(10001,t,d)
    print(f"Two 10,001-slot blocks at d={d:.2f} bound p by [{low:.4f},{high:.4f}].")
print("All checks passed. No hardware observations.")
