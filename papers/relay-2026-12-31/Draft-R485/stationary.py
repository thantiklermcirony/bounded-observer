"""Stationary finite-memory tests, using only the Python standard library.
All ranks are dimensions over the two-element field. Checks are noiseless.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from random import Random


def basis(vectors):
    pivots = {}
    for v in vectors:
        while v:
            k = v.bit_length()
            if k not in pivots:
                pivots[k] = v
                break
            v ^= pivots[k]
    return tuple(pivots.values())


def rank(vectors):
    return len(basis(vectors))


def raw(j, L, r):
    # Each bit of a mask is the coefficient of one independent fair bit.
    block, t = divmod(j, L*2**r)
    b, i = divmod(t, L)
    return ((1 << i) | (b << L)) << ((L+r)*block)


def window(j, n, L, r):
    x = [raw(j+t,L,r) for t in range(n+1)]
    return [a^b for a,b in zip(x,x[1:])]


def check_stream(L, r):
    m = L*2**r
    points = [raw(t,L,r) for t in range(m)]
    assert len(set(points)) == m and min(points)>0
    assert not set(points).intersection(raw(m+t,L,r) for t in range(m))
    # Verify the reversal by coefficients on one block.
    for t in range(m):
        b,i = divmod(t,L)
        flipped = (1<<(L-1-i)) ^ (((1<<r)-1)<<L) ^ (b<<L)
        assert flipped == points[m-1-t]
    same = 0
    for t in range(m):
        runs = window(t,L+1,L,r)
        assert rank(runs[:L]) == L
        assert rank(raw(t+i,L,r) for i in range(L+1)) == L+1
        same += (runs[0]==runs[L])
    assert same == (L-1)*(2**r-1)
    return Q(1,4) + Q(3*same,4*m)


def mixing_stream(L,r):
    m = L*2**r
    def block(part):
        xs = [raw(i,L,r) << ((L+r+1)*part) for i in range(m)]
        a = 1 << ((L+r+1)*(part+1)-1)
        return [(xs,2),([a]+xs,1),(xs+[a],1)]
    equal = total = 0
    for (a,wa),(b,wb) in product(block(0),block(1)):
        x = a+b
        for t in range(len(a)):
            assert rank(x[t:t+L+1])==L+1
            same = x[t]^x[t+1] == x[t+L]^x[t+L+1]
            total += wa*wb
            equal += wa*wb*same
    assert Q(equal,total)==Q(2*(L-1)*(2**r-1),2*m+1)
    return Q(1,4) + Q(3*equal,4*total)


def response(x, checks):
    return sum(((x & y).bit_count()%2) << k for k,y in enumerate(checks))


def support(t, n, L, r):
    # Columns in the actual n-slot record produced by each independent seed bit.
    w = window(t,n,L,r)
    return basis(sum(((v>>b)&1)<<j for j,v in enumerate(w))
                 for b in range(max(w).bit_length()))


def finite_code(n, L, r, s):
    # A deterministic fixture of commuting physical Pauli observables.
    # All validation below is exact, with every phase pair included.
    rng = Random(485)
    A = [0]*n
    for i in range(n):
        for j in range(i,n):
            if rng.getrandbits(1):
                A[i] |= 1<<j
                A[j] |= 1<<i
    X = [rng.getrandbits(n) for _ in range(s)]
    Z = [response(x,A) for x in X]
    assert rank(X)==s
    assert all(((x&v).bit_count()+(y&u).bit_count())%2==0
               for x,y in zip(X,Z) for u,v in zip(X,Z))
    m = L*2**r
    spans = [support(t,n,L,r) for t in range(m)]
    reads = {v:(response(v,Z),response(v,X)) for p in spans for v in p}
    tests,maxrank = 0,0
    for u,v in combinations_with_replacement(spans,2):
        d = 2*rank(u+v)
        observed = rank(a for x in u+v for a in reads[x])
        assert observed==d, (observed,d)
        maxrank = max(d,maxrank)
        tests += 1
    assert tests == m*(m+1)//2
    print('Exact code: L',L,'r',r,'m',m,'carriers',n,'commuting checks',s,'qubits',n-s)
    print('Phase pairs',tests,'largest Pauli difference-space dimension',maxrank)


def first_arrival(d, L):
    # Equal Weyl matrices on two d-level factors preserve the relative coordinate.
    pairs = list(product(range(d),repeat=2))
    assert len({((i+j)%d,(i-j)%d) for i,j in pairs}) == d*d
    for a,b in pairs:
        for i,j in pairs:
            u,v = (i+a)%d,(j+a)%d
            assert (u-v)%d==(i-j)%d
            assert (u+v)%d==(i+j+2*a)%d
            assert (b*u+b*v-2*a*b)%d == (b*(i+j))%d
    # Three label draws determine the two endpoint gates at separation L.
    hits = sum(x==y==z==(0,0) for x,y,z in product(pairs,repeat=3))
    assert hits==1
    print('Two-factor example: d',d,'first distinguishing call',L+1,
          'two reference scores',Q(1,d**6),'versus',Q(1,d**8))


def reversible_test():
    # Classical two-state environment, diagonal joint reversible map.
    # At each call evolve an unbiased carrier bit together with a hidden bit
    # by an equal mixture of identity and interchange.
    idx = list(product(range(2),repeat=2))
    def entry(i,j):
        return Q(int(i==j)+int(i==j[::-1]),2)
    g = [[entry(i,j) for j in idx] for i in idx]
    assert all(sum(row)==1 for row in g)
    assert all(g[i][j]==g[j][i] for i,j in product(range(4),repeat=2))
    M = [[sum(g[2*i+a][2*j+b] for a,b in idx)/2 for j in range(2)] for i in range(2)]
    sq = [[sum(M[i][k]*M[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    assert all(sum(g[i][k]*g[k][j] for k in range(4))==g[i][j] for i,j in product(range(4),repeat=2))
    L = [[sum(g[2*i+a][2*j+b] for b in range(2))/2 - M[i][j]/2
          for j in range(2)] for i,a in idx]
    assert all(M[i][j]-sq[i][j]==2*sum(row[i]*row[j] for row in L) for i,j in idx)
    gap = sum(M[i][i]-sq[i][i] for i in range(2))
    assert gap==Q(1,4)
    print('Detailed balance: diagonal two-step trace gap',gap,'equals squared leakage')
    tau = [Q(1,3),Q(2,3)]
    g = [[Q(int(i==j)) for j in range(4)] for i in range(4)]
    g[3][0],g[0][0],g[0][3],g[3][3] = Q(1,2),Q(1,2),Q(1,4),Q(3,4)
    assert all(g[i][j]*tau[j%2]==g[j][i]*tau[i%2]
               for i,j in product(range(4),repeat=2))
    m = [[sum(g[2*i+a][2*j+b]*tau[b] for a,b in idx) for j in range(2)] for i in range(2)]
    f = [[sum(g[2*i+a][2*j+b]*tau[b] for b in range(2))-tau[a]*m[i][j]
          for j in range(2)] for i,a in idx]
    gap = 0
    for i,j in idx:
        direct = sum(g[2*i+a][k]*g[k][2*j+b]*tau[b] for a,b in idx for k in range(4))
        difference = direct-sum(m[i][k]*m[k][j] for k in range(2))
        assert difference == sum(row[i]*row[j]/tau[k%2] for k,row in enumerate(f))
        if i==j: gap+=difference
    print('Biased hidden bit: diagonal trace gap',gap,'equals weighted squared leakage')


if __name__=='__main__':
    for L in range(2,10):
        for r in range(1,9):
            assert check_stream(L,r)>Q(1,4)
    print('64 stationary clocks passed. L=2 r=6 endpoint score',check_stream(2,6))
    for L in range(2,8):
        for r in range(1,7):
            assert mixing_stream(L,r)>Q(1,4)
    print('36 mixing clocks passed. L=2 r=6 endpoint score',mixing_stream(2,6))
    for L,r in [(2,6),(3,7),(8,11)]:
        m = L*2**r
        print('L',L,'r',r,'guaranteed exact asymptotic rate at least',1-Q(4*(L+r),m))
    finite_code(96,2,6,60)
    first_arrival(3,4)
    reversible_test()
