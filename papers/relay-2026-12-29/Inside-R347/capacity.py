"""R347. Exact checks for a finite source compared with independent binary dephasing.
Python 3.11 standard library. No floating point calculations.
"""
from fractions import Fraction as F
from collections import Counter, defaultdict

if not __debug__:
    raise RuntimeError("Assertions required.")

def parity(x):
    return -1 if x.bit_count()%2 else 1

def apply(v,m,x):
    # Square-root-of-two times B X_1^x. Site one is the least significant bit.
    if m==0:
        return v
    half=1<<(m-1)
    a=tuple(v[2*j]+v[2*j+1] for j in range(half))
    b=tuple((v[2*j]-v[2*j+1])*(-1 if x else 1) for j in range(half))
    return a+b

def column(m,n,x,u):
    v=tuple(int(j==u) for j in range(1<<m))
    for t in range(n):
        v=apply(v,m,(x>>t)&1)
    return v

def label(m,n,x):
    a=b=0
    sign=1
    if m:
        for t in range(n):
            if (x>>t)&1:
                j=1<<(t%m)
                if (t//m)%2:
                    sign*=parity(j&a)
                    b^=j
                else:
                    a^=j
    return a,b,sign

def dot(v,w):
    return sum(x*y for x,y in zip(v,w))

def physical(m,n):
    d,N=1<<m,1<<n
    den=N if m else 1
    basis=[column(m,n,0,u) for u in range(d)]
    words=[label(m,n,x) for x in range(N)]
    # Compare the actual sequence of unitary columns with every signed bit label.
    for u in range(d):
        cols=[]
        for x,(a,b,sign) in enumerate(words):
            y=column(m,n,x,u)
            assert y==tuple(sign*parity(b&u)*s for s in basis[u^a])
            cols.append(y)
        for i,(a,b,sign) in enumerate(words):
            for v,(c,e,s) in zip(cols,words):
                assert dot(cols[i],v)==(sign*s*den*parity((b^e)&u) if a==c else 0)
    return d*N*N

def spectrum(m,n):
    d,N=1<<m,1<<n
    k=min(m,max(0,n-m))
    groups=1<<k
    rows=[label(m,n,x) for x in range(N)]
    multiplicity=max(1,N//d)
    active=min(d,N)
    # All product signs are included. Each sector's row at a fixed flip
    # is orthogonal to all other sectors and is supported just on this flip.
    flips=defaultdict(list)
    for a,b,sign in rows:
        flips[a].append((b,sign))
    assert len(flips)==active
    for data in flips.values():
        assert len(data)==multiplicity
        for u in range(groups):
            for v in range(groups):
                assert sum(sign*sign*parity(b&(u^v)) for b,sign in data)==multiplicity*(u==v)
    return groups,active,multiplicity,rows

def audit(m,n):
    d,N=1<<m,1<<n
    groups,active,power,rows=spectrum(m,n)
    cases=0
    for r in range(1,d+1):
        # Construct a state of exactly this rank with balanced prefix weights.
        used=min(r,groups)
        sizes=Counter(u%groups for u in range(r))
        weights=[F(1,used*sizes[u%groups]) for u in range(r)]
        assert sum(weights)==1
        p=[sum(weights[u] for u in range(r) if u%groups==c) for c in range(groups)]
        overlap=sum(min(w,F(active,N)) for w in p)
        assert 1-overlap==max(0,1-F(d*r,N))
        # Realized output spectrum, including zero modes outside these supports.
        dist=sum(active*abs(w/active-F(1,N)) for w in p if w)+F(N-active*used,N)
        assert dist/2==1-overlap
        if r&(r-1)==0:
            assert all(w==F(1,r) for w in weights)
            # Duplicate path classes for a fixed power-of-two rank.
            classes=Counter((a,b&(r-1)) for a,b,sign in rows)
            assert len(classes)==min(N,d*r)
            assert set(classes.values())=={max(1,N//(d*r))}
            # Exact optimal coherent probe restricted to the neutral class.
            neutral=[x for x,(a,b,sign) in enumerate(rows) if a==0 and b&(r-1)==0]
            for x in neutral:
                for u in range(r):
                    assert parity(rows[x][1]&u)==1
            assert 1-F(1,len(neutral))==1-overlap
        cases+=1
    # Unequal spectrum, same clock dimension and same B. Check the high-call bound.
    if n>=2*m:
        weights=[F(2*(u+1),d*(d+1)) for u in range(d)]
        dist=sum(max(F(0),w-F(d,N)) for w in weights)
        assert dist==1-sum(min(w,F(d,N)) for w in weights)
    return cases

if __name__=='__main__':
    pairs=sum(physical(m,n) for m in range(4) for n in range(2*m+3))
    print(pairs,"direct laboratory-frame path-pair inner products for m=0..3.")
    cases=sum(audit(m,n) for m in range(5) for n in range(2*m+4))
    print(cases,"dimension, rank and horizon checks through m=4, including non-power ranks.")
    print("Exact orthogonal supports, signed duplicate classes, neutral probes and distance bounds passed.")
    for t in range(4):
        print("m=3 t=%d distance n=3..9:"%t,
              *(str(max(0,1-F(2**(3+t),2**n))) for n in range(3,10)))
