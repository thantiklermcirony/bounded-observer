"""R486. Synthetic rank, insertion and prediction checks. Python 3.11 and NumPy."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
import numpy as np


# The two-state comparisons use exact rational arithmetic throughout.
def entries(f):
    return tuple(tuple(f(i, j) for j in (0, 1)) for i in (0, 1))


def prod(A, B):
    return entries(lambda i,j: sum(A[i][k]*B[k][j] for k in (0, 1)))


def add(A, B):
    return entries(lambda i,j: A[i][j]+B[i][j])


def sub(A, B):
    return entries(lambda i,j: A[i][j]-B[i][j])


def mag(A):
    return entries(lambda i,j: abs(A[i][j]))


def inv(A):
    ((a,b),(c,d)) = A
    return entries(lambda i,j: Q(((d,-b),(-c,a))[i][j], a*d-b*c))


def total(A):
    return sum(sum(map(abs, row)) for row in A)


def minor(x, y):
    return ((1, x), (1, y))


def effect(H, S):
    return prod(prod(inv(H),sub(S,H)),inv(H))


def vertex(C):
    assert all(sum(row) == 0 for row in C)
    return max(sum(abs(C[0][j]+z*C[1][j]) for j in (0,1))/2 for z in (0,1))


def insertion():
    p,q = Q(1,50), Q(2,25)
    H,S = minor(0,1), minor(p,1-q)
    C = effect(H,S)
    assert C == ((-p,p),(p+q,-p-q))
    assert vertex(C) == max(p,q)
    print("Readable bit: sharp insertion TV", vertex(C), "row-sum bound", total(C)/2)
    r = Q(1,200)
    U = ((0,r),(0,r))
    R = mag(inv(H))
    RU = prod(R,U)
    assert max(map(sum,RU)) < 1
    L = prod(inv(sub(((1,0),(0,1)),RU)),R)
    J = sub(L,R)
    B = mag(sub(S,H))
    W = add(add(prod(prod(J,B),L),prod(prod(R,B),J)),prod(prod(L,add(U,U)),L))
    bound = vertex(C)+total(W)/2
    tests = 0
    # Include corners outside the probability box. The inverse bound holds there too.
    for a,b,c,d in product((-r,r), repeat=4):
        h = minor(a,1+b)
        s = minor(p+c,1-q+d)
        de = mag(sub(effect(h,s),C))
        assert all(de[i][j] <= W[i][j] for i,j in product((0,1), repeat=2))
        assert vertex(effect(h,s)) <= bound
        tests += 1
    print("Radius",r,"certified insertion TV at most",bound,"corners",tests)


class Bit:
    """States 0,1. Reading can err. Set prepares 1. Walk announces the next state."""
    def __init__(self, err, up, down):
        self.read = (err, 1-err)
        self.walk = (up, 1-down)
        self.H = minor(*self.read)
        self.short = {(a,y): entries(lambda i,j: self.slot(i,a,y,j))
                      for a in range(3) for y in range(2)}

    def step(self, i,a,y):
        p = (self.read[i], Q(1), self.walk[i])[a]
        return (p if y else 1-p), (i,1,y)[a]

    def slot(self, i,a,y,j):
        p,k = self.step(i,a,y)
        return p*(self.read[k] if j else 1)


def prediction():
    A = Bit(Q(0),Q(20,1000),Q(80,1000))
    B = Bit(Q(1,1000),Q(21,1000),Q(82,1000))
    c = tuple(map(sum, zip(*mag(inv(A.H)))))
    b = tuple(map(sum, mag(inv(B.H))))
    D = mag(sub(A.H,B.H))
    delta = [entries(lambda i,j: sum(abs(A.short[a,y][i][j]-B.short[a,y][i][j])
                                      for y in (0,1))) for a in range(3)]
    m = tuple(max(sum(d[i][j]*b[j] for j in (0,1)) for d in delta) for i in (0,1))
    slope = sum(c[i]*(m[i]+sum(D[i][j]*b[j] for j in (0,1))) for i in (0,1))/2
    assert total(D)>0 and slope>0
    # Compare every adaptive policy by maximizing the two continuation subtrees.
    @lru_cache(None)
    def best(n,i,x,y):
        if n == 0 or min(x,y) == 0:
            return abs(x-y)/2
        vals = []
        for a in range(3):
            val = Q(0)
            for bit in (0,1):
                p,l = A.step(i,a,bit)
                q,r = B.step(i,a,bit)
                assert l == r
                val += best(n-1,l,x*p,y*q)
            vals.append(val)
        return max(vals)

    for n in range(1,9):
        gap = best(n,0,Q(1),Q(1))
        bound = m[0]/2+(n-1)*slope
        assert 0 < gap <= bound < 1
        if n in (1,4,8):
            print("Adaptive bit: depth",n,"optimal TV %.8f <= %.8f" % (gap,bound))
    for n in (1,2,5,10,100,1000):
        eta = Q(1,100000)
        assert Q(99,100)*n*eta <= 1-(1-eta)**n <= n*eta
    print("Rank one: 6 exact rare-click checks of the linear slope.")


def ring():
    for m in range(2,9):
        words = list(product((0,1),repeat=m))
        again, ignored = 0,0
        records = set()
        for w in words:
            s = w
            r = []
            for _ in range(2*m):
                r.append(s[0])
                s = s[1:]+s[:1]
            assert tuple(r[:m]) == tuple(r[m:]) == w
            records.add(tuple(r[:m]))
            again += r[0] == r[m-1]
            ignored += r[0] == r[m]
        assert len(records) == 2**m
        assert again*2 == ignored == len(words)
    print("Stationary rotations: 7 identity minors of sizes 4 to 256, insertion change 1/2.")


def quantum():
    # Hidden qubit. A carrier swap prepares the hidden state or measures a hidden effect.
    # Compare a partial replacement by a mixed state with no extra call.
    rng = np.random.default_rng(486)
    I = np.eye(2)
    P = [(I+s)/2 for s in (np.array([[0,1],[1,0]]),
         np.array([[0,-1j],[1j,0]]),np.diag([1,-1]))]
    states = [I/2,*P]
    effects = [I,*P]
    def scores(x):
        return np.array([np.trace(x @ E).real for E in effects])
    H = np.array(list(map(scores,states)))
    assert np.linalg.matrix_rank(H) == 4
    invH = np.linalg.inv(H)
    n = 0
    for d,t in product((2,3,4),(.01,.08,.3)):
        def density():
            a = rng.normal(size=(2*d,2*d))+1j*rng.normal(size=(2*d,2*d))
            x = a @ a.conj().T
            return x/np.trace(x)
        S = np.array([scores((1-t)*s+t*I/2) for s in states])
        C = invH @ (S-H) @ invH
        for _ in range(12):
            sigma = density()
            # The final yes event is a joint effect after retrieving the hidden qubit.
            F = density()
            F /= np.linalg.eigvalsh(F).max()
            reduced = np.trace(sigma.reshape(2,d,2,d),axis1=0,axis2=2)
            actual = np.trace(F @ (t*(np.kron(I/2,reduced)-sigma)))
            fitted = 0j
            for j,E in enumerate(effects):
                Z = np.trace((np.kron(E,np.eye(d))@sigma).reshape(2,d,2,d),axis1=0,axis2=2)
                for i,s in enumerate(states):
                    fitted += C[j,i]*np.trace(F @ np.kron(s,Z))
            assert abs(actual-fitted)<1e-12
            assert abs(fitted) <= np.abs(C).sum()/2+1e-12
            n += 1
    print("Quantum memory:",n,"joint-state insertion identities and bounds passed.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    insertion()
    prediction()
    ring()
    quantum()
