"""Reproduce Carrier.md. Python 3 + NumPy. No data, network or randomness.
A d**k by d**k matrix is a complete tensor of k carriers and k conjugates.
Swaps act on rows. Conjugate swaps act on columns.
"""
from fractions import Fraction as Fr
from math import comb, factorial, sqrt, sin, cos, ceil, log
import numpy as np


def check(actual, target):
    assert np.linalg.norm(actual-target) < 3e-10


def swap(d, k, i, j):
    return np.arange(d**k).reshape((d,)*k).swapaxes(i, j).ravel()


def source(n):
    e = np.eye(n).ravel()/sqrt(n)
    pair = np.outer(e, e)
    ident = np.eye(n**3)
    K = np.kron(pair, np.eye(n))+np.kron(np.eye(n), pair)-ident
    G = np.kron(K[swap(n, 3, 0, 2)], np.eye(n))
    u = np.kron(e, e)
    v = u[swap(n, 4, 0, 2)]
    basis = np.column_stack([u, (v-u/n)/sqrt(1-1/n**2)])
    check(basis.T@basis, np.eye(2))
    check(G, G.T)
    check(G@basis, basis/n)
    return G, basis


def evolution(h, t, a):
    check(h, h.conj().T)
    eig, v = np.linalg.eigh(h)
    return (v*np.exp(-1j*eig*t))@(v.conj().T@a)


def paired(n, m, t):
    x, y = 1/n, 1/m
    f = np.hypot(x, y)
    plus = np.array([0., x/f, y/f])
    zero = np.array([1., 0., 0.])
    a = np.outer(plus, zero)+np.outer(zero, plus)
    return np.eye(3)+(cos(f*t)-1)*(a@a)-1j*sin(f*t)*a


def full_test(zero, one, two, L, R):
    # n=2, m=3, d=2. Apply all terms to an entangled combination
    # of the two source spaces and each physical carrier/conjugate state.
    Gn, u = source(2)
    Gm, v = source(3)
    f = (u[:, 0, None]*v[:, 1]+1j*u[:, 1, None]*v[:, 0])/sqrt(2)
    def tensor(w):
        return f[:, :, None, None]*w
    def apply(w):
        z = tensor(w)
        left = np.einsum("ia,abjk,rj->ibrk", Gn, z, L, optimize=True)
        right = np.einsum("ib,abjk,rj->airk", Gm, z, R, optimize=True)
        return left+right
    check(apply(zero), tensor(one/2+two/3))
    check(apply(one), tensor(zero/2))
    check(apply(two), tensor(zero/3))
    print("Full joint tensor:", tensor(zero).size, "complex entries. Invariant on all three labels.")


def four(d):
    k, D = 4, d**4
    I = np.eye(D)
    def s(i, j):
        return I[swap(d, k, i-1, j-1)]
    A, B, C = s(1, 2)@s(3, 4), s(1, 3)@s(2, 4), s(1, 4)@s(2, 3)
    check(A@B, C)
    total = I+A+B+C
    dark = total/4
    bins = [(I+p)/2-dark for p in (A, B, C)]
    L, R = (s(1, 4)-s(2, 3))/2, (s(1, 3)-s(2, 4))/2
    h = (1-1/d**2)/4
    rank = (D-d*d)//4
    check(dark@dark, dark)
    check(L@dark, 0)
    check(R@dark, 0)
    check(L@L, bins[0]+bins[1])
    check(R@R, bins[0]+bins[2])
    for i, P in enumerate(bins):
        check(np.trace(P), rank)
        for j, Q in enumerate(bins):
            check(P@Q, P if i == j else 0)
    for P, move in zip(bins, (I, s(1, 4), s(1, 3))):
        check(move@P@move.T, bins[0])
    zero = bins[0]/sqrt(rank)
    one, two = L@zero, R@zero
    check(bins[1]@one, one)
    check(bins[2]@two, two)
    if d == 2:
        full_test(zero, one, two, L, R)
    # Interference: rotate both sides before the joint label measurement.
    generator = L@R-R@L
    rotation = dark+bins[0]+(bins[1]+bins[2]+generator)/sqrt(2)
    check(rotation.T@rotation, I)
    check(rotation.T@bins[2]@rotation, (bins[1]+bins[2]-L@R-R@L)/2)
    check(evolution(1j*generator, np.pi/4, I), rotation)
    # Full unconstrained preparation I/sqrt(D); count every measured pair.
    for n, m, t in [(2, 3, 1.13), (3, 2, 5.07), (4, 4, .63)]:
        W = evolution(L/n+R/m, t, I/sqrt(D))
        expected = paired(n, m, t)
        states = [zero, one, two]
        check(W@bins[0]/sqrt(h), sum(w*c for w, c in zip(states, expected[:, 0])))
        outcomes = [*bins, dark]
        probs = np.array([[np.linalg.norm(P@W@Q)**2 for Q in outcomes]
                          for P in outcomes])
        pred = np.zeros((4, 4))
        pred[:3, :3] = h*abs(expected)**2
        pred[3, 3] = 1-3*h
        check(probs, pred)
        check(probs.sum(), 1)
        check((probs[0, 1]+probs[1, 0])/(probs[0, 2]+probs[2, 0]), (m/n)**2)
        rotated = rotation@W@rotation.T
        total = 0.
        for endpoint, sign in [(1, 1), (2, -1)]:
            forward = np.linalg.norm(bins[endpoint]@rotated@bins[0])**2
            back = np.linalg.norm(bins[0]@rotated@bins[endpoint])**2
            expected_mass = h*abs(expected[1, 0]+sign*expected[2, 0])**2/2
            check(forward, expected_mass)
            check(back, expected_mass)
            total += forward+back
            if n == m and sign == -1:
                assert forward+back < 1e-24
        check(total, 2*h*(1-abs(expected[0, 0])**2))
    # Using a dephased blank with all three active labels routed to B
    # gives 3h/2 reports per fresh instrument. Forward + reverse gives h.
    check(3*h+(1-3*h), 1.)
    print(f"4 {d} {D*D} {rank} {D-3*rank} {3*h:.8f} {h:.8f} "
          f"{1/h:.6f} {ceil(log(.05)/log(1-h))}")


def sym(labels):
    _, ids, counts = np.unique(labels, axis=0, return_inverse=True, return_counts=True)
    ids = ids.ravel()
    return (ids[:, None] == ids[None, :])/counts[ids, None]


def simplex(d, k):
    # Project the initial identity amplitude by symmetrizing k-1 and k slots.
    D = d**k
    labels = np.column_stack(np.unravel_index(np.arange(D), (d,)*k))
    R = sym(np.column_stack([labels[:, 0], np.sort(labels[:, 1:], axis=1)]))
    R -= sym(np.sort(labels, axis=1))
    rank = d*comb(d+k-2, k-1)-comb(d+k-1, k)
    check(np.trace(R), rank)
    check(R@R, R)
    states = np.stack([R[swap(d, k, 0, j)].ravel() for j in range(k)])
    states = states*sqrt((k-1)/(k*rank))
    check(states@states.T, np.eye(k)-np.ones((k, k))/k)
    prepared = (R-R[swap(d, k, 0, 1)])/(2*sqrt(D))
    rate = Fr(rank*k, 2*D*(k-1))
    check(np.linalg.norm(prepared)**2, float(rate))
    assert rate == Fr((d-1)*comb(d+k-2, k-1), 2*D)
    e = np.eye(k)
    coords = [(e[0]-e[1])/sqrt(2), (e[2]-e[3])/sqrt(2)]
    if k == 6:
        coords.append((e[4]-e[5])/sqrt(2))
    else:
        coords.append((e[0]+e[1]-e[2]-e[3])/2)
    codes = [(x@states).reshape(D, D) for x in coords]
    check(codes[0], prepared/sqrt(float(rate)))
    for j, w in enumerate(codes):
        for i in range(k//2):
            check(w[swap(d, k, 2*i, 2*i+1)], -w if i == j else w)
    for i in [1, 2]:
        coeff = np.outer(coords[0], coords[i])
        links = np.triu(coeff+coeff.T, 1)
        for j, w in enumerate(codes):
            v = sum(links[a, b]*w[swap(d, k, a, b)] for a, b in zip(*np.nonzero(links)))
            check(v, codes[i] if j == 0 else (codes[0] if i == j else 0))
    print(k, d, D*D, rank, Fr(rank, D), Fr(k, 2*(k-1)), rate)



def cells(d, known):
    # The two operators X,Z only use two factors per summand. The old Y
    # is checked for signs but not needed in the transport Hamiltonian.
    if known:
        dim = d**4
        I = np.eye(dim)
        M = I[swap(d, 4, 0, 2)]
        u = np.eye(d).ravel()/sqrt(d)
        Z = 2*np.kron(np.outer(u, u), np.eye(d*d))-I
        u = np.kron(u, u)
        X = (M-Z/d)/sqrt(1-1/d**2)
    else:
        dim = d**3
        I = np.eye(dim)
        Z, T = I[swap(d, 3, 0, 1)], I[swap(d, 3, 1, 2)]
        X = (T-Z@T@Z)/sqrt(3)
        E = X@X
        check(E@E,E)
        check(E@Z,Z@E)
        plus, minus = E@(I+Z)/2, E@(I-Z)/2
        check(X@minus@X,plus)
        w = 2*(1-1/d**2)/3
        check(np.trace(plus)/dim,w/2)
        check(np.trace(minus)/dim,w/2)
        u = plus/sqrt(np.trace(plus))
    v = X@u
    Y = .5j*(X@Z-Z@X)
    check(Y, Y.conj().T)
    check(X@v,u)
    check(Z@u,u)
    check(Z@v,-v)
    empty, occupied = (u+1j*v)/sqrt(2), (u-1j*v)/sqrt(2)
    check(evolution(X,-np.pi/4,u), empty)
    check(Y@empty,empty)
    check(Y@occupied,-occupied)
    for state, other, sign in [(empty,occupied,1), (occupied,empty,-1)]:
        check(Z@state,other)
        check(X@state,1j*sign*other)
    # Empty/occupied coordinates require the new X=Z and new Y=X.
    states = [empty, occupied]
    bit = np.column_stack([state.ravel() for state in states])
    xx = np.column_stack([(Z@state).ravel() for state in states])
    yy = np.column_stack([(X@state).ravel() for state in states])
    check(bit.conj().T@bit, np.eye(2))
    sx, sy = np.array([[0., 1.], [1., 0.]]), np.array([[0., -1j], [1j, 0.]])
    check(xx, bit@sx)
    check(yy, bit@sy)
    # Exact reduction to the invariant subspace before the tensor product.
    xx2, yy2 = bit.conj().T@xx, bit.conj().T@yy
    linkgate = (np.kron(xx2,xx2)+np.kron(yy2,yy2))/2
    goal = np.zeros((4, 4))
    goal[1,2] = goal[2,1] = 1
    check(linkgate, goal)
    # Eight-slot hub in its zero-sum permutation coordinates.
    I = np.eye(8)
    e, blank, left, right = (I[::2]-I[1::2])/sqrt(2)
    def link(a, b):
        h = np.zeros((8, 8))
        for i in range(8):
            for j in range(i):
                h += (a[i]*b[j]+b[i]*a[j])*(I-np.outer(I[i]-I[j], I[i]-I[j]))
        return h
    for arm, other in [(left,right),(right,left)]:
        Xh = link(e, arm)
        U, V = link(arm, blank), link(blank, e)
        Yh = 1j*(U@V-V@U)
        def hop(hub, at):
            return (np.outer(Xh@hub, xx[:, at])+np.outer(Yh@hub, yy[:, at]))/2
        check(hop(arm, 0), np.outer(e, bit[:, 1]))
        check(hop(e, 1), np.outer(arm, bit[:, 0]))
        for hub in (blank, other, e):
            check(hop(hub, 0), 0)
    print(f"d={d}, pairs/cell={2 if known else 3}: phase, 5-factor hub, 4-factor transfer PASS.")


print("Source scalar checked on both neutral basis columns for n=2..5.")
for n in range(2, 6):
    source(n)
print("Four-pair product-sign test: k d full_dim rank_per_arm dark_rank")
print("then prepared_yield raw_dephased_hit mean_launches launches_for_95pct")
for d in [2, 3, 4]:
    four(d)
print("Simplex: k d full_dim rank first_projection minus_given_first blank_yield")
for k in [4, 6]:
    for d in [2, 3]:
        simplex(d, k)
for d in (2, 3, 4):
    h = Fr(d*d-1, 4*d*d)
    rates = [h, 3*h/2]
    caps = [ceil(log(.05)/log(1-float(x))) for x in rates]
    assert all((1-x)**c <= Fr(1,20) < (1-x)**(c-1) for x, c in zip(rates, caps))
    print(f"d={d} dephased raw/feedback yields={rates[0]},{rates[1]}"
          f" 95pct launch caps={caps[0]},{caps[1]}")
for d in [2, 3, 4]:
    cells(d, True)
    cells(d, False)
print("PASS: arm interference, normalized states, independent frames, blank and raw laws, swaps and dark branch.")

