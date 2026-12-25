"""Finite and limiting count witnesses. Depends on finite.py."""
import contextlib,io,sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parent))
with contextlib.redirect_stdout(io.StringIO()):
    from finite import F,comb,N,cosine,den,error
from math import factorial

def raw(p):
    return [sum((-p[k-i-1]*x for i,x in enumerate(p) if 0<=k-i-1<len(p)),F(0))
            for k in range(2*len(p))]
# Sum reference data probabilities by occupation, then hypergeometric sampling.
M=32
w=[F(q*M**k,comb(M,k)) for k,q in enumerate(raw([17,-14,2]))]
w=[x/max(map(abs,w)) for x in w]
def observed(j):
    return sum(x*comb(j,k)*comb(N-j,M-k) for k,x in enumerate(w))/comb(N,M)
def weight(j,i):
    return sum((-1)**k*comb(j,k)*comb(N-j,i-k) for k in range(i+1))
def prob(j):
    a=[weight(j,i) for i in range(N+1)]
    return F(comb(N,j)*sum(u*v*cosine(abs((N-2*i)**2-(N-2*k)**2))
        for i,u in enumerate(a) for k,v in enumerate(a)),den*4**N)
probs=list(map(prob,range(N+1)))
guard=2**N*error
assert abs(sum(probs)-1)<=guard<F(1,10**15)
score=sum(p*observed(j) for j,p in enumerate(probs))
assert F('0.00673')<score-guard<score+guard<F('0.00674')
assert score-guard-2*F('0.00057')>F('0.00559')
print("Sample 32 of 64. Polynomial 17 - 14t + 2t^2.")
print("Reference score in (0.00673,0.00674). Full schedule score >0.00559.")

# Construct one uniform polynomial for all limiting fractions.
# At nu=4 moments of the difference of two gammas satisfy this recurrence.
m=[1,4]
for n in range(1,40):
    m.append((2*n+1)*4*m[n]+n*n*4*m[n-1])
def shifted(p,q,r):
    return sum(x*y*m[i+j+r] for i,x in enumerate(p) for j,y in enumerate(q))
p=[F(1)]
old=[]
last=F(1)
basis=[]
for degree in range(19):
    h=shifted(p,p,1)
    if h<0:break
    assert h>0
    basis.append((p,h))
    a=shifted(p,p,2)/h
    new=[F(0)]+p
    for i,c in enumerate(p):new[i]-=a*c
    for i,c in enumerate(old):new[i]-=h/last*c
    last=h
    old,p=p,new
assert h<0
print("Uniform polynomial degree",degree)
# Exact polynomial arithmetic around nu=4. _v multiplies by nu=4+t.
def add(p,q):
    return [(p[i] if i<len(p) else 0)+(q[i] if i<len(q) else 0)
            for i in range(max(len(p),len(q)))]
def scale(p,r):return [x*r for x in p]
def _v(p):return add([0]+p,scale(p,4))
def expectation(P,Q=None):
    if Q is None:Q=P
    r=[F(0)]*(len(P)+len(Q))
    for i,a in enumerate(P):
        for j,b in enumerate(Q):r[i+j+1]-=a*b
    U=[[1],[4,1]]
    for n in range(1,len(r)-1):
        U.append(_v(add(scale(U[n],2*n+1),scale(U[n-1],n*n))))
    res=[0]
    for x,y in zip(r,U):res=add(res,scale(y,x))
    return res
q=expectation(p)
assert q[0]==-h
err=sum(abs(x)*F(1,10000)**i for i,x in enumerate(q) if i)
assert 60*err<q[0]
assert err<q[0]
print("Negative tilted first moment certified for 3.9999 <= nu <= 4 and 0 < f <= 1.")
print("Only counts through",2*degree+1,"needed in this construction.")
assert degree==len(basis)==11
for i,(x,u) in enumerate(basis):
    for j,(y,v) in enumerate(basis):
        poly=expectation(x,y)
        assert poly[0]==(-u if i==j else 0)
        guard=sum(abs(c)*F(1,10000)**k for k,c in enumerate(poly) if k)
        assert (11*guard)**2<u*v,(i,j,float(guard**2/(u*v)))
print("Shifted moment matrix positive through degree 10 throughout the interval.")
print("PASS")
