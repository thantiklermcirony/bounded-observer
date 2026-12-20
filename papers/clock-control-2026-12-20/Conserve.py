"""Exact local freedom and response ranks for Conserve.md. Python 3.10+."""
from collections import defaultdict
from functools import lru_cache
from itertools import combinations,product
from math import gcd

I = tuple(range(4))
pairs = tuple(combinations(I,2))
O = (0,0,0,0)
signs = (-1,1)


def put(x,i,n=1):
    return x[:i]+(x[i]+n,)+x[i+1:]


def pair(i,j):
    return (i,j) if i<=j else (j,i)


def clean(row):
    return {k:v for k,v in row.items() if v}


def rank(rows):
    # Sparse, integer, fraction-free elimination.
    basis={}
    for row in rows:
        v=clean(row)
        while v:
            k=min(v)
            if k not in basis:
                basis[k]=v
                break
            b=basis[k]
            a,d=v[k],b[k]
            w=clean({t:d*v.get(t,0)-a*b.get(t,0) for t in b.keys()|v.keys()})
            g=gcd(*w.values()) or 1
            v={t:x//g for t,x in w.items()}
    return len(basis)


def dual(i,a):
    assert i!=a
    p=(i,a)+tuple(k for k in I if k not in (i,a))
    return (-1)**sum(p[r]>p[t] for r,t in pairs),p[2:]


@lru_cache(None)
def component(A,z,i,a,j,b):
    # Raw H_{ia,jb}(z) in doubled coordinates.
    s,(k,l)=dual(i,a)
    t,(m,n)=dual(j,b)
    out=defaultdict(int)
    for p,q,r,u,c in ((k,n,l,m,1),(k,m,l,n,-1),(l,n,k,m,-1),(l,m,k,n,1)):
        for ep,eq in product(signs,repeat=2):
            x=put(put(z,p,ep),q,eq)
            assert all((x[v]+(v==r)+(v==u))%2==0 for v in I)
            out[x,pair(r,u)]+=s*t*c*A[p]*A[q]*ep*eq
    return clean(out)


def stencil(A,j):
    c=put(O,j)
    rows={}
    for i,sgn in product(I,signs):
        x=put(c,i,sgn)
        if i==j:
            for a,b in pairs:
                rows[i,sgn,(a,b)]=component(A,x,a,b,a,b)
        else:
            # A repeated label indicates the common axis of a mixed pair.
            for a in I:
                if a not in (i,j):
                    rows[i,sgn,(a,a)]=component(A,x,i,a,j,a)
    assert len(rows)==24
    for a in I:
        if a==j:
            continue
        d=defaultdict(int)
        for i in I:
            if i==a:
                continue
            k=pair(a,j) if i==j else (a,a)
            for sign in signs:
                for h,v in rows[i,sign,k].items():
                    d[h]+=sign*A[i]*A[j]*v
        assert not clean(d)
    return c,rows


def controls(A,j,c,rows):
    columns=[]
    def impulse(x,step,expected):
        # Signed, scaled outputs on all 24 entries.
        col=clean({(q,sgn,p):sgn*A[q]*A[j]*r.get((x,step),0)
                   for (q,sgn,p),r in rows.items()})
        assert col==expected
        columns.append(col)
    for a in I:
        if a==j:
            continue
        i,b=(k for k in I if k not in (j,a))
        for e,f,g in ((1,1,1),(-1,1,1),(1,-1,1),(1,1,-1)):
            v=e*f*g*A[j]**2*A[i]*A[b]
            x=put(put(put(c,j,e),i,f),b,g)
            impulse(x,pair(i,b),{(j,e,pair(a,j)):2*v,(i,f,(a,a)):-v,(b,g,(a,a)):-v})
        v=A[j]*A[i]*A[b]**2
        impulse(put(put(c,i),b,2),pair(j,i),{(i,1,(a,a)):v,(b,1,(a,a)):-v})
    for i in I:
        if i==j:
            continue
        p=tuple(k for k in I if k not in (i,j))
        for e in signs:
            x=put(put(c,j,2*e),i)
            impulse(x,pair(j,i),{(j,e,p):2*A[j]**3*A[i]})
    assert len(columns)==21 and rank(columns)==21


def test(A):
    print("Scales",A)
    assert rank(component(A,O,a,b,a,b) for a,b in pairs)==6
    for i,j in pairs:
        z=put(put(O,i),j)
        assert rank(component(A,z,i,a,j,a) for a in I if a not in (i,j))==2
    print("Integer-site curvature rank 6. Six mixed parities each have rank 2.")
    constraints=[]
    for j in I:
        c,rows=stencil(A,j)
        assert rank(rows.values())==21
        controls(A,j,c,rows)
        cols=defaultdict(lambda: defaultdict(int))
        for (i,sgn,p),row in rows.items():
            for h,v in row.items():
                cols[h][pair(i,j),p]+=sgn*A[i]*v
        constraints.extend(cols.values())
        print("Column",j,"step variables",len(cols),"input slots 24, rank 21, 21 explicit controls.")
    names={k for r in constraints for k in r}
    assert len(names)==36 and rank(constraints)==32
    def weight(k,a):
        (i,j),p=k
        return int(a not in (i,j) and p==(pair(i,a) if i==j else (a,a)))
    assert rank({k:weight(k,a) for k in names} for a in I)==4
    for r in constraints:
        assert all(sum(x*weight(k,a) for k,x in r.items())==0 for a in I)
    print("Symmetric linear response: conservation rank 32 of 36. Four diagonal contractions span the kernel.")


def main():
    for A in ((2,1,1,1),(3,5,2,7)):
        test(A)
    axes=[{0:1,i:1} for i in I if i]
    assert rank(axes)==3
    assert all(rank(axes[:i]+axes[i+1:])==2 for i in range(3))
    assert all(sum(v*(-1 if k==0 else 1) for k,v in row.items())==0
               for row in axes+[{0:25,1:9,2:16},{0:9,1:1,2:4,3:4}])
    print("Three axial unit-speed cone controls have rank 3. Both oblique checks passed.")


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    main()
