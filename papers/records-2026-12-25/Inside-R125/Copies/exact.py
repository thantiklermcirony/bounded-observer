"""Exact proof by a feasible preparation and a matching polynomial witness."""
from math import comb, prod, log2
from fractions import Fraction as F
from itertools import combinations

def log(q):return log2(q.numerator)-log2(q.denominator)

def verify(n,t,num,den,zeros,sgn):
    p=F(num,den)
    N=range(n+1)
    C=[comb(n,i) for i in N]
    A=[c*num**i*(den-num)**(n-i) for i,c in enumerate(C)]
    D=den**n
    assert sum(A)==D
    assert len(set(zeros))==t and set(zeros)<=set(N)
    f=[sgn*prod(i-j for j in zeros) for i in N]
    # Dual test: all feasible shell masses P have E_P f=E_product f.
    # Each shell contributes at most C[i] times the per-word probability cap.
    cap=F(sum(a*b for a,b in zip(A,f)),D*sum(c*max(0,b) for c,b in zip(C,f)))
    assert cap>0
    # Solve the constraints on the zeros using Lagrange interpolation.
    P=[cap*c if b>0 else F(0) for c,b in zip(C,f)]
    residual=[F(a,D)-v for a,v in zip(A,P)]
    for h in zeros:
        g=lambda i:prod(i-j for j in zeros if j!=h)
        P[h]=sum(r*g(i) for i,r in enumerate(residual))/g(h)
    assert min(P)>=0 and sum(P)==1 and max(x/c for c,x in zip(C,P))==cap
    # Independently verify every pattern on each subset size.
    for k in range(t+1):
        for b in range(k+1):
            test=sum(P[i]*F(comb(i,b)*comb(n-i,k-b),comb(n,k)*comb(k,b)) for i in N)
            assert test==p**b*(1-p)**(k-b)
    assert sum(x*b for x,b in zip(P,f))==cap*sum(c*max(0,b) for c,b in zip(C,f))
    # Globally optimal sign success after measuring all pointer bits.
    success=F(1,2)+sum(abs(x-y) for x,y in zip(P,P[::-1]))/4
    return cap,P,success

def find(n,t,num,den):
    N=range(n+1)
    C=[comb(n,i) for i in N]
    A=[c*num**i*(den-num)**(n-i) for i,c in enumerate(C)]
    best=(0,1,None,None)
    for zeros in combinations(N,t):
        f=[prod(i-j for j in zeros) for i in N]
        score=sum(a*b for a,b in zip(A,f))
        if not score:continue
        sgn=1 if score>0 else -1
        norm=sum(c*(sgn*b) for c,b in zip(C,f) if sgn*b>0)
        if abs(score)*best[1]>norm*best[0]:best=(abs(score),norm,zeros,sgn)
    return best[2:]

if __name__=="__main__":
    for n,orders in [(8,range(1,9)),(16,range(1,6)),(32,range(1,5))]:
        print("Readers",n," individual reliability 3/4. Exact cap and witness, rounded bits and global sign success.")
        for t in orders:
            zeros,sgn=find(n,t,3,4)
            cap,P,S=verify(n,t,3,4,zeros,sgn)
            print("%d  %s   %.8f   %.8f    "%(t,cap,n+log(cap),float(S)),sgn,zeros)
            if n==8:print("    H=0..8",*[str(q) for q in P])
        if n==8:assert cap==F(3,4)**8
