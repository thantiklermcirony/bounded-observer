"""Matrix checks for R166. No laboratory data. Python >= 3.10, NumPy."""
from itertools import product
from functools import reduce
from math import pi, sin, cos, sqrt
import numpy as np

I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
def adj(A): return A.conj().T
def tau(A): return np.trace(A)/len(A)
def p(A): return abs(tau(A))**2
def eq(a,b): np.testing.assert_allclose(a,b,atol=2e-11,rtol=0)
def half(A): return (np.eye(len(A))+1j*A)/sqrt(2)
def randU(rng,d):
    z = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    return np.linalg.qr(z)[0]
def tensor(*xs): return reduce(np.kron,xs)
def probe(deg):
    a = deg*pi/180
    L = tensor(X,I)
    R = cos(a)*tensor(I,Z)+sin(a)*tensor(Z,X)
    B,C = half(L),half(R)
    T = C@C
    return [p(L@R@L@R), p(B@T@B@T), p(B@T@adj(B)@T)]

def run():
    rng = np.random.default_rng(166)
    L = tensor(X,I)
    Y0,Y1 = tensor(I,Z),tensor(Z,X)
    count = 0
    for k in range(11):
        for word in product([0,1],repeat=k):
            vals = [p(reduce(np.matmul,([L,Y][j] for j in word),np.eye(4))) for Y in [Y0,Y1]]
            assert vals==[float(word.count(1)%2==0 and word.count(0)%2==0)]*2
            count += 1
    print(count,"whole-toggle words at both endpoints, including identity.")
    for deg in range(91):
        a = deg*pi/180
        eq(probe(deg),[cos(2*a)**2,sin(a)**4,cos(a)**4])
        if deg in [0,30,45,90]:print("Angle %2d. Bare %.6f, direct %.6f, echo %.6f."%(deg,*probe(deg)))
    for d in (2,4,6,8,12):
        for _ in range(11):
            H,G = [u@tensor(Z,np.eye(d//2))@adj(u) for u in (randU(rng,d),randU(rng,d))]
            B,C = [half(h)*np.exp(1j*rng.normal()) for h in (H,G)]
            T = C@C
            q = np.linalg.norm(H@G-G@H)**2/(4*d)
            eq([p(B),p(B@B),p(B@T@B@T),p(B@T@adj(B)@T)],[.5,0,q*q,(1-q)**2])
    print("55 random rephased pairs in five dimensions.")
    # Index 0 is the FIRST cut here. Lean's Fin n indexes in reverse order.
    examples = 0
    for n,m in product(range(1,5),[1,2,3]):
        d = (2**n)*m
        basis = randU(rng,d)
        def mix(A):return basis@A@adj(basis)
        axes = [mix(tensor(*(Z if k==j else I for k in range(n)),np.eye(m))) for j in range(n)]
        turns = [half(A)*np.exp(1j*rng.normal()) for A in axes]
        moves = []
        for j in range(n):
            s = m*2**(n-j-1)
            V = np.zeros((d,d),complex)
            for b in range(2**(j+1)):
                V[(b^1)*s:((b^1)+1)*s,b*s:(b+1)*s] = randU(rng,s)
            moves.append(mix(V))
        reads = []
        for j,(B,V) in enumerate(zip(turns,moves)):
            eq(adj(V)@V,np.eye(d))
            reads += [p(B)-.5,p(B@B),p(B@V@adj(B)@adj(V))]
            for A in turns[:j]:
                reads += [p(A@B@B@A@B@B),p(A@V@A@adj(V))]
        eq(reads,0)
        assert len(reads)==n*n+2*n
        for signs in product([-1,1],repeat=n):
            P = np.eye(d)
            for s,A in zip(signs,axes):P = P@((np.eye(d)+s*A)/2)
            eq(P@P,P)
            eq(P.trace(),m)
        if n>=2:assert np.linalg.norm(moves[0]@moves[1]-moves[1]@moves[0])>1e-5
        examples += 1
    print(examples,"triangular designs. All sectors checked through 4 questions and 48 levels.")
    B = half(Z)
    eq([p(B),p(B@B),p(B@X@adj(B)@X),p(np.linalg.matrix_power(B,6)),p(B@X@B@X)],[.5,0,0,0,1])
    print("Duplicate bit fails preservation, although all the other tests pass.")
    print("PASS. Constructed examples only.")

if __name__=='__main__':run()
