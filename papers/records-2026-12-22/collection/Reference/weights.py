"""Direct ordered weight checks. No symbol algebra libraries required."""
from collections import Counter
from itertools import product
from math import gcd

def rep(w):
    return tuple(i-min(w) for i in w)
def delta(n,block,p):
    # Shift by the determinant of the last block.
    d=Counter()
    for v in product(range(2),repeat=n):
        for s,a in p.items():
            w=rep(v[:n-block]+tuple(i+s for i in v[n-block:]))
            d[w]+=a*(-1)**sum(v)
    return {u:a for u,a in d.items() if a}
def check(d,blocks):
    L=sum(blocks)
    for x,a in d.items():
        assert d[rep(tuple(-k for k in x))]==-a
    for i in range(L):
        r=Counter()
        for w,a in d.items():
            r[rep(w[:i]+w[i+1:])]+=a
        assert not any(r.values())
    costs=[]
    for i in (0,blocks[0]):
        c=sum(abs(d[u])*(u[i]-u[i+1])**2 for u in d)
        assert c%4==0
        costs.append(c//4)
    def q(u):return blocks[0]*sum(u[blocks[0]:])-blocks[1]*sum(u[:blocks[0]])
    H=sum(abs(d[u])*q(u)**2 for u in d)
    assert H%2==0
    faithful=gcd(*blocks)==1 and any(abs(q(u))==1 and abs(a)>=3 for u,a in d.items())
    return (*costs,H//2,faithful)
def costs(p):
    n=max(map(abs,p))
    a=lambda i:p.get(i,0)
    assert all(a(i)==a(-i) for i in range(n+1))
    A=sum(map(abs,p.values()))
    C,W,H=2*A,3*A,6*abs(a(0))
    for i in range(n+1):
        x,y=a(i),a(i+1)
        C+=2*abs(x+y)
        W+=abs(x-y)
        H+=(432*(i+1)**2+12)*abs(y)
        H+=3*((6*i+4)**2+(6*i+2)**2)*abs(x+y)
        H+=2*(6*i+3)**2*abs(x-y)+(6*(i+1))**2*abs(x-a(i+2))
    return C,W,H
def family(g,k=0,b=1):
    return {0:g} if k==0 else {-k:b,0:g,k:b}
if __name__=='__main__':
    print("Ordered torus weights. C, W, H (minimum trace), faithful triple")
    for g,k,b in [(3,0,0),(4,0,0),(5,0,0)]+[(3,j,s) for j in (1,2,3,100) for s in (-1,1)]:
        p=family(g,k,b)
        d=delta(5,2,p)
        obs=check(d,(3,2))
        assert obs==(*costs(p),True)
        print(g,k,b,obs)
    print("Counterexamples when single-character central separation is dropped")
    for n,a in ((2,3),(3,2)):
        d=delta(2*n,n,{1:a,-1:-a})
        c,w,h,f=check(d,(n,n))
        M=max(abs(v) for x,v in d.items() if x[0]!=x[1] and x[n]!=x[n+1])
        full=a*2**(2*n-2)
        assert not f and full<11*n and c<=full and w<=full and M==a
        print(n,n,"max excess",max(map(abs,d.values())),"mixed",M,"full index",full,"each")
    count=0
    for g in range(3,7):
        for x,y,z in product(range(-2,3),repeat=3):
            p={0:g,1:x,-1:x,2:y,-2:y,3:z,-3:z}
            c,w,h=costs(p)
            assert check(delta(5,2,p),(3,2))==(c,w,h,True)
            n=abs(x)+abs(y)+abs(z)
            assert (w<22 and c<33)==((n==0 and g<=5) or (g==3 and n==1))
            if n:assert h>=1560
            count+=1
    print(count,"signed test sequences checked against raw tuples, including failed spectra.")
