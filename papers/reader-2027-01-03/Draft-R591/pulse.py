"""Independent exact lower bounds from flat KG Cauchy monomials.
Compute polarized stress, project its trace, then eliminate modulo a prime.
The real upper bound is a separate differential calculation in Probe.md.
"""
from math import comb,factorial
from itertools import combinations_with_replacement,product
from collections import defaultdict
from functools import lru_cache
P=1009
def indices(n,dim):
    if dim==1:
        yield (n,);return
    for j in range(n+1):
        for x in indices(n-j,dim-1):yield (j,)+x
@lru_cache(None)
def inc(a,i,k):
    return a[:i]+(a[i]+k,)+a[i+1:]
def add(r,k,x):
    z=(r.get(k,0)+x)%P
    if z:r[k]=z
    else:r.pop(k,None)
def solutions(N,m2):
    for order in range(N+1):
        for s in (0,1):
            if order<s:continue
            for xyz in indices(order-s,3):
                f={};a={xyz:1}
                for t in range(s,N+1,2):
                    # current a is the t-th time derivative at zero
                    for x,b in a.items():
                        if t+sum(x)<=N:
                            add(f,(t,)+x,b*pow(factorial(t),-1,P))
                    w={}
                    for x,b in a.items():
                        add(w,x,-m2*b)
                        for i,e in enumerate(x):
                            if e>=2:add(w,inc(x,i,-2),b*e*(e-1))
                    a=w
                yield order,f
OUT=[(i,j) for i in range(4) for j in range(i,4) if (i,j)!=(0,0)]
def projections(f,g,n,xi6):
    # off-diagonals and T_ii + T_00. Diagonals start at i=1.
    # Multiply by three to test 6 xi integer, with no denominators.
    z={}
    for a,b in product(f,g):
        u=tuple(x+y for x,y in zip(a,b))
        if not 2<=sum(u)<=n+2:continue
        h=f[a]*g[b]
        for k,(i,j) in enumerate([(0,0)]+OUT):
            if not u[i] or u[j] <= int(i==j):continue
            x=3*(a[i]*b[j]+a[j]*b[i])-xi6*u[i]*(u[j]-(i==j))
            if not x:continue
            w=inc(inc(u,i,-1),j,-1)
            if k:add(z,(sum(w),w,k),h*x)
            else:
                for v in (4,7,9):add(z,(sum(w),w,v),h*x)
    return z
def ranks(n,m2,xi6):
    F=list(solutions(n+2,m2))
    piv={}
    for (u,f),(v,g) in combinations_with_replacement(F,2):
        if u+v>n+2:continue
        z=projections(f,g,n,xi6)
        while z:
            k=min(z)
            if k not in piv:
                inv=pow(z[k],-1,P)
                piv[k]={t:a*inv%P for t,a in z.items()}
                break
            a=z[k]
            for t,h in piv[k].items():add(z,t,-a*h)
    return [sum(k[0]<=j for k in piv) for j in range(n+1)]
def lower(n):
    return 10*comb(n+4,4)-4*comb(n+3,4)-1
def transverse(n):
    return 9*comb(n+4,4)-4*comb(n+3,4)
def upper(n,m,order):
    return (10*comb(n+6,4)-4*comb(n+7,4)+10-comb(n+2,4)
            +m*(comb(n+order+3,3)+comb(n+order+2,3)))
def main():
    n=5
    print('Ranks modulo',P,'of polarized real KG stress Taylor coefficients, orders 0 through',n)
    for m2,xi6 in [(0,0),(1,0),(0,1),(1,1),(4,1),(0,2),(1,-3)]:
        actual=ranks(n,m2,xi6)
        theory=transverse if m2==0 and xi6==1 else lower
        print('mass squared',m2,'6 xi',xi6,actual)
        assert actual==[theory(j) for j in range(n+1)]
    for j in range(n+1):
        assert lower(j)-transverse(j)==comb(j+4,4)-1
    print('Costs of first and second derivative companions')
    for m in range(1001):
        a,b=8*m+23,8*m+26
        assert lower(a)-upper(a,m,1)==449+569*m+236*m*m+32*m**3
        assert lower(b)-upper(b,m,2)==3590+2355*m+492*m*m+32*m**3
        if m in (0,1,2,10):
            print('m',m,'first order',a,lower(a),upper(a,m,1),'second order',b,lower(b),upper(b,m,2))
    print('Two count identities checked through 1000 fields')
if __name__=='__main__':main()
