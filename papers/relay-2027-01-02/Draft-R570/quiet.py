"""R570. Finite tests of the quiet orbital space, dimension and passive filters.
Run beside purity.py with Python and NumPy. Angles use radians throughout.
"""
from purity import I, A, adj, transfer, close, np
from itertools import combinations_with_replacement, product
from math import comb, pi

if not __debug__:
    raise RuntimeError("Run without -O")

rng = np.random.default_rng(570412)


def unitary(H, t):
    e, V = np.linalg.eigh(H)
    return (V*np.exp(1j*t*e)) @ adj(V)


def doors(q, near, noise):
    a = rng.uniform(-3, 3, (5, q))
    a[-1] = 0
    a[:, 1] = a[:, 0]+near*np.array([1, -1, 1, 0, 0])
    D = np.array([np.diag(z) for z in np.exp(1j*a)])
    V = D.copy()
    for j in range(4):
        Z = rng.normal(size=(q, q))+1j*rng.normal(size=(q, q))
        V[j] = unitary(Z+adj(Z), noise) @ D[j]
    return V, D


def pair(V):
    return np.array([np.kron(v, v.conj()) for v in V])


def lap(V):
    X = pair(V).mean(0)
    return I(len(X))-X @ adj(X)


def occupied(T, L):
    n = len(T)//2
    P = np.linalg.matrix_power(T, L//2)
    if L % 2:
        e, V = np.linalg.eigh(T)
        P = ((V*np.sqrt(e)) @ adj(V)) @ P
    Y = np.linalg.qr(P[:, n:])[0]
    return Y @ adj(Y)


def quiet(near, L):
    q, t = 3, .01
    V, D = doors(q, near, .00002)
    G, G0 = lap(V), lap(D)
    e, U = np.linalg.eigh(G)
    R = U[:, e <= t*t]
    r = R.shape[1]
    assert r >= q
    close(adj(R) @ G @ R, np.diag(e[:r]))
    # The 25-term difference identity and the commuting angular estimate.
    P = pair(V)
    J = sum(adj(X-Y) @ (X-Y) for X, Y in
            ((adj(P[i]), adj(P[j])) for i in range(5) for j in range(i)))/25
    close(J, G)
    error = max(np.linalg.norm(u-v, 2) for u, v in zip(V, D))
    assert np.linalg.eigvalsh(adj(R) @ G0 @ R).max() <= (t+4*error)**2+1e-12
    assert np.linalg.norm(G0-np.diag(np.diag(G0))) < 1e-12
    T = transfer(P)
    Q = occupied(T, L)
    # Check all four internal coordinates together, independent of the basis of R.
    J = np.kron(I(8)[:, A], R)
    Z = np.diag([0]*(2*r)+[1]*(2*r))
    wrong = (np.linalg.norm((I(len(Q))-Q) @ J @ Z)**2
             + np.linalg.norm(Q @ J @ (I(4*r)-Z))**2)
    C = adj(J) @ Q @ J
    close(wrong, np.abs(np.diag(C-Z)).sum())
    # Probability of this fixed pattern, by inclusion and exclusion.
    success = np.linalg.det(C-(I(4*r)-Z)).real  # even number 2r of zeros
    assert 0 <= 1-success+1e-10 <= wrong+1e-9
    # Rotate the entire input frame and recover the same projector.
    M = rng.normal(size=(q, q))+1j*rng.normal(size=(q, q))
    O = unitary(M+adj(M), .5)
    change = np.kron(O, O.conj())
    e2, U2 = np.linalg.eigh(lap(O @ V @ adj(O)))
    R2 = U2[:, e2 <= t*t]
    close(R2 @ adj(R2), change @ R @ adj(R) @ adj(change))
    print(f"  {L}    {near:.5f}     {r}       {wrong:.9f}      {1-success:.9f}")


def dimensions():
    for r in range(1, 9):
        rows = list(combinations_with_replacement(range(4), r))
        d = sum(all(x < y for x, y in zip(a, b)) for a, b in product(rows, repeat=2))
        assert d == (r+1)*(r+2)**2*(r+3)//12
        # Independent character expansion via the two-row determinant.
        assert d == comb(r+3, 3)**2-comb(r+4, 3)*comb(r+2, 3)
    print("Two-row tableau dimensions agree for r=1..8.")


def filters():
    V, _ = doors(2, 1.1, .13)
    P = pair(V)
    X = np.array([[0., 1], [1, 0]])
    H = np.kron(X, lap(V))
    terms = [np.kron(X, I(4))]
    for u, v in product(P, repeat=2):
        D = I(8, dtype=complex)
        D[:4, :4] = u @ adj(v)
        terms.append(-D @ terms[0] @ adj(D)/25)
    close(sum(terms), H)
    # A fourth-order product for exp(i H).
    def symmetric(dt):
        Y = I(8)
        for T in terms+terms[::-1]:
            Y = Y @ unitary(T, dt/2)
        return Y
    a = 1/(4-4**(1/3))
    def fourth(dt):
        Y = np.linalg.matrix_power(symmetric(a*dt), 2)
        return Y @ symmetric((1-4*a)*dt) @ Y
    ref = unitary(H, 1)
    err = [np.linalg.norm(np.linalg.matrix_power(fourth(1/n), n)-ref, 2) for n in (1, 2, 4)]
    assert err[2] < err[1]/10 < err[0]/100
    print("Fourth-order unit-time errors", " ".join(f"{u:.3e}" for u in err))
    # Exact conditional phase steps here isolate the Fourier and product errors.
    e = np.linalg.eigvalsh(lap(V))
    index = int(np.argmax(np.diff(e)))
    a = (e[index]+e[index+1])/2
    gap = a-e[index]
    m, power = int(np.ceil(3*pi/gap)), 4
    coeff = np.ones(1)
    for _ in range(power):
        coeff = np.convolve(coeff, np.ones(m)/m)
    kernel = np.correlate(coeff, coeff, "full")
    J = (len(kernel)-1)//2
    j = np.arange(-J, J+1)
    weights = (a/pi)*np.sinc(j*a/pi)*kernel/kernel[J]
    phase = np.exp(1j*np.outer(j, e))
    response = weights @ phase
    err = np.max(np.abs(response-(e <= a)))
    assert err < 1.e-4
    def rotate(n):
        R = np.broadcast_to(I(2), (len(e), 2, 2)).astype(complex)
        for p, w in zip(phase, weights):
            # off-diagonal p is conjugation by exp(i j Z delta / 2)
            T = np.zeros_like(R)
            T[:, 0, 1], T[:, 1, 0] = p, p.conj()
            R = R @ (np.cos(w/n)*I(2)+1j*np.sin(w/n)*T)
        exact = np.array([unitary(X, float(d <= a)) for d in e])
        return np.max(np.linalg.norm(np.linalg.matrix_power(R, n)-exact, axis=(1, 2)))
    r1, r2 = rotate(4), rotate(64)
    assert r2 < r1 and r2 < .02
    print(f"Threshold {a:.5f}, gap {gap:.5f}, degree {J}, response error {err:.3e}.")
    print(f"Selective rotation errors at 4 and 64 cycles {r1:.3e}, {r2:.3e}.")


if __name__ == "__main__":
    print("Constructed q=3. Illustrative singular threshold .01, perturbation .00002.")
    print("  L   angle gap  rank   expected wrong   pattern failure")
    for L in (4, 5):
        for near in (0., .0001, .06):
            quiet(near, L)
    dimensions()
    filters()
