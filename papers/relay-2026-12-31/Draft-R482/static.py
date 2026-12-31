"""R482 exact tests. Python 3.11, standard library, assertions enabled.
Lowercase letters denote forward matrices. Uppercase denotes adjoints.
The only use of complex numbers is for Gaussian integers comfortably within
the exact range of binary64. The linear certificates use fractions.
"""
from collections import Counter
from itertools import permutations, product
from functools import lru_cache
from fractions import Fraction
from math import prod
W = 'abcABC'

def inv(p):
    return tuple((p.index(i) for i in range(len(p))))

def mincyc(w):
    return min((w[i:] + w[:i] for i in range(len(w)))) if w else ''

def red(w):
    """Cancel cyclically adjacent inverse letters, then choose the first cyclic rotation."""
    while w:
        for i, v in enumerate(w):
            if w[i - 1] == v.swapcase():
                w = w[:i - 1] + w[i + 1:] if i else w[1:-1]
                break
        else:
            return mincyc(w)
    return ''

@lru_cache(None)
def cycles(p, q):
    """Trace factors for P V Q V* with P and Q permuting tensor positions."""
    us = set(range(len(p)))
    ls = []
    while us:
        j = min(us)
        w = ''
        while j in us:
            us.remove(j)
            if j < 3:
                w += W[j]
            j = q[j]
            if j < 3:
                w += W[3 + j]
            j = p[j]
        ls.append(red(w))
    return tuple(ls)

def basis(n):
    """Symmetric permutation basis, with the one alternating direction removed on five slots."""
    triples = []
    for p in permutations(range(n)):
        if p > inv(p):
            continue
        x = {p: 1, inv(p): 1}
        v = [0]
        while p[v[-1]]:
            v.append(p[v[-1]])
        if len(v) == 5:
            sign = (-1) ** sum((a > b for i, a in enumerate(v) for b in v[i + 1:]))
            if not triples:
                triples.append((x, sign))
                continue
            y, t = triples[0]
            x.update({k: -t * sign for k in y})
        yield x

def table(n, evalword):
    """Unnormalized trace entries. Keys are powers of the carrier dimension D."""
    B = list(basis(n))
    for x, y in product(B, repeat=2):
        poly = Counter()
        for p, c in x.items():
            for q, d in y.items():
                z = cycles(p, q)
                poly[z.count('')] += c * d * prod((evalword(w) for w in z if w)).real
        yield poly
# One fixed witness each for D = 26,...,33. Each block uses nine strings.
blocks = """rjnavzpkugmdfswietlchoyqbx
arpmylbnvkhdzgswtiucxfoeqj
twlkpbjxyhnimercsvdgzfaquo
jj-j++j-iiji-ji-i++--+++j+
+ii-ji-i+jiijji++j-j+-i++-
-jj-+j-+-j-i+-+-jj-+jj++j+
jj+i++i-iijj-ii-j++-+-++i-
+ji+ij+i-ijjiji++j-i++i+--
-jj-+j+++j-j+-+-ji++ii++j-
xjravznkugmdlswietfchoypbAq
artmgqbnvkhdopswyixcAfzujle
uwxkpijAyhncmertlvdgzfbsaoq
jjij++j-iiji++i-i++--++jj++
+i+-j+-i+jii-ii+jj+j+-iii-+
iij-+i-+-j-j+-+-+j++jj-j-++
ijij++i-iijj++i-j++-+-+ii-+
+j++j-+i-ijj-ii+ij+i++iji++
iij-+i+++j-j+-+-+i-+ii+j+-+
xjdavznksgmrliwBetfchoypbAqu
artmoqbnpkhgziswyBxcAfdujlev
uwxkpBjAahncmertlvdgzfbsioqy
jji+++--iij-+ij-i++--++-j++i
+i+-++-iiji+ii-+jj+j+-+ii-++
ii--+j-+jj-j+-+++j++jj-jj++-
iji-++--iij-+ij-j++-+-+-i-+i
+j++--+ijij-ii-+ij+i++-ji++-
ii+-+i++ij-j+-+++i-+ii+jj-++
xjdrvznksgmCliwBeafchoypbAqut
aComtqbnpkhgziswydxcAfrujlevB
uwxkprjAahncmeCtlBdgzfbsioqyv
jji-++--iij-+ij-ii+--++-j++i+
+i+-++-iijiiii-+j++j+-+ii-++j
ii--+i-+ij-i+-+i+i++jj-jj++-j
iji+++--iij-+ij-ji+-+-+-i-+i+
+j++--+ijijjii-+i-+i++-ji++-j
ii+-+j++jj-i+-+i+i-+ii+jj-++i
xjprDzskngmvliwBedfchCyabAquto
aCrmgqbndkhvzsiwylxcAtoujpeDBf
uwvkpxjAchnameCtlBdgzrbsioqyDf
jj++++i-iiji+-j-ij+--++-j++i++
+ii--+-i+j+iii-+ji+j+i+ii-++j-
iij-++-+-j-i+-+j+i++j+-ji++-jj
ij+-++i-iiji++j-jj+-+++-i-+i+-
+ji++-+i-i+iji++ii+i+i-ji++-j+
iii-+-+++j-i+-+j+i-+i-+ji-++ii
xjhDtzskngmvCiwBepfrldyabAquEoc
aCrmgEbndkhvztiwslxyAqoujpeDBfc
uwvkpAjBxincmeCglEdazbrshoqyDft
jj++-+i-iiji+-j-i-+i+-+-j++ij+-
+i+-j--i+j+iij-+ii+++++i--++j-j
iii-+--j+i-i+j+++++jj+-jj++-jji
ij+--+i-iiji-+j-j++j+-+-i-+ii--
+j-+j-+i+i+iji++ji+++--j-++-j+i
iij-+-+j+i-i+j++++-ii-+jj-++iij
xjhDtzskngmvCilBepfrodyabAquEFcw
aCrmgEbndkhvztywslxoAqFujpeDBfci
uwvkpojBxincmehglEdazbrsAFqyDftC
jj++-+i-iiji+---i-+i+-+-j++ij+-j
+i+-ji-i+j+iij++ii+++++i--++j-j-
iii-+j-j+i-i+jj++++jj+-j-++-jji+
ij+--+i-iiji-++-j++j+-+-i-+ii--j
+j-+ji+i+i+iji-+ji+++--j-++-j+i+
iij-+j+j+i-i+ji+++-ii-+j--++iij+
xjhDtzskngmGCvqBepfrdiyabAluEFcwo
aCrmgibndzhGEtywslxkAoFuvpeDBfcjq
uwGkhojBlancmepgvEdxzirsAFqyDftCb
jj++-+i-iiji-ii-i-+i--+-j++i-+-ji
+i+-i--ij++iij++ii+j+i+ij-++j-jj+
i-i-ij-+i--i+j-+j+++j--ji++-jji++
ij+--+i-iiji+ij-j++j-++-i-+i---jj
+j-+i++ij-+iji-+ji+j+j-ji++-j+ij-
i+j-ij++i--i+j++j+-+i++ji-++iij+-""".splitlines()

def matrices(perm, phases):
    """Row permutations with a phase per row. Plus, minus, i, j mean 1, -1, i, -i."""
    n = len(perm[0])
    data = {}
    for v, p, t in zip('abc', perm, phases):
        assert sorted(p) == list(range(n)) and len(t) == n
        q = inv(p)
        r = [{'+': 1, '-': -1, 'i': 1j, 'j': -1j}[x] for x in t]
        data[v] = (p, r)
        data[v.upper()] = (q, [r[q[i]].conjugate() for i in range(n)])
    return data

def evaluate(data, w):
    n = len(data['a'][0])
    trace = 0
    for i in range(n):
        j = i
        g = 1
        for c in w:
            p, h = data[c]
            g *= h[j]
            j = p[j]
        if j == i:
            trace += g
    return trace

def check_lower():
    words={w for p,q in product(permutations(range(5)),repeat=2) for w in cycles(p,q) if w}
    assert len(words)==140 and len(blocks)==72 and len(list(basis(5)))==72
    alphabet='abcdefghijklmnopqrstuvwxyzABCDEFG'
    for i in range(8):
        b=blocks[9*i:9*i+9]
        P=[[alphabet.index(c) for c in s] for s in b[:3]]
        assert all(len(s)==26+i for s in b)
        values=[]
        for row,sign in [(3,1),(6,-1)]:
            data=matrices(P,b[row:row+3])
            v={w:evaluate(data,w) for w in words}
            assert [v[t] for t in 'abc']==[0,1,1]
            assert (v['Ab']*v['Bc']*v['Ca']).real==-sign
            values.append(v)
        assert values[0]['AbCaBc'].real-values[1]['AbCaBc'].real==2
        if i==0:
            for sign,v in zip([1,-1],values):
                assert [v[t] for t in ('Ab','Bc','Ca','AbCaBc')]==[1+1j*sign,1j,1,1+sign]
        for r in range(6 if i==0 else 1):
            def val(e):
                return lambda w:e[w]+r*int(all(w.count(c)==w.count(c.upper()) for c in 'abc'))
            x,y=map(val,values)
            for z,other in zip(table(5,x),table(5,y)):
                assert z==other
    print('Dimensions 26 through 33, two triples each, 140 nonempty cyclic traces evaluated per triple')
    print('All 72 x 72 entries agree polynomially in the free dimension and padding')
    print('Fixed triples at D >= 26. Gaps K = 2, T = -2')


def small():
    """Verify the two-zero class in dimension four and every dimension from eight onward."""
    cases = [([[2, 1, 3, 0], [2, 3, 0, 1], [2, 3, 0, 1]], ['-++-', '-++-', '---+']), ([[1, 2, 0, 3], [1, 0, 3, 2], [1, 0, 3, 2]], ['+-++', '+-+-', '+++-'])]
    tables = []
    for p, h in cases:
        data = matrices(p, h)
        assert [evaluate(data, w) for w in 'abc'] == [1, 0, 0]
        tables.append(data)
    assert [evaluate(data, 'AbCaBc') for data in tables] == [4, 0]
    # Polynomial of degree at most four in the padding size. Only r=0 or r>=4 is physical.
    for r in range(5):

        def extendval(data):
            return lambda w: evaluate(data, w) + r * int(w.count('b') - w.count('B') + 2 * (w.count('c') - w.count('C')) == 0)
        assert list(table(4, extendval(tables[0]))) == list(table(4, extendval(tables[1])))
    # At sizes 2 or 3 append I, shift and clock instead. At most one
    # factor can involve a balanced pair from each of b and c.
    def extra(word,root):
        offset=exp=0
        for c in word:
            offset+=(c=='b')-(c=='B')
            exp+=offset*((c=='c')-(c=='C'))
        if offset or word.count('c')!=word.count('C'):return 0
        return {0:1,1:root,-1:root.conjugate()}[exp]
    for r in [2,3]:
        for root in (1,-1,1j):
            def more(data):
                return lambda w:evaluate(data,w)+r*extra(w,root)
            assert list(table(4,more(tables[0])))==list(table(4,more(tables[1])))
    print('One spectator fails for two zero traces at D = 4 and D >= 6')
from itertools import combinations
F = Fraction

def can(z):
    return min(tuple(sorted(z)), tuple(sorted((mincyc(t[::-1].swapcase()) for t in z))))

@lru_cache(None)
def el(p, q):
    u = cycles(p, q)
    return (can([w for w in u if w]), u.count(''))

def combo(x, y, D):
    d = Counter()
    for p, v in x.items():
        for q, w in y.items():
            z, k = el(p, q)
            d[z] += v * w * D ** k
    return d

def times(p, q):
    return tuple((p[i] for i in q))

def tran(i, j, n):
    return tuple((j if t == i else i if t == j else t for t in range(n)))

def j(x, h):
    """Double the signed LÃƒÆ’Ã‚Â¼ders update, so no denominators are needed in the search."""
    d = Counter()
    for k, v in x.items():
        d[times(h, k)] += v
        d[times(k, h)] += v
    return d

def sym(x):
    return {p: v for p, v in x.items() if p <= inv(p)}

def rref(x, w, U):
    """Reduce one row, carrying through its formal linear combination of measurements."""
    while x:
        k = min(x)
        if not x[k]:
            del x[k]
            continue
        if k not in U:
            return k
        z, q = U[k]
        r = F(x[k], z[k])
        for a, b in z.items():
            x[a] -= r * b
        for a, b in q.items():
            w[a] -= r * b
    return None

def generate(n):
    """Construct a spanning set by adjoining transpositions on both sides."""
    U = {}
    el = [(str(i + 1) + str(j + 1), tran(i, j, n)) for i, j in combinations(range(n), 2)]
    I = tuple(range(n))
    todo = [((), Counter({I: 1}))]
    accepted = []
    while todo:
        next_ = []
        for word, x in todo:
            y = Counter(sym(x))
            w = Counter({word: 1})
            k = rref(y, w, U)
            if k is None:
                continue
            U[k] = (y, w)
            accepted.append((word, x))
            next_.extend(((word + (name,), j(x, t)) for name, t in el))
        todo = next_
    return (U, accepted)

def generate_cert(D):
    """Find candidate recipes at a chosen integer dimension. Word tuples are unnormalized."""
    U, G = generate(5)
    V = {}
    for a, x in G:
        for b, y in G:
            z = combo(x, y, D)
            w = Counter({(a, b): 1})
            k = rref(z, w, V)
            if k is None:
                continue
            V[k] = (z, w)
    for zeros, jobs in [('', ['A Ba b', 'A B ab', 'AB ab', 'A Ba Cb c -A Bc Ca b']), ('aA', ['Ab B Ca c', 'AB Ca b c', 'AC Ba b c', 'AC Ba bc +Ab Bc Ca', 'AB Ca bc +Ab Bc Ca']), ('bB', ['Ab Bc Ca'])]:
        if zeros:
            for h in sorted({el(p, q)[0] for p, q in product(permutations(range(5)), repeat=2)}):
                if any((len(t) == 1 and t in zeros for t in h)):
                    y = Counter({h: 1})
                    q = Counter({h: 1})
                    k = rref(y, q, V)
                    if k is not None:
                        V[k] = (y, q)
        for m in jobs:
            z = Counter()
            for i, t in enumerate(m.replace(' -', ';-').replace(' +', ';+').split(';')):
                z[tuple(t.strip('+-').split())] = -1 if t[0] == '-' else 1
            target = dict(z)
            w = Counter()
            assert rref(z, w, V) is None
            vals = {t: -p for t, p in w.items() if p}
            yield (zeros, m, target, vals)

def symbolic():
    """Verify every candidate as a Laurent polynomial. Yield each target and its physical recipe. A row (u,v) maps to (c,k), giving c D^k times a sign correlation with v before the stage and reversed u afterwards."""
    gens = dict(generate(5)[1])
    assert len(gens) == 72
    permitted = ''
    count = 0
    # Use two candidate points, then verify all formal coefficients independently.
    for (s, m, target, a), (t, n, other, b) in zip(generate_cert(2), generate_cert(7), strict=True):
        assert (s, m, target) == (t, n, other) and set(a) == set(b)
        if s not in permitted:
            permitted += s
        z = Counter()
        recipe = {}
        for key in a:
            k, = [e for e in range(-3, 2) if a[key] / b[key] == F(2, 7) ** e]
            c = a[key] * F(2) ** (-k)
            if isinstance(key[0], str):
                assert any((len(v) == 1 and v in permitted for v in key))
                z[key, k] += c
                continue
            u, v = key
            recipe[u, v] = (c * 2 ** (len(u) + len(v)), k + 5)
            for p, g in gens[u].items():
                for q, h in gens[v].items():
                    term, l = el(p, q)
                    z[term, k + l] += g * h * c
        assert z == Counter({(t, 0): w for t, w in target.items()})
        print('Exact recipe', m, 'terms', len(a), 'zero slots', permitted or 'none')
        yield (m, recipe)
        count += 1
    assert count == 10
def dimension_three():
    """Extract T for D=3 when the first direct trace vanishes."""
    rows = {}
    def include(name,row):
        row=row.copy()
        weights=Counter({name:1})
        k=rref(row,weights,rows)
        if k is not None:
            rows[k]=(row,weights)
    for u,x in generate(5)[1]:
        for v,y in generate(5)[1]:
            include((u,v),combo(x,y,3))
    # The alternating tensor on four indices is zero in dimension three.
    relation=Counter()
    for s in permutations((1,2,3,5)):
        sign=(-1)**sum(a>b for i,a in enumerate(s) for b in s[i+1:])
        p=s+(0,4)
        todo=set(range(6))
        words=[]
        while todo:
            j=min(todo)
            w=''
            while j in todo:
                todo.remove(j)
                w+=W[j]
                j=p[j]
            words.append(red(w))
        relation[can([w for w in words if w])]+=sign*3**words.count('')
    include('alternating',relation)
    for term in sorted(set(relation)|{el(p,q)[0] for p,q in product(permutations(range(5)),repeat=2)}):
        if 'a' in term or 'A' in term:
            include(('zero',term),Counter({term:1}))
    target=Counter({('Ab','Bc','Ca'):1})
    w=Counter()
    assert rref(target,w,rows) is None
    assert w['alternating']!=0
    # Re-evaluate the complete identity without elimination.
    ans=Counter({('Ab','Bc','Ca'):1})
    gens=dict(generate(5)[1])
    for key,coeff in w.items():
        if not coeff: continue
        if key=='alternating': row=relation
        elif key[0]=='zero': row={key[1]:1}
        else: row=combo(gens[key[0]],gens[key[1]],3)
        for term,value in row.items(): ans[term]+=coeff*value
    assert not any(ans.values())
    print('Dimension three recovers T when tr(A)=0. One four-index identity used.')
    return {(u,v):-c*3**5*2**(len(u)+len(v)) for key,c in w.items() if isinstance(key,tuple) and key[0]!='zero' and c for u,v in [key]}


if __name__ == '__main__':
    check_lower()
    small()
    list(symbolic())
    dimension_three()
