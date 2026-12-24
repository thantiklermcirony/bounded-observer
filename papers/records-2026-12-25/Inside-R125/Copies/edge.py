"""Exact finite lower edge of jointly audited records. All main tests are rational."""
from fractions import Fraction as F
from itertools import combinations
from math import comb, prod

def data(n,num,den):
    return [comb(n,h)*num**h*(den-num)**(n-h) for h in range(n+1)]

def feasible(n,t,num,den,lo,hi=None):
    # Convex-hull test by enumerating dual extreme rays. For small n only.
    if hi is None:hi=n
    if hi-lo<t:return False
    w=data(n,num,den)
    for r in combinations(range(lo,hi+1),t):
        f=[prod(i-j for j in r) for i in range(n+1)]
        s=f[lo:hi+1]
        if min(s)<0<max(s):continue
        if sum(a*b for a,b in zip(w,f))*(1 if max(s)>0 else -1)<0:return False
    return True

def edge(n,t,num,den):
    N=range(n+1);w=data(n,num,den)
    best=(n+1,1,(),0)
    for r in combinations(N,t-1):
        # All nonzero evaluations have the same sign iff the surviving
        # indices alternate in parity.
        z=set(r)
        sites=[h for h in N if h not in z]
        if any((a-b)%2==0 for a,b in zip(sites,sites[1:])):continue
        s=(-1)**(n-sites[-1])
        masses=[w[h]*s*prod(h-j for j in r) for h in sites]
        assert min(masses)>0
        a=sum(x*i for x,i in zip(masses,sites));b=sum(masses)
        if best[0]*b>a*best[1]:best=(a,b,r,s)
    a,b,zeros,sgn=best
    assert (n-t+1)*(2*num-den)*b<=den*a
    assert a//b<=n-t
    return F(a,b),zeros,sgn

def law(n,t,num,den,nodes):
    w=data(n,num,den)
    P=[F(0)]*(n+1)
    for h in nodes:
        f=lambda i:prod(i-j for j in nodes if j!=h)
        P[h]=F(sum(a*f(i) for i,a in enumerate(w)),den**n*f(h))
        if P[h]<0:return None
    assert sum(P)==1
    assert all(sum(comb(j,k)*a for j,a in enumerate(P))==comb(n,k)*F(num,den)**k
               for k in range(t+1))
    return P

def witness(n,t,num,den,lo):
    for r in combinations(range(lo+1,n+1),t):
        P=law(n,t,num,den,(lo,*r))
        if P:return P
    raise ValueError((n,t,num,den,lo))

if __name__=='__main__':
    tests=0
    for n in range(2,10):
        for t in range(1,n+1):
            for num,den in [(3,5),(3,4),(9,10)]:
                x,r,sign=edge(n,t,num,den);m=int(x)
                assert feasible(n,t,num,den,m) and not feasible(n,t,num,den,m+1)
                P=witness(n,t,num,den,m)
                tests+=1
    print(tests,'finite optima by independent primal, dual and feasibility checks')
    for n,num,den in [(8,3,4),(16,3,4),(16,9,10)]:
        vals=[edge(n,t,num,den)[0] for t in range(1,n+1)]
        t=sum(int(x)>n//2 for x in vals)
        print(n,'readers p =',F(num,den),'guaranteed correct for audit sizes 1 to',n)
        print(' ',*[int(x) for x in vals])
        print('Last infallible majority audit',t,'  next rational upper witness',edge(n,t+1,num,den))
        if n==8 or t<=4:
            P=witness(n,t,num,den,int(vals[t-1]))
            print('Feasible correct counts and masses',*(str(i)+':'+str(a) for i,a in enumerate(P) if a))
