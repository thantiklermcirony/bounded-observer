"""R443. Repeated closed device versus independent evaluation of a script list.

Python 3.11 and NumPy. Synthetic checks of all input matrix units by their
linear map, with the input column index used for calculation only.
"""
import numpy as np


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)


def outer(v):
    z = v.reshape(-1)
    return np.outer(z, z.conj())


def unitary(dim, rng):
    x = rng.normal(size=(dim, dim)) + 1j*rng.normal(size=(dim, dim))
    return np.linalg.qr(x)[0]


def local(K, B, j, N):
    """One clock slice, order port, visible flag, hidden record."""
    h, r = K.shape[0], B.shape[0]
    f, z = N+1, 1+N*r
    ids = np.arange(h*f*z).reshape(h, f, z)
    n = ids.size
    inputs = list(ids[:, 0, 0])
    for k in range(1, j):
        inputs.extend(ids[:, k, 1+(k-1)*r:1+k*r].ravel())
    U = np.zeros((n, n), dtype=complex)
    U[np.ix_(inputs[:h], inputs[:h])] = K
    U[np.ix_(ids[0, j, 1+(j-1)*r:1+j*r], inputs[:h])] = B
    U[inputs[h:], inputs[h:]] = 1
    given = U[:, inputs]
    check(given.conj().T @ given, np.eye(len(inputs)))
    free = np.setdiff1d(np.arange(n), inputs)
    U[:, free] = np.linalg.qr(given, mode="complete")[0][:, len(inputs):]
    check(U.conj().T @ U, np.eye(n))
    return U


def closed(C, p, K, B):
    """Return visible map at each prefix. No measurement or reset on the way."""
    L, N, h, _ = K.shape
    d, r = len(C), len(B)
    w, f, z = d//h, N+1, 1+N*r
    n = h*f*z
    # Program and incoming clock control the same table at each tick.
    table = np.empty((L, f, n, n), dtype=complex)
    for ell in range(L):
        for j in range(1, N+1):
            table[ell, j-1] = local(K[ell, j-1], B, j, N)
        table[ell, N] = np.eye(n)
    x = np.zeros((L, f, h, f, z, w, d), dtype=complex)
    x[:, 0, :, 0, 0, :, :] = np.sqrt(p)[:, None, None, None]*np.eye(d).reshape(h, w, d)
    for j in range(1, N+1):
        quiet = x[:, :, :, 0, :, :, :]
        quiet[:] = np.einsum("ABhw,lthzwi->ltAzBi", C.reshape(h, w, h, w), quiet)
        y = table @ x.reshape(L, f, n, w*d)
        x = np.roll(y, 1, axis=1).reshape(x.shape)
        check(x.reshape(-1, d).conj().T @ x.reshape(-1, d), np.eye(d))
        # Trace program, clock and record only for the diagnostic.
        amp = x.transpose(0, 1, 4, 3, 2, 5, 6).reshape(-1, f*d*d)
        yield amp.T @ amp.conj()


def direct(C, p, K, sqrtD):
    """Sum the maps for the quiet path and each distinct first warning."""
    L, N, h, _ = K.shape
    d, f = len(C), N+1
    w = d//h
    maps = np.zeros((f, d*d, f, d*d), dtype=complex)
    path = [np.eye(d)]*L
    for j in range(1, N+1):
        maps[0, :, 0, :] = 0
        for ell, weight in enumerate(p):
            pre = C @ path[ell]
            lost = np.kron(sqrtD, np.eye(w)) @ pre
            # Partial trace of the lost port and a |0> placeholder.
            for row in lost.reshape(h, w, d):
                warned = np.zeros((d, d), dtype=complex)
                warned[:w] = row
                maps[j, :, j, :] += weight*outer(warned)
            path[ell] = np.kron(K[ell, j-1], np.eye(w)) @ pre
            maps[0, :, 0, :] += weight*outer(path[ell])
        yield maps.reshape(f*d*d, f*d*d).copy()


def test(name, values, phases, rng):
    N, h, d = 3, 2, 4
    p = np.array([.2, .3, .5])
    L, f = len(p), N+1
    C = unitary(d, rng)
    Q = unitary(h, rng)
    Qh = Q.conj().T
    keep = values > 0
    r = int(keep.sum())
    B = np.sqrt(values[keep])[:, None]*Qh[keep]
    sqrtD = (Q*np.sqrt(values)) @ Qh
    check(B.conj().T @ B, sqrtD @ sqrtD)
    quiet = (Q*np.sqrt(1-values)) @ Qh
    if phases:
        Z = np.diag([1, -1])
        V = np.array([[np.eye(2), Z, Z], [Z, np.eye(2), Z], [Z, Z, np.eye(2)]])
    else:
        V = np.array([[unitary(h, rng) for _ in range(N)] for _ in range(L)])
    K = V @ quiet
    stages = zip(closed(C, p, K, B), direct(C, p, K, sqrtD), strict=True)
    for j, (actual, target) in enumerate(stages, 1):
        check(actual, target)
        parts = actual.reshape(f, d*d, f, d*d)
        for a in range(f):
            for b in range(f):
                if a != b or a > j:
                    check(parts[a, :, b, :], 0)
        check(np.trace(actual), d)
    assert j == N
    hidden = L*f*(1+N*r)
    print(f"{name:16s} {r:>4} {d*f:>8} {hidden:>7} {d*f*hidden:>6} {N*d*d:>10}")


def omitted_copy():
    # Isometry from port to visible flag, port and hidden lost-port register.
    # With copy=False the lost register can coincide with the quiet blank.
    results = []
    for copy in (False, True):
        M = np.zeros((2, 2, 2+int(copy), 2))
        M[0, :, 0, :] = np.eye(2)
        M[1, 0, int(copy):, :] = np.eye(2)
        M = M.reshape(2, -1, 2)/np.sqrt(2)
        check(M.reshape(-1, 2).T @ M.reshape(-1, 2), np.eye(2))
        results.append(np.linalg.norm(M[:, :, 0].sum(axis=0)/np.sqrt(2))**2)
    check(results, [1, .5])
    print("Flag + probability without and with a private copy: %.1f, %.1f" % tuple(results))


if __name__ == "__main__":
    rng = np.random.default_rng(443)
    print("Three ticks, three scripts, working lab d=4. Visible includes the time flag.")
    print("model            rank  visible  hidden  total unit-tests")
    for name, values, phases in [
        ("phase", [.15, .62], True), ("noncommuting", [.07, .94], False),
        ("rank-one", [0, .76], False), ("always quiet", [0, 0], False),
        ("always red", [1, 1], False),
    ]:
        test(name, np.array(values), phases, rng)
    print("All visible output matrices agree for each input matrix unit at every prefix.")
    omitted_copy()
