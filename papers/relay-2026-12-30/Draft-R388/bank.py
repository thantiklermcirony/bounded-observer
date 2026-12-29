"""Checks for Bank.md. No data inputs. Python 3.11, NumPy 2.3."""
import itertools as it
import math
import numpy as np


def elements(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def connected(P, A):
    S = A & -A
    while True:
        T = S | sum(1 << x for x in elements(A ^ S)
                    if P[x] & S or any(P[y] >> x & 1 for y in elements(S)))
        if S == T:
            return S == A
        S = T


def peel(P, A):
    if A.bit_count() == 1:
        return [(1, (elements(A)[0],))]
    for x in elements(A):
        if (not P[x] & A or not any(P[y] >> x & 1 for y in elements(A))):
            T = A ^ (1 << x)
            if connected(P, T):
                words = peel(P, T)
                return ([(sgn, w+(x,)) for sgn, w in words] +
                        [(-sgn, (x,)+w) for sgn, w in words])
    raise AssertionError("No removable extremum")


def allowed(P, w):
    I = 0
    for a in w:
        if P[a] & ~I:
            return False
        I |= 1 << a
    return True


def check_minimal_bank(P):
    m = len(P)
    ideals = [I for I in range(1 << m)
              if all(not P[a] & ~I for a in elements(I))]
    # Every mark linked to its own transitions in a bank with one state per charge.
    # Feasibility means each link is both well-defined and correct in reverse.
    values = {}
    ok = True
    for I in ideals:
        for a in range(m):
            key = (a, I.bit_count()-((I >> a) & 1))
            val = I ^ (1 << a) in ideals
            ok &= values.setdefault(key, val) == val
    def inc(i, j):
        return i != j and not (P[i] >> j & 1 or P[j] >> i & 1)
    forbidden = any((P[y] >> x & 1) and inc(z, x) and inc(z, y)
                    for x, y, z in it.permutations(range(m), 3))
    assert ok == (not forbidden)
    return ok


def orders():
    seen = simple = joined = terms = 0
    for m in range(1, 6):
        for P in it.product(*(range(1 << i) for i in range(m))):
            if any(P[k] & ~p for p in P for k in elements(p)):
                continue
            seen += 1
            simple += check_minimal_bank(P)
            if connected(P, (1 << m)-1):
                joined += 1
                words = peel(P, (1 << m)-1)
                terms += len(words)
                assert len(words) == len(set(w for _, w in words)) == 2**(m-1)
                assert sum(allowed(P, w) for _, w in words) == 1
    assert seen == 407
    print("Orders, one-level-per-charge feasible, connected, bracket words:",
          seen, simple, joined, terms)


def low(d):
    return np.diag(np.arange(1, d, dtype=float), 1)


def bracket(B):
    # Chain with order 0,1,...,s-1, appending the next maximal element.
    X = B[0]
    for Y in B[1:]:
        X = Y@X - X@Y
    return X


def geometry():
    rng = np.random.default_rng(388)
    for s in range(2, 7):
        # One large donor with each event tied to a different transition.
        B = []
        for i in range(s):
            A = np.zeros((s+1,s+1))
            A[s-i-1,s-i] = np.sqrt((i+1)*(s-i))
            B.append(A)
        C = bracket(B)
        assert np.count_nonzero(C) == 1 and abs(C[0,-1] - math.factorial(s)) < 1e-9
        for _ in range(10):
            # Two sufficiently large donors, each missing a different mark.
            # Together they possess every mark and can hold 2s units.
            L = np.eye(s+1)
            D = []
            for i in range(s):
                J = [np.diag(rng.integers(-3,4,s).astype(float),1) for _ in range(2)]
                D.append((i != 0)*np.kron(J[0],L)+(i != s-1)*np.kron(L,J[1]))
            assert np.count_nonzero(bracket(D)) == 0
    print("Exact chain bracket support through 6. Fifty split-donor brackets vanish.")
    print("Chain size | pair budget lower / s^2 | explicit / s^2 | dimer cap / s")
    for s in (2, 4, 16, 64, 256):
        c = [math.sqrt(x*(s+1-x)) for x in range(1,s+1)]
        lo = (s/2)**(1-1/s)*math.exp(math.lgamma(s+1)/s)
        assert lo <= sum(c)+1e-10
        print(f"{s:3d} {lo/s**2:.6f} {sum(c)/s**2:.6f} {5*max(c)/s:.6f}")


def dilation(B, n):
    # Two marks and n bank levels, ordered 00,10,01,11 on the marks.
    H = np.zeros((4*n,4*n))
    for i in range(4):
        for a in (0,1):
            if not i >> a & 1:
                j = i | 1 << a
                H[j*n:(j+1)*n,i*n:(i+1)*n] = B[a]
    return H + H.T


def readings(H,n,t,init):
    e,v = np.linalg.eigh(H)
    U = (v*np.exp(-1j*t*e)) @ v.T
    a = U[:,init]
    ans = []
    for j in (1,2):
        w = U[3*n:,j*n:(j+1)*n] @ a[j*n:(j+1)*n]
        ans.append(w)
    return tuple(float(np.vdot(z,z).real) for z in (*ans,ans[0]+ans[1]))


def examples():
    for alpha in (1,1.5,1.8,2):
        x,y = math.sqrt(alpha),math.sqrt(2-alpha)
        B = [np.diag([y,x],1),np.diag([x,y],1)]
        H = dilation(B,3)
        Q = np.diag([i.bit_count()+k for i in range(4) for k in range(3)])
        assert np.array_equal(H@Q, Q@H)
        p,q,r = readings(H,3,np.pi/4,2)
        assert np.allclose([p,q,r], [alpha**2/16,(2-alpha)**2/16,1/4])
        print(f"qutrit alpha={alpha:.1f} routes {p:.6f} {q:.6f} coherent {r:.6f}")
    # Two hard-core donors. Include hopping between donors and arbitrary diagonals.
    U,V = np.kron(low(2),np.eye(2)), np.kron(np.eye(2),low(2))
    rng = np.random.default_rng(41)
    for _ in range(25):
        B = [a*U+b*V for a,b in rng.normal(size=(2,2))]
        H = dilation(B,4)
        H += np.kron(np.eye(4),U.T@V+V.T@U)+np.diag(rng.normal(size=16))
        assert np.allclose(B[0]@B[1],B[1]@B[0])
        P = [np.kron(np.diag(np.eye(4)[i]),np.eye(4)) for i in range(4)]
        C = [H@x-x@H for x in P]
        b = max(np.linalg.norm(x,2) for x in C)
        h = max(np.linalg.norm(H@x-x@H,2) for x in C)
        target = np.linalg.norm((B[1]@B[0])[:,3])
        for t in (.001,.01,.1,.5):
            p,q,_ = readings(H,4,t,3)
            for z in (p,q):
                assert abs(math.sqrt(z)-t*t*target) <= 2*b*h*t**3+1e-13
    print("Two hard-core donors: 200 finite-amplitude bounds checked.")


if __name__ == "__main__":
    orders()
    geometry()
    examples()
