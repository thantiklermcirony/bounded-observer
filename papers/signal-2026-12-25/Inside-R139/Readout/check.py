"""Finite pump response, optimal permitted response, coherence control. Requires NumPy."""
from math import comb,sqrt
import numpy as np

def optimal(p,D):
    n=np.arange(1,len(p))
    x=np.sqrt(p[:-1])
    cap=np.sqrt(n*p[1:])
    active=x>0
    if not np.any(active):return 0.
    lo,hi=0.,max(cap[active]/x[active])
    for _ in range(90):
        mid=(lo+hi)/2
        y=np.minimum(cap,mid*x)
        if y@y>D:hi=mid
        else:lo=mid
    return x@np.minimum(cap,lo*x)

def evolve(n,seed,t):
    k=np.arange(n,dtype=float)
    c=np.sqrt((n-k)*(k+1)*(k+seed+1))
    H=np.diag(c,1)+np.diag(c,-1)
    d,V=np.linalg.eigh(H)
    f=V@(V[0]*np.exp(-1j*t*d))
    assert abs(np.vdot(f,f)-1)<2e-12
    return f

def ledger(p,t):
    D=0
    beta=0j
    for n in range(1,len(p)):
        empty=evolve(n,0,t)
        seeded=evolve(n-1,1,t)
        spent=empty[1:]*np.sqrt(np.arange(1,n+1))
        D+=p[n]*np.vdot(spent,spent).real
        beta+=sqrt(p[n-1]*p[n])*np.vdot(seeded,spent)
    return D,abs(beta)

def envelope(p,t):
    D,b=ledger(p,t)
    a=optimal(p,D)
    assert b<=a+1e-11 and a*a<=(1-p[-1])*D+1e-11
    # Dephase the pump. The response averages to zero while the budget remains.
    vals=[ledger(np.eye(len(p))[n],t) for n in range(len(p))]
    assert all(beta==0 for _,beta in vals)
    assert abs(sum(d*z for (d,_),z in zip(vals,p))-D)<1e-10
    return D,b,a

if __name__=='__main__':
    print('Cutoff N, chi t, emitted pairs, response, sharp bound at that cost, beta^2/cost')
    for N in [1,4,12]:
        p=np.array([comb(N,n)/2**N for n in range(N+1)])
        for t in (.04,.25,.65,1.,1.6):
            D,b,m=envelope(p,t)
            print('%2d %.2f %.7f %.7f %.7f %.7f'%(N,t,D,b,m,b*b/D))
    print('Optimal caps. Binomial source, N=4. D, beta')
    p=np.array([1,4,6,4,1])/16
    for k in (0,.1,.5,1.,1.5,2.):
        print('%.1f %.8f'%(k,optimal(p,k)))
    # Verify the extremizer against all assignments of dyadic sector spends.
    count=0
    from itertools import product
    for z in product(range(9),repeat=4):
        spent=np.arange(1,5)*p[1:]*np.array(z)/8
        assert np.sqrt(p[:-1])@np.sqrt(spent)<=optimal(p,sum(spent))+1e-12
        count+=1
    print(count,'sector budgets checked')
