"""Exact sums for the reverse limit. No sampling."""
from fractions import Fraction as Q
from math import comb,fsum,sqrt,cos,pi
def K(n,j,u):
    return sum((-1)**i*comb(u,i)*comb(n-u,j-i) for i in range(j+1))
def B(n):return [comb(n,i) for i in range(n+1)]
def floor(N,M):return sum(comb(N,l)*comb(M,l)**2 for l in range(min(N,M)+1))
def budgets(N,M,lam):
    T=N+M
    D=comb(T,M)
    w=B(T)
    x=[K(T,M,n)/D for n in range(T+1)]
    assert sum(v*K(T,M,n)**2 for n,v in enumerate(w))==2**T*D
    def deficit(v):
        y=v*v
        return (1-lam)**2*y/(1-lam*y+sqrt(max(0.,(1-y)*(1-lam**2*y))))
    a=fsum(float(Q(p,2**T))*deficit(u) for p,u in zip(w,x))
    hi=a*(2-a)
    lo=(1-lam)**2/floor(N,M)
    assert hi>=lo-1e-14
    return lo,hi

for N in range(1,12):
    for M in range(1,10):
        q=[K(N+M,N,j) for j in range(N+M+1)]
        for r in range(M+1):
            assert sum(q[i+r]*(-1)**i*v for i,v in enumerate(B(N)))==2**N
            assert sum(q[i+r]**2*v for i,v in enumerate(B(N)))<=2**N*floor(N,M)
        for n in range(N+M+1):
            c=sum((-1)**i*v*comb(M,n-i) for i,v in enumerate(B(N)) if 0<=n-i<=M)
            assert comb(N+M,N)*c==q[n]*comb(N+M,n)
        for lam in (0,.5,cos(pi/12)):budgets(N,M,lam)
print('99 exact polynomial witnesses and 297 finite bounds passed.')
print('N M   floor times scale   constructed upper times scale   (orthogonal new label)')
for M in (1,2,3):
    for N in (16,64,256,1024,4096):
        lo,hi=budgets(N,M,0)
        scale=comb(N+M,M)
        print('%4d %d    %.7f             %.7f'%(N,M,lo*scale,hi*scale))
    assert .99<lo*scale<=hi*scale<1.01
