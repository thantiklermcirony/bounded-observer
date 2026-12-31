"""Exact R485 certificates for nonuniform sectors and a vanishing Bell margin.
Run with Python 3.11 beside the other study files. Standard library only.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product

I = tuple(range(6))
LONG = '13- 26- 45- 24+ 12+ 36+ 56+ 45- 24+ 15+'
SHORT = '13- 26- 45- 12+ 46+ 24+'
PAIRS = ['12 45', '12 56', '23 45', '23 56']


def swap(s):
    a, b = (int(c)-1 for c in s[:2])
    u = list(I)
    u[a], u[b] = u[b], u[a]
    return tuple(u)


def compose(p, q):
    return tuple(p[i] for i in q)


def parts(n, maxi=6):
    if n == 0:
        yield ()
    for i in range(min(n,maxi),0,-1):
        for tail in parts(n-i,i):
            yield (i,)+tail


P = list(parts(6))


def shape(p):
    left = set(I)
    lens = []
    while left:
        k = min(left)
        n = 0
        while k in left:
            left.remove(k)
            k = p[k]
            n += 1
        lens.append(n)
    return tuple(sorted(lens, reverse=True))


@cache
def count(lengths, freq):
    if not lengths:
        return int(not any(freq))
    y = 0
    for j, n in enumerate(freq):
        if n >= lengths[0]:
            f = list(freq)
            f[j] -= lengths[0]
            y += count(lengths[1:], tuple(f))
    return y


def polys(word):
    state = {I:1}
    for key in word.split():
        a = swap(key)
        b = 1 if key[2]=='+' else -1
        nxt = Counter()
        for h,n in state.items():
            for i,j in product(range(2),repeat=2):
                t = compose(a,h) if i else h
                if j:
                    t = compose(t,a)
                nxt[t] += n*b**(i+j)
        state = nxt

    def trace(mask):
        g = I
        for k in mask.split():
            g = compose(g,swap(k))
        c = Counter()
        for h,n in state.items():
            c[shape(compose(g,h))] += n
        return [sum(n*count(a,b) for a,n in c.items()) for b in P]

    rows = [trace(p) for p in PAIRS]
    return trace(''), [-a+b+c+d for a,b,c,d in zip(*rows)]


def brute(word, dim):
    # Independent trace in the six-slot product basis, in integer arithmetic.
    def apply(e, u):
        v = list(u)
        i,j = (int(t)-1 for t in e[:2])
        v[i],v[j] = v[j],v[i]
        return tuple(v)

    values = Counter()
    for u in product(range(dim), repeat=6):
        state = {u:1}
        for e in word.split():
            tmp = Counter()
            for v,n in state.items():
                tmp[v] += n
                tmp[apply(e,v)] += n*(1 if e[-1]=='+' else -1)
            state = {w:n for w,n in tmp.items() if n}
        coeff = sum(n*n for n in state.values())
        score = 0
        for i,row in enumerate(PAIRS):
            a,b = row.split()
            score += (-1 if i==0 else 1)*sum(
                n*state.get(apply(a,apply(b,v)),0) for v,n in state.items())
        freq = tuple(u.count(j) for j in range(dim))
        values[(0,freq)] += coeff
        values[(1,freq)] += score
    p,h = polys(word)
    for idx,row in enumerate([p,h]):
        for freq in product(range(7),repeat=dim):
            if sum(freq) != 6:
                continue
            partition = tuple(sorted(filter(bool,freq),reverse=True))
            assert values[(idx,freq)] == row[P.index(partition)]
    return Q(sum(v for (j,_),v in values.items() if j==1),
             sum(v for (j,_),v in values.items() if j==0))


def certificate():
    p,h = polys(LONG)
    print('Partition | success | CHSH numerator | excess')
    for x,a,b in zip(P,p,h):
        print(''.join(map(str,x)), '|', a, '|', b, '|', b-2*a)
        if x[0]>3:
            assert a == b == 0
        else:
            assert a>0 and 248*b>=515*a
    a = P.index((3,3))
    assert Q(p[a],4**10)==Q(363,2048)
    assert Q(h[a]-2*p[a],4**10)==Q(363,4096)
    assert Q(h[-1],p[-1])==Q(515,248)
    assert brute(LONG,2)==Q(5,2)
    print('Direct six-slot check, three equal populations, ten tests:',brute(LONG,3))
    short = brute(SHORT,3)
    assert short<2
    print('Direct six-slot check, three equal populations, six tests:',short)
    # At moving eigenvalues p_i, the swap trace is the mass of equal pairs.
    for q in [(Q(2,3),Q(1,3)),(Q(1,6),Q(1,3),Q(1,2)),(Q(1),)]:
        assert sum(q)==1
        mu = sum(x*x for x in q)
        for z in [-1,1]:
            weight = sum(q[i]*q[j]*Q(1+z*int(i==j),2)
                         for i,j in product(range(len(q)),repeat=2))
            assert weight==(1+z*mu)/2
        assert mu>=Q(1,len(q))
    print('Moving-factor purity checks passed.')


# Matrix conventions: classical basis indices 0,1,2,3.
signs = [(1,1),(1,-1),(-1,1),(-1,-1)]
X = [[1,0,1,0],[0,0,1,1],[1,1,0,0],[0,1,0,1]]
Z = [[1,0,0,0],[0,1,0,0],[0,0,-1,0],[0,0,0,-1]]
U = [[1,0,0,0],[0,0,0,-1],[0,0,1,0],[0,-1,0,0]]
Y = [[1,0,0,0],[0,-1,0,0],[0,0,1,0],[0,0,0,-1]]
A = (Z,U)
B = (Z,Y)


def score(L,R):
    data = []
    for l,r in product(L,R):
        data.append(Q(sum(X[i][j]*X[k][h]*l[i][k]*r[j][h]
                          for i,j,k,h in product(range(4),repeat=4)),8))
    return sum(data)-2*data[0]


def encoded():
    assert sum(sum(row) for row in X)==8
    assert [score(*p) for p in product((A,B),repeat=2)]==[Q(17,8),2,2,2]
    print('CHSH, coherent/coherent and other three cases:',
          *[score(*p) for p in product((A,B),repeat=2)])
    labels = tuple(range(8))
    def signed_perm(M):
        perm = []
        for h in labels:
            i = h//2
            j, = [k for k in range(4) if M[k][i]]
            perm.append(2*j+((h%2)^int(M[j][i]<0)))
        return tuple(perm)

    gen = [signed_perm(o) for o in A]
    group = {labels}
    while True:
        nxt = group | {compose(g,a) for g in group for a in gen}
        if nxt==group:
            break
        group = nxt
    assert len(group)==8
    slots = [(g,n) for g in sorted(group) for n in range(2)]
    words = [tuple(g[h] for g,n in slots) for h in labels]
    for pos in range(len(slots)):
        assert {w[pos] for w in words}==set(labels)
    for x,a in enumerate(gen):
        perm = tuple(slots.index((compose(g,a),n)) for g,n in slots)
        assert all(perm[perm[j]]==j!=perm[j] for j in range(len(slots)))
        for h in labels:
            assert tuple(words[h][j] for j in perm)==words[a[h]]
            for j,(g,n) in enumerate(slots):
                for k in [j,perm[j]]:
                    # A flag may remain in its slot or move to its partner.
                    recovered = g.index(words[h][k])//2
                    assert signs[recovered][x]==signs[h//2][x]
    print('Signed group size',len(group),'| code length',len(slots),
          '| single erasure injectivity and every flag routing passed.')
    # A two-slot positive swap and the good components of both contractions.
    # The success amplitude is (1-2 delta_xa delta_yb)/18.
    cols = [(space,x) for space in range(2) for x in labels]
    left = [[int((s==0 and i==x) or (s==1 and i==3 and x==2))
             for s,x in cols] for i in labels]
    right = [[int(s==1 and i==x)-2*int(s==0 and i==2 and x==3)
              for s,x in cols] for i in labels]
    for mat in [left,right]:
        for i,j in product(labels,repeat=2):
            gram = sum(a*b for a,b in zip(mat[i],mat[j]))
            assert 0<=gram<=5*int(i==j)
    for x,y,i,j in product(labels,repeat=4):
        coeff=left[i][x]*right[j][8+y]+left[i][8+y]*right[j][x]
        assert coeff==int(i==x and j==y)*(1-2*int(x==3 and y==2))
    # Party A occupies each signed label with probability 1/8.
    # For each such label the desired B vector has four amplitudes +/-1/2.
    for i,row in enumerate(X):
        vec = [Q(v*(-1)**s,2) for v in row for s in range(2)]
        assert sum(z*z for z in vec)==1
        e = [Q(j==0) for j in labels]
        w = [a-b for a,b in zip(e,vec)]
        norm = sum(z*z for z in w)
        assert [a-2*z*w[0]/norm for a,z in zip(e,w)]==vec
    copies = 2*(len(slots)-1)*7
    total = copies+8
    assert total==218
    print('Preparation uses',total,'controlled reflections, plus local operations.')
    for length in [0,1,5,20]:
        q = Q(1,2**length)
        assert q*score(A,A)+(1-q)*2==2+q/8
        print('Total signal exposures',length,'| score',2+q/8)


if __name__=='__main__':
    certificate()
    encoded()
