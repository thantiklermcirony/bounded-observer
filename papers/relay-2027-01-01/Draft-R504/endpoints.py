"""Independent endpoint audit for exact rational tables, including singleton sets.
Uses polynomial signs and Sturm subdivision. No seed or Y data are needed.
"""
from fractions import Fraction as Q
from functools import reduce
from math import gcd,lcm
from cycle import entries, read, intersect


def trim(p):
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def poly(c):
    return (Q(c),) if c else ()


def plus(a,b):
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                 for i in range(max(len(a),len(b)))])


def minus(a,b):
    return plus(a,tuple(-v for v in b))


def times(a,b):
    p=[Q(0)]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            p[i+j]+=x*y
    return trim(p)


def sq(a):
    return times(a,a)


def primitive(p):
    if not p:
        return ()
    d=lcm(*(v.denominator for v in p))
    a=[int(v*d) for v in p]
    g=reduce(gcd,a)
    return tuple(Q(v//g) for v in a)


def sturm(p):
    if not p:
        return []
    stack=[primitive(p)]
    b=primitive(tuple(x*i for i,x in enumerate(p) if i))
    while b:
        a=stack[-1]
        stack.append(b)
        while len(a)>=len(b):
            a=minus(a,times((Q(0),)*(len(a)-len(b))+(a[-1]/b[-1],),b))
        b=primitive(tuple(-x for x in a))
    return stack


def sign(p,v):
    # All coefficient denominators are one after primitive normalization.
    u,vden=v.numerator,v.denominator
    a=0
    den=1
    for b in reversed(p):
        a=a*u+den*b.numerator
        den*=vden
    return int(a>0)-int(a<0)


def var(seq,v):
    values=[sign(p,v) for p in seq]
    s=[a for a in values if a]
    return sum(x!=y for x,y in zip(s,s[1:]))


def signs(polys):
    # Every boundary of a nonempty feasible interval lies on one listed root.
    seq=[sturm(p) for p in polys]
    product=reduce(times,[p for p in polys if len(p)>1],poly(1))
    allseq=sturm(product)
    def count(s,a,b):
        return var(s,a)-var(s,b)
    def divide(a,b):
        n=count(allseq,a,b)
        if not n:
            return
        if n==1 and b-a<Q(1,10**13) and a>-1 and b<1:
            out=[0 if not s or count(s,a,b) else sign(s[0],a) for s in seq]
            yield (a,b),out
            return
        c=(a+b)/2
        while sign(allseq[0],c)==0:
            c=(a+c)/2
        yield from divide(a,c)
        yield from divide(c,b)
    # Endpoints at ±1 are tested separately. Remove their roots from
    # the subdivision domain by testing the two physical endpoints first.
    # Use an outer interval and include ±1 in the boundary polynomial.
    def recurse(a,b):
        n=count(allseq,a,b)
        if not n or a>=1 or b<=-1:
            return
        if n==1 and (a<1<b or a< -1<b):
            return
        if n==1 and -1<a<b<1:
            yield from divide(a,b)
            return
        mid=(a+b)/2
        while sign(allseq[0],mid)==0:
            mid=(a+mid)/2
        yield from recurse(a,mid)
        yield from recurse(mid,b)
    a,b=Q(-2),Q(2)
    while not sign(allseq[0],a):
        a-=1
    while not sign(allseq[0],b):
        b+=1
    yield from recurse(a,b)


def endpoints(xp,zp):
    x,l,r=entries(xp)
    z,m,n=entries(zp)
    e,f,g,h=(l+r)/4,(m-n)/4,(r-l)/4,(m+n)/4
    a,b,c,d=[((1+i*x+j*z)/4,Q(i*j,4)) for i,j in [(1,1),(1,-1),(-1,-1),(-1,1)]]
    edges=[minus(times(i,j),poly(v*v)) for i,j,v in
           [(a,b,e),(c,b,f),(c,d,g),(a,d,h)]]
    U=times(times(edges[0],edges[1]),sq(d))
    V=times(times(edges[2],edges[3]),sq(b))
    L=minus(sq(minus(times(d,poly(e*f)),times(b,poly(h*g)))),plus(U,V))
    M=minus(sq(L),times(poly(4),times(U,V)))
    polys=[a,b,c,d,*edges,L,M,(Q(-1),Q(0),Q(1))]
    def allowed(s):
        return min(s[:8])>=0 and (s[8]<=0 or s[9]<=0)
    matches=[]
    for v in [-1,1]:
        if allowed([sign(primitive(p),Q(v)) for p in polys]):
            matches.append((Q(v),Q(v)))
    for interval,s in signs(polys):
        if allowed(s):
            matches.append(interval)
    return (min(matches),max(matches)) if matches else None


if __name__=='__main__':
    data=read(['XX','ZZ'])
    for name,tab in data.items():
        xp,zp=tab['XX'],tab['ZZ']
        _,_,lo,hi,_=intersect(xp,zp)
        low,high=endpoints(xp,zp)
        assert abs(lo-low[0])<Q(1,10**12) and abs(hi-high[1])<Q(1,10**12)
    print('All nine rational polynomial calculations agree with the interval searches.')
    def p(ns):
        return [Q(i,sum(ns)) for i in ns]
    xp,zp=p([36,16,9,4]),p([225,9,25,1])
    result=endpoints(xp,zp)
    assert result[0]==result[1] and result[0][0]<0<result[0][1]
    print('Unique feasible value at zero recovered with no grid seed.')
    both=p([1,0,0,1])
    assert endpoints(both,both)==((1,1),(1,1))
    assert endpoints(p([1,0,0,0]),p([1,0,0,0])) is None
    assert endpoints(p([1]*4),p([1]*4))==((-1,-1),(1,1))
    print('Extreme sign, incompatible tables and entire interval passed.')
