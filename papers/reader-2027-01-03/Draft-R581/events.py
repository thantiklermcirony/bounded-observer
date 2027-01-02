"""Matched integer counters and a three-event slip test. No device calls."""
from itertools import permutations
from collections import defaultdict
from fractions import Fraction as F
from math import acos, atan2, cos, sin, pi, sqrt
import numpy as np


def adj(A):
    return A.conj().T


def power(A, r):
    return np.linalg.matrix_power(A, int(r))


def fourier(n):
    j = np.arange(n)
    return np.exp(2j*pi*np.outer(j, j)/n)/sqrt(n)


def receiver(n):
    U = fourier(n)
    return U@np.diag([complex(3/5, 4/5)**(2**j) for j in range(n)])@adj(U)


def trank(W, counts, tol=1.e-10):
    # Only probabilities in the label bases are needed for the Gram test.
    n = len(W)
    times = counts[1:]
    C = {j-i:abs(power(W, j-i))**2 for i in counts for j in counts}
    G = np.block([[C[j-i]-C[-i]-C[j]+C[0] for j in times] for i in times])
    eyes = np.eye(n)
    proj = [np.diag(row) for row in eyes]
    A = [power(W, i) for i in times]
    V = np.array([(T@P@adj(T)-P).ravel() for T in A for P in proj])
    assert np.max(abs(G-V@adj(V))) < 1.e-9
    assert np.max(abs(G-G.T)) < 1.e-9
    eig = np.linalg.eigvalsh(G)
    assert np.min(eig)>-tol/5
    rank = int((eig>tol).sum())
    if rank:
        assert eig[-rank] > 10*tol
    return rank


def determinant(exponents, indices):
    # Polynomial in a formal z. Keep powers as signed integer keys.
    coeffs = defaultdict(int)
    for p in permutations(indices):
        degree = sum(d*k for d,k in zip(exponents,p))
        inversions = sum(x>y for j,y in enumerate(p) for x in p[:j])
        coeffs[degree] += (-1)**inversions
    return {k:c for k,c in coeffs.items() if c}


def angle(U):
    return acos(min(1., max(0., abs(U[0,0]))))


def rot(x):
    return np.array([[cos(x),-sin(x)],[sin(x),cos(x)]])


def hit(S,W,K,m,n):
    A = adj(power(W,n))@K@power(S,m)
    return float(sum(abs(np.diag(A))**2)/np.linalg.norm(A)**2)


def weights(S,W,r,s,t):
    T = [(0,0),(r,s),(2*r,s+t)]
    # Basis of accepted maps at a single event in row-major vectorization.
    V = [np.kron(power(W,n),power(S,m).conj())[:,[0,3]] for m,n in T]
    for j,n in enumerate([s,t]):
        beta = abs(angle(power(W,n))-angle(power(S,r)))
        assert abs(np.linalg.norm(adj(V[j])@V[j+1],2)-cos(beta)) < 1.e-10
    diff = abs(angle(power(W,s))-angle(power(W,t)))
    p = cos(diff/4)**2
    u = (3+sqrt(5+4*cos(diff)))/6
    def best(w):
        A = sum(x*v@adj(v) for x,v in zip(w,V))
        return float(np.linalg.eigvalsh(A)[-1])
    assert best([.25,.5,.25]) <= p+1.e-10
    assert best([1/3]*3) <= u+1.e-10
    return p,u


tests = 0
for n in range(2,7):
    W=receiver(n)
    for E in [list(range(n+1)), [j*j for j in range(n+1)],
              [2**j-1 for j in range(n+1)]]:
        for a in range(1,n):
            d = [0]+[2**j-2**((j+a)%n) for j in range(n)]
            assert len(set(d))==n+1
            c=determinant(d,E)
            assert abs(c[max(c)])==1
            assert max(c)==sum(x*y for x,y in zip(sorted(d),E))
            # At z=(2+i)/(2-i), clear the denominator and reduce i to 2
            # modulo 5. Only the highest power survives, with 2+i -> 4.
            assert (c[max(c)]*pow(4,max(c)-min(c),5))%5 != 0
            tests+=1
        rank=trank(W,E)
        assert rank==n*n-n, (n,E,rank)
    assert trank(W,list(range(n)))<n*n-n
print(tests,"integer highest-power checks and 15 event-Gram ranks passed in dimensions 2 to 6")

# An unknown initial offset can be absorbed into the accepted converter.
n=3
W=receiver(n)
U=fourier(n)
b=atan2(4,3)
S=U@np.diag([np.exp(1j*(3*b*(2**j)/2 + pi*j/3)) for j in range(n)])@adj(U)
K=power(W,5)@adj(power(S,4))
passed=[]
for m in range(25):
    for k in range(37):
        if hit(S,W,K,4+m,5+k)>1-1.e-10:
            passed.append((m,k))
assert passed==[(6*j,9*j) for j in range(5)]
assert trank(W,[0,9,18,27])==6
print("Offset counter matches, after subtracting (4,5):",passed)
print("Reduced receiver/sender count ratio 3/2, actual period (6,9)")

# Full event rank also allows an exact periodic exception.
W=rot(pi/5)
S=power(W,2)
assert trank(W,[0,2,9])==2
assert all(hit(S,W,np.eye(2),m,n)>1-1.e-10 for m,n in [(0,0),(1,2),(2,9)])
assert all(np.linalg.norm(power(T,5)-power(T,5)[0,0]*np.eye(2))<1.e-12 for T in [S,W])
print("Periodic exception with determinant 5 passed")

# A finite straight record is compatible with an interval of floor rates.
for sgn in [-1,1]:
    for k in range(1,9):
        offset=F(sgn*k,9*24)
        phase=max(F(0),-24*offset)
        for m,n in passed:
            assert ((F(3,2)+offset)*m+phase)//1 == n
print("16 distinct nearby physical floor rates fit the same finite counter data")

rng=np.random.default_rng(581)
def unit():
    R,_=np.linalg.qr(rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)))
    return R

for _ in range(420):
    S,W=unit(),unit()
    weights(S,W,*map(int,rng.integers(1,12,size=3)))
print("420 unknown pairs of complex qubit steps obey both slip bounds")
for r,s,t in [(1,1,5),(2,1,3),(3,2,4)]:
    b=atan2(7,24)
    W,S=rot(b),rot((s+t)*b/(2*r))
    p,u=weights(S,W,r,s,t)
    d=(t-s)*b
    C=[(0,0),(r,s),(2*r,s+t)]
    vals=[hit(S,W,rot(-d/4),m,n) for m,n in C]
    assert max(abs(v-p) for v in vals)<1.e-12
    x=-atan2(sin(d),2+cos(d))/2
    assert abs(sum(hit(S,W,rot(x),m,n) for m,n in C)/3-u)<1.e-12
    if (r,s,t)==(1,1,5):
        assert abs(p-576/625)<1.e-12
        assert F(576,625)**57<F(1,100)<F(576,625)**56
        print("Nonperiodic sharp score %.8f, 57 hits bound %.9f"%(p,p**57))
S,W,K=rot(pi/4),rot(pi/2),rot(pi/8)
p,u=weights(S,W,1,1,2)
assert abs(p-(2+sqrt(2))/4)<1.e-12
assert all(abs(hit(S,W,K,m,n)-p)<1.e-12 for m,n in [(0,0),(1,1),(2,3)])
assert p**30<.01<p**29
print("Maximal slip sharp score %.9f, 30 hits bound %.9f"%(p,p**30))
