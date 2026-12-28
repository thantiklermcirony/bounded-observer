"""Exact finite charge counts, orbit checks and fixed-graph expansion. Standard library."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, cos, exp, pi, sqrt


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def plus(x,y):
    return tuple(a+b for a,b in zip(x,y,strict=True))


def minus(x,y):
    return tuple(a-b for a,b in zip(x,y,strict=True))


def shifted(x,k=1):
    k %= len(x)
    return x[-k:]+x[:-k]


def incidence(n,edges):
    return [tuple(int(i==a)-int(i==b) for i in range(n)) for a,b in edges]


def flux(vecs,c):
    return tuple(dot(row,c) for row in zip(*vecs))


def raw(n,j):
    return comb(2*n,n+j) if abs(j)<=n else 0


def count_edges(n,edges,M):
    vec=incidence(n,edges)
    counts=Counter()
    for j in product(range(-M,M+1),repeat=len(edges)):
        ways=1
        for k in j:
            ways*=raw(M,k)
        counts[flux(vec,j)]+=ways
    assert sum(counts.values())==4**(M*len(edges))
    assert all(counts[tuple(-q for q in z)]==counts[z] for z in counts)
    assert all(x<counts[(0,)*n] for z,x in counts.items() if any(z))
    return counts


def cyclic_counts(M,q):
    js=range(-M,M+1)
    cycle=sum(raw(M,j)**3*raw(M,j-q) for j in js)
    pendant=sum(raw(M,j)**3 for j in js)*raw(M,q)
    return cycle,pendant


def trial_swap(a,b):
    # Restricted reversible swap on one permitted address and one arbitrary one.
    R=max(a,b)
    states=[(i,v,w) for i,n in enumerate((a,b)) for v in range(n) for w in range(R)]
    def tick(st):
        i,v,w=st
        return (1-i,w,v) if w<(b,a)[i] else st
    assert all(tick(tick(st))==st for st in states)
    assert Counter(st[0] for st in states)==Counter(tick(st)[0] for st in states)
    assert sum(st[0]==0 and tick(st)[0]==1 for st in states)==a*b
    assert sum(st[0]==1 and tick(st)[0]==0 for st in states)==a*b


def counts():
    for a,b in product(range(1,14),repeat=2):
        trial_swap(a,b)
    n=4
    C=[(0,1),(1,2),(2,3),(3,0)]
    P=[(0,1),(0,2),(2,3),(3,0)]
    for M in range(1,5):
        a=count_edges(n,C,M)
        b=count_edges(n,P,M)
        for q in range(-2*M,2*M+1):
            z=(q,-q,0,0)
            assert (a[z],b[z])==cyclic_counts(M,q)
        if M in (1,2):
            print("M",M,"neutral C,P",*cyclic_counts(M,0),"unit C,P",*cyclic_counts(M,1))
    c,p=cyclic_counts(2,0)
    d,h=cyclic_counts(2,1)
    assert (c,p,d,h)==(1810,2076,1316,1384)
    assert h>d and h*c<d*p
    assert F(h,p)==F(2,3)
    print("169 reversible swaps. Raw and normalized graph orders disagree at M=2.")
    # Three-site example. Denominator-7 character grid suffices for all required b.
    edges=[(0,1),(1,2),(2,0)]
    cc=count_edges(3,edges,1)
    grid=[]
    for i,j in product(range(7),repeat=2):
        t=(2*pi*i/7,2*pi*j/7,0.)
        w=1.
        for u,v in edges:
            w*=cos((t[u]-t[v])/2)**2
        grid.append((t,w))
    for z,x in cc.items():
        amp=sum(w*cos(dot(t,z)) for t,w in grid)/sum(w for _,w in grid)
        assert abs(amp-x/cc[(0,0,0)])<2e-13
        assert abs(amp**2-(x/cc[(0,0,0)])**2)<2e-13
    print("Finite clock and double-shell counts:",len(cc),"charges, grid 7 by 7.")
    # One endpoint of the paired charge need not have the same law.
    A={-1:1,0:4,1:1}
    B={-1:4,0:1,1:4}
    cross=lambda j:sum(v*B.get(k-j,0) for k,v in A.items())
    assert (cross(0),cross(1),cross(-1))==(12,17,17)
    print("Unmatched reservoirs: neutral 12, either unit 17.")


def expansion():
    # C4 with one source-sink on adjacent vertices. All resistances are 3/4.
    # Unit minimizing flow has magnitude 3/4 on that edge and 1/4 elsewhere.
    hs=(F(3,4),F(1,4),F(1,4),F(1,4))
    c=sum(F(3,8)*v*v-v**4/6 for v in hs)
    assert c==F(29,128)
    print("C4 expansion at q=sqrt(M), first relative correction",c)
    for k in (2,4,8,16):
        M=k*k
        a,_=cyclic_counts(M,0)
        b,_=cyclic_counts(M,k)
        ratio=b/a
        err=abs(ratio*exp(.75)-1-float(c)/M)
        leading=1/(2*(pi*M)**1.5)
        mass_err=abs((a/4**(4*M))/leading-1+9/(32*M))
        assert err*M*M<1 and mass_err*M*M<1
        print(f"M={M:3d} ratio {ratio:.9f}  M^2 errors {M*M*err:.6f} {M*M*mass_err:.6f}")

def deficit(bits,d):
    v=minus(bits,shifted(bits,d))
    return minus(v,shifted(v))


def inspect_sheet(bits,d):
    n=len(bits)
    triangles=[]
    for i,b in enumerate(bits):
        a,j,k,h=i,(i+1)%n,(i+d+1)%n,(i+d)%n
        pair=((a,j,h),(j,k,h)) if b else ((a,j,k),(a,k,h))
        triangles.extend(pair)
    assert len({tuple(sorted(face)) for face in triangles})==2*n
    directed=Counter()
    links=[{} for _ in range(n)]
    for tri in triangles:
        for i in range(3):
            x,y,z=tri[i],tri[(i+1)%3],tri[(i+2)%3]
            directed[x,y]+=1
            assert y not in links[x]
            links[x][y]=z
    assert len(directed)==6*n
    assert all(v==1==directed[j,i] for (i,j),v in directed.items())
    for link in links:
        u=next(iter(link))
        orbit=set()
        while u not in orbit:
            orbit.add(u)
            u=link[u]
        assert orbit==set(link)
    actual=tuple(6-len(link) for link in links)
    assert actual==deficit(bits,d)
    assert sum(actual)==0
    return actual


def source(n):
    return (n-1,)+(-1,)*(n-1)


def point(n,d):
    # Discrete integration along the shifted vertex orders.
    assert n%2 and 2*(d+1)<n
    a=[(n-1)//2-i for i in range(n)]
    t=[0]*n
    for k in range(1,n):
        i=(d*k)%n
        t[i]=t[(i-d)%n]+a[i]
    assert minus(t,shifted(t,d))==tuple(a)
    assert deficit(t,d)==source(n)
    base=min(t)
    return tuple(x-base for x in t)


def torus():
    n,d=11,3
    t=point(n,d)
    assert t==(5,6,3,7,7,3,6,5,0,2,0)
    T=max(t)
    assert T==7
    sh={}
    for bits in product((0,1),repeat=n):
        sh[bits]=inspect_sheet(bits,d)
    print("All",len(sh),"triangulated tori verified from faces. Minimum layer count:",T)
    # One deterministic witness with no probability distribution over stored sheets.
    stack=tuple(tuple(int(k<level) for level in t) for k in range(T))
    seen=[shifted(stack,s)[0] for s in range(T)]
    assert Counter(seen)==Counter(stack)
    assert tuple(map(sum,zip(*(sh[q] for q in seen))))==source(n)
    # Independent sum over first-layer choices, weighted by the number of completions.
    count=1
    for level in t:count*=comb(T,level)
    total=0
    acc=[0]*n
    support=0
    for bits,z in sh.items():
        ways=1
        for k,b in zip(t,bits):
            ways*=comb(T-1,k-b) if 0<=k-b<T else 0
        total+=ways
        support+=int(ways>0)
        for i,m in enumerate(z):
            acc[i]+=m*ways
    assert total==count
    assert tuple(F(x,total) for x in acc)==tuple(F(v,T) for v in source(n))
    print("Point load: layers",T,"tuples",total,"first-sheet support",support,"mean in defect units",F(acc[0],total),F(acc[1],total))
    v0=(1,-1)+(0,)*(n-2)
    assert sum(i*x for i,x in enumerate(v0))%n!=0
    assert all(sum(i*x for i,x in enumerate(z))%n==0 for z in sh.values())
    # Matched layers and finite superposition. Two point-load orbits are enough.
    s=plus(source(n),shifted(source(n),2))
    u=plus(t,shifted(t,2))
    assert deficit(u,d)==s
    t2=tuple(w-min(u) for w in u)
    assert max(t2)<=2*T
    for new_T in range(max(t2),2*T+1):
        stack=[tuple(int(k<level) for level in t2) for k in range(new_T)]
        assert tuple(map(sum,zip(*(sh[q] for q in stack))))==s
    print("Two equal loads require",max(t2),"layers. A lone unit dipole is forbidden.")
    for d in range(4,102,2):
        n=d*d+1
        t=point(n,d)
        assert max(t)==d**3//4
        a=t[0]
        for k in range(n):
            p,r=divmod(k,d)
            B=-d*p*(d+1-p)//2
            A=d*r*(d-1-r)//2
            assert t[(k*d)%n]-a==B+A+p*r
        assert F(n-1,max(t))==F(4,d)
    print("Exact d^3/4 length and 4/d peak confirmed for even d=4,...,100.")


if __name__=="__main__":
    if not __debug__:raise RuntimeError("Assertions are required")
    counts()
    expansion()
    torus()
