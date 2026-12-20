"""Whole-particle routing by finite rational elimination, plus a load sensitivity test."""
from fractions import Fraction as F
from math import lcm, comb
from itertools import product
from collections import defaultdict

def solve(rows):
    # Sparse elimination, last entry has index -1 and is the target.
    piv={}
    for rr in rows:
        x={k:F(v) for k,v in rr.items() if v}
        while x:
            i=max(x)
            if i<0:
                return None
            a=x[i]
            if i not in piv:
                piv[i]={k:t/a for k,t in x.items()}
                break
            for k,t in piv[i].items():
                v=x.get(k,0)-a*t
                if v:
                    x[k]=v
                else:
                    x.pop(k,None)
    z=defaultdict(F)
    z[-1]=-1
    for i in sorted(piv):
        z[i]=-sum(v*z[k] for k,v in piv[i].items() if k!=i)
    return z

def moment(a,b,c):
    return [sum(n*v[j]*u[k] for v,u,n in zip(a,b,c))
            for j in range(len(a[0])) for k in range(len(b[0]))]

def search(a,b,c,height,width):
    links=[(i,(t,x),(t+s,x+y)) for i,(s,y) in enumerate(a)
           for t,x in product(range(height),range(width+1))
           if t+s<=height and 0<=x+y<=width]
    rows=defaultdict(dict)
    for i,n in enumerate(c):
        rows[i][-1]=n
    for j,(i,o,d) in enumerate(links):
        rows[i][j]=1
        for k,v in enumerate(b[i]):
            rows[o,k][j]=v
            rows[d,k][j]=-v
    sol=solve(rows.values())
    if sol is None:
        return None
    mult=lcm(*(x.denominator for x in sol.values()))
    edges=[(i,u,v,int(mult*sol[j])) for j,(i,u,v) in enumerate(links) if sol[j]]
    # Recount both histories independently, including the common stubs.
    loads=defaultdict(lambda:[0,0,0,0])
    assert all(sum(w for i,u,v,w in edges if i==k)==n*mult for k,n in enumerate(c))
    for i,u,v,w in edges:
        assert (v[0]-u[0],v[1]-u[1])==a[i] and v[0]>u[0]
        h=0 if w>0 else 2
        for k,x in enumerate(b[i]):
            loads[u,k][h+1]+=abs(w)*x
            loads[v,k][h]+=abs(w)*x
    for pin,pout,nin,nout in loads.values():
        assert nin+pout==nout+pin
    return mult,edges

def demo(power):
    N=power+3
    a=[(1,k) for k in range(N)]
    b=[(1,k**power) for k in range(N)]
    c=[(-1)**(N-1-k)*comb(N-1,k) for k in range(N)]
    assert not any(moment(a,b,c))
    assert any(moment(a,[x+(k**(power+1),) for k,x in enumerate(b)],c))
    for h in range(1,6):
        for w in range(N-1,13):
            z=search(a,b,c,h,w)
            if z is not None:
                mult,edges=z
                assert not search(a,b,c,h,N-2)
                print('Steps',a,'loads',b,'totals',c)
                print('Box',h,w,'multiplier',mult,'leg copies',sum(abs(e[-1]) for e in edges))
                print('type, start, end, signed count:',edges)
                val=sum(m*(i**(N-1)) for i,u,v,m in edges)
                assert val==mult*sum(x*i**(N-1) for i,x in enumerate(c))!=0
                print('First differing power',N-1,'reads',val,'narrow box fails, extra load forbids.')
                return
    raise AssertionError('no layout found')
demo(1)
demo(2)

# A triangular comparison with a residual. Use a rational demonstration mass.
u=(F(5,4),F(3,4))
v=(F(5,4),F(-3,4))
d=(F(1),F(0))
assert all(t*t-x*x==1 for t,x in (u,v,d))
def dist(a,b):
    return max(abs(x-y) for x,y in zip(a,b))
perimeter=dist(u,d)+dist(u,v)+dist(v,d)
assert perimeter==3
m=F(137,97)
for n in [1,7,12,29,70,97]:
    r=n*m-round(n*m)
    cost=F(5,2)*abs(r)*perimeter
    assert cost<=F(15,4)
    print('N',n,'residual',r,'D',cost,'unit proper-time offset test',n*(2-F(5,2)))
# A formal infinitesimal mass variable, in Q(t) rather than a measured mass.
# Store value and derivative of a polynomial at 7/4, check mixed products.
def mul(p,q):
    return (p[0]*q[0],p[0]*q[1]+p[1]*q[0])
def plus(p,q):
    return (p[0]+q[0],p[1]+q[1])
def scale(a,p):
    return (a*p[0],a*p[1])
m=(F(7,4),F(1))
for j in range(1,11):
    k=m
    for _ in range(j-1):
        k=mul(k,m)
    assert k[1]==j*m[0]**(j-1)
    for t,x in (u,v,d):
        P,Q=scale(t,k),scale(x,k)
        assert plus(mul(P,P),scale(-1,mul(Q,Q)))==mul(k,k)
        assert P[0]*P[1]-Q[0]*Q[1]==k[0]*k[1]
print('30 formal product checks. A derivative at a rational argument is not a derivation of Q.')
print('Kinematics only. No conversion amplitudes or data assumed.')
