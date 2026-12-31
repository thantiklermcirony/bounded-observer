"""Finite checks for the projectively commuting case. Standard library only."""
from itertools import combinations, product
from collections import Counter
from fractions import Fraction as F
from math import isqrt


def alternating_tests(q, k):
    # A cosine of a qth root determines its exponent up to sign.
    c = lambda x: min(x % q, (-x) % q)
    # Recover an entry x from the real parts for x and x+p, given p.
    solve = {}
    for p, x in product(range(q), repeat=2):
        if p != (-p) % q:
            key = (p, c(x), c(x+p))
            assert key not in solve
            solve[key] = x
    pairs = list(combinations(range(k), 2))
    count = 0
    block_sizes = Counter()
    for data in product(range(q), repeat=len(pairs)):
        a = [[0]*k for _ in range(k)]
        for (i, j), v in zip(pairs, data):
            a[i][j] = v
            a[j][i] = (-v) % q

        def observe(x, y):
            return c(sum(a[i][j] for i in x for j in y))

        b = [[observe([i], [j]) for j in range(k)] for i in range(k)]
        pivot = next(((i,j) for i,j in pairs if (2*b[i][j]) % q), None)
        if pivot is not None:
            i,j = pivot
            p = b[i][j]
            # Fix one orientation and learn row j, hence column j.
            col = [(-solve[(-p) % q, b[j][s], observe([j],[s,i])]) % q
                   for s in range(k)]
            for h in range(k):
                row = [h] if (2*col[h]) % q else [h,i]
                r = sum(col[u] for u in row) % q
                values = [solve[r,observe(row,[s]),observe(row,[s,j])] for s in range(k)]
                if len(row)==1:
                    b[h] = values
                else:
                    b[h] = [(values[s]-solve[p,observe([i],[s]),observe([i],[s,j])]) % q
                            for s in range(k)]
        assert any(all((a[i][j]-s*b[i][j]) % q == 0 for i,j in pairs) for s in (1,-1))
        if k==4 and q in (2,3):
            size = sum(all(sum(x[i]*a[i][j] for i in range(k)) % q == 0
                           for j in range(k)) for x in product(range(q), repeat=k))
            n = isqrt(q**k // size)
            assert size*n*n==q**k
            block_sizes[n]+=1
        count+=1
    print('cyclic order',q,'generators',k,'tables',count,'orientation recovered',
          sorted(block_sizes.items()) if block_sizes else '(orientation only)')


def triple_traces(x, y):
    # Exact qth-root exponents with the right cycle on three q-level systems.
    # x[j] = (image of j, exponent of the phase).
    q = len(x)
    u = [[(j,0) for j in range(q)], x, y]
    def inv(t):
        a=[None]*q
        for j,(l,s) in enumerate(t):
            a[l]=(j,-s)
        return a
    rev=list(map(inv,u))
    def step(v,w):
        m = [a[j] for a,j in zip(v,w)]
        return [i for i,_ in m], sum(s for _,s in m)
    def read(forward):
        counts = Counter()
        for w in product(range(q),repeat=3):
            a,r = step(rev,w)
            b = a[-1:]+a[:-1] if forward else a[1:]+a[:1]
            c,s = step(u,b)
            if tuple(c[-1:]+c[:-1])==w:
                counts[(r+s)%q]+=1
        return counts
    return read(True),read(False)


def motion_tests():
    for q in (2,3,4,5,6):
        z=[(i,i) for i in range(q)]
        x=[((i+1)%q,0) for i in range(q)]
        same,opposite=triple_traces(z,x)
        assert same==Counter({1:q})
        assert opposite==Counter()
    # A commuting central triple with a nonreal cyclic product.
    g=[(0,0),(1,1),(2,1)]
    gi=[(0,0),(1,2),(2,2)]
    k,t=triple_traces(g,gi)
    assert k==Counter({0:3})
    # Evaluate in Z[w] using w^2=-1-w.
    assert (t[0]-t[2],t[1]-t[2])==(3,6)
    k2,t2=triple_traces(gi,g)
    assert k2==k and t2[0]-t2[2]==-3 and t2[1]-t2[2]==-6
    print('Weyl cycle tests D=2..6 passed. Paired imaginary scores at D=3: 27/8 and -27/8.')


def linear(a,b):
    mat=[list(map(F,row))+[F(r)] for row,r in zip(a,b)]
    for j in range(len(b)):
        i=next((i for i in range(j,len(b)) if mat[i][j]),None)
        if i is None:
            return None
        mat[j],mat[i]=mat[i],mat[j]
        z=mat[j][j]
        mat[j]=[v/z for v in mat[j]]
        for i in range(len(b)):
            if i!=j:
                mat[i]=[x-mat[i][j]*y for x,y in zip(mat[i],mat[j])]
    return [row[-1] for row in mat]


def filter_axis(obs, m):
    # Only pair scores are used here. Find the first exact relation.
    h=1
    while h<=m*m-m+1:
        A=[[obs(abs(j-i)) for j in range(h)] for i in range(h)]
        b=[-obs(h-i) for i in range(h)]
        p=linear(A,b)
        assert p is not None
        p+=[F(1)]
        if sum(p[j]*obs(h-j) for j in range(h+1))==0:
            assert sum(p)==0
            div=[-p[0]]
            for i in range(1,h):
                div.append(div[-1]-p[i])
            assert div[-1]==1 and sum(div)
            return [z/sum(div) for z in div]
        h+=1
    raise AssertionError('missing exact relation')


def central_test(name, sigma, phases, multiplicities, n):
    # Arithmetic a+b*w with w^2=-1+sigma*w, w=i or a primitive cube root.
    zero=(F(0),F(0))
    one=(F(1),F(0))
    def add(x,y):
        return x[0]+y[0],x[1]+y[1]
    def scale(x,r):
        return x[0]*r,x[1]*r
    def mul(x,y):
        a,b=x
        c,d=y
        return a*c-b*d,a*d+b*c+sigma*b*d
    def power(z,j):
        if j<0:
            return power((z[0]+sigma*z[1],-z[1]),-j)
        w=one
        for _ in range(j):
            w=mul(w,z)
        return w
    def total(items):
        v=zero
        for z in items:
            v=add(v,z)
        return v
    def tr(a):
        def term(l):
            z=one
            for x,j in zip(phases[l],a):
                z=mul(z,power(x,j))
            return scale(z,n*multiplicities[l])
        return total(term(l) for l in range(len(phases)))
    for row in phases:
        for z in row:
            assert mul(z,power(z,-1))==one
    m=sum(multiplicities)
    axes=len(phases[0])
    def obs(i,r):
        a=[0]*axes
        a[i]=r
        z=tr(a)
        v=mul(z,power(z,-1))
        assert v[1]==0
        return v[0]
    weights=[filter_axis(lambda r:obs(i,r),m) for i in range(axes)]
    labels=list(product(*(range(len(u)) for u in weights)))
    def weight(a):
        v=F(1)
        for j,u in zip(a,weights):
            v*=u[j]
        return v
    # Sum all closed products by powers of a weighted overlap matrix.
    a=[[scale(tr([i-j for i,j in zip(v,u)]),weight(u)/n) for v in labels] for u in labels]
    d=len(a)
    powers=[]
    cur=a
    for k in range(1,m+1):
        t=total(cur[i][i] for i in range(d))
        assert t[1]==0 and t[0]==sum(u**k for u in multiplicities)
        powers.append(t[0])
        cur=[[total(mul(cur[i][z],a[z][j]) for z in range(d)) for j in range(d)] for i in range(d)]
    # Newton's identities, with zeros added to a total of m roots.
    coeffs=[F(1)]
    for k in range(1,m+1):
        coeffs.append(-sum(coeffs[k-j]*powers[j-1] for j in range(1,k+1))/k)
    roots=[]
    for r in range(1,m+1):
        while len(coeffs)>1:
            p=[coeffs[0]]
            for c in coeffs[1:]:
                p.append(c+p[-1]*r)
            if p[-1]:
                break
            roots.append(r)
            coeffs=p[:-1]
    assert roots==sorted(x for x in multiplicities if x)
    print(name,'filter sizes',list(map(len,weights)),'sector multiplicities',roots,'max',max(roots))


if __name__=='__main__':
    for q,k in [(2,4),(3,4),(4,4),(5,3),(6,3),(8,3),(12,3)]:
        alternating_tests(q,k)
    motion_tests()
    a,b,c=(1,0),(0,1),(-1,-1)
    central_test('C3 A',-1,[(a,),(b,),(c,)],[0,3,3],1)
    central_test('C3 B',-1,[(a,),(b,),(c,)],[4,1,1],1)
    r=(F(3,5),F(4,5))
    central_test('One infinite-order generator',0,[(a,),(r,),(b,)],[1,2,1],2)
    central_test('Two axes',0,[(a,a),(r,a),(a,(-1,0))],[1,2,2],3)
