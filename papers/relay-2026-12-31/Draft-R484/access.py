"""R484. Exact permutation numerators, finite sign detectors and a direct matrix check."""
from fractions import Fraction as Q
from itertools import product
from math import comb
import numpy as np

I = tuple(range(6))
LONG = '13- 26- 45- 24+ 12+ 36+ 56+ 45- 24+ 15+'
SHORT = '13- 26- 45- 12+ 46+ 24+'
PAIRS = ['12 45', '12 56', '23 45', '23 56']

def swap(s):
    a,b = (int(c)-1 for c in s[:2])
    u = list(I)
    u[a],u[b] = u[b],u[a]
    return tuple(u)

def compose(p,q):
    return tuple(p[i] for i in q)

def cycles(p):
    left = set(I)
    total = 0
    while left:
        k = min(left)
        while k in left:
            left.remove(k)
            k = p[k]
        total += 1
    return total

def chsh(a,b,c,d):
    return -a+b+c+d

def expand(word):
    # Multiply on the left and right by I + sign*S, omitting 1/4.
    state = {I:1}
    for key in word.split():
        a = swap(key)
        b = 1 if key[2]=='+' else -1
        nxt = {}
        for h,n in state.items():
            for i,j in product(range(2),repeat=2):
                t = compose(a,h) if i else h
                if j:t=compose(t,a)
                nxt[t] = nxt.get(t,0)+n*b**(i+j)
        state=nxt
    def trace(mask):
        g=I
        for k in mask.split():g=compose(g,swap(k))
        ans=[0]*7
        for h,n in state.items():ans[cycles(compose(g,h))]+=n
        return ans
    rows=[trace(p) for p in PAIRS]
    return trace(''),[chsh(*a) for a in zip(*rows)],rows

def evaluate(a,m):
    return sum(x*m**i for i,x in enumerate(a))

def shift(a):
    return [sum(x*comb(i,j)*2**(i-j) for i,x in enumerate(a) if i>=j)
            for j in range(7)]

def rational_proof():
    p,h,rows=expand(LONG)
    a,b=shift(p),shift(h)
    assert a==[185856,574592,709056,449920,155264,27648,1984]
    assert b==[464640,1397504,1671280,1025960,342520,59096,4120]
    print('Universal preparation. Coefficients in increasing powers of m-2.')
    print('Success',a)
    print('CHSH numerator',b)
    assert min(Q(x,y) for x,y in zip(b,a)) == Q(515,248)
    assert min(Q(x,4**10*comb(6,i)*2**(6-i)) for i,x in enumerate(a)) == Q(31,16384)
    assert rows[0]==[-v for v in p]
    assert evaluate(p,1)==evaluate(h,1)==0
    print('Uniform lower bounds on success and CHSH: 31/16384 and 515/248')
    # For a sector (n,m), multiply both contributions by D**6.
    # The remaining weight n**6 >= 1 multiplies these two polynomials.
    excess = [y-2*x for x,y in zip(a,b)]
    assert min(a)>0 and min(excess)>0
    p_floor,excess_floor = Q(a[0],4**10),Q(excess[0],4**10)
    assert p_floor==Q(363,2048) and excess_floor==Q(363,4096)
    assert excess_floor/10==Q(363,40960)
    print('Sharp lower bounds on D^6 times success and CHSH excess:',
          p_floor,excess_floor)

def readout_cost():
    # Normalized moving traces in S3 and the two-setting width threshold.
    nonidentity = [swap(e) for e in ('12','13','23')]
    nonidentity += [compose(swap(a),swap(b)) for a,b in [('12','23'),('23','12')]]
    assert len(set(nonidentity+[I]))==6
    # cycles() counts all six slots, three of which are fixed here.
    width = sum(Q(1,7**(6-cycles(g))) for g in nonidentity)
    assert width==Q(23,49)
    threshold = (Q(1,2)-width)/4
    assert threshold==Q(3,392)
    print('Pure-swap width bound and necessary L*theta threshold:',width,threshold)

def direct(word):
    # Separate Hilbert-space calculation, six two-level multiplicity factors.
    indices=np.arange(64).reshape([2]*6)
    def mat(e):
        a,b=(int(c)-1 for c in e[:2])
        return np.eye(64,dtype=np.int64)[indices.swapaxes(a,b).ravel()]
    K=np.eye(64,dtype=np.int64)
    for e in word.split():
        K=K+(1 if e[2]=='+' else -1)*mat(e)@K
    x=K@K.T
    p,h,rows=expand(word)
    assert x.trace()==evaluate(p,2)
    ans=[]
    for key,r in zip(PAIRS,rows):
        u,v=key.split()
        num=int((mat(u)@mat(v)@x).trace())
        assert num==evaluate(r,2)
        ans.append(Q(num,int(x.trace())))
    score=chsh(*ans)
    m=len(word.split())
    prob=Q(int(x.trace()),64*4**m)
    assert score==Q(evaluate(h,2),evaluate(p,2))
    print('m=2,',m,'logical tests. Probability',prob,'CHSH',score)
    print('Correlations',', '.join(map(str,ans)))
    return prob,score

def gauge():
    # Full sign after resetting a maximally mixed n-dimensional moving factor.
    for n in range(1,9):
        S=np.eye(n*n,dtype=np.int64)[np.arange(n*n).reshape(n,n).T.ravel()]
        U=np.eye(n*n,dtype=np.int64)
        for s in [1,-1]:
            plus,minus=U+s*S,U-s*S
            assert not np.any(plus@minus)
            assert plus.trace()==n*(n+s) and minus.trace()==n*(n-s)
    print('Gauge reset kernels n=1..8 checked.')
    # For a hidden Pauli gauge, the first three conjugated swaps give a
    # deterministic majority read of the untouched multiplicity swap.
    u=np.eye(2,dtype=np.int64)
    X=u[::-1]
    Z=np.diag([1,-1])
    S=np.eye(4,dtype=np.int64)[[0,2,1,3]]
    full=np.kron(S,S)
    M=np.kron(np.eye(4,dtype=np.int64),S)
    E=np.eye(16,dtype=np.int64)
    def read(G):
        V=np.kron(np.kron(G,u),np.eye(4,dtype=np.int64))
        return V.T@full@V
    obs=[read(G) for G in [u,Z,X]]
    assert all(np.array_equal(x@y,y@x) for x,y in product(obs,repeat=2))
    block={-1:[],1:[]}
    for bits in product([-1,1],repeat=3):
        P=E.copy()
        for b,V in zip(bits,obs):P=P@(E+b*V)
        vote=1 if sum(bits)>0 else -1
        assert np.array_equal(M@P,vote*P)
        block[vote].append(P)
    for b,els in block.items():
        assert np.array_equal(sum(els),4*(E+b*M))
    print('All 8 physical sign strings give the exact logical majority effect.')

if __name__=='__main__':
    rational_proof()
    assert direct(LONG)==(Q(363,131072),Q(5,2))
    assert direct(SHORT)==(Q(15,4096),Q(51,20))
    gauge()
    readout_cost()
