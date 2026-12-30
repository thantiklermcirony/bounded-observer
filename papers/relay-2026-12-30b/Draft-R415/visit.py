"""Independent finite checks of rank, variance cost, and path attainability."""
import numpy as np


def path(E, p):
    # Rows in energy coordinates, twice-reorthogonalized. Starting coordinate
    # vector has positive entries sqrt(p). The transformed generator is Jacobi.
    rows = [np.sqrt(p)]
    for _ in range(len(p)-1):
        v = E*rows[-1]
        for _ in range(2):
            for u in rows:
                v -= (u@v)*u
        rows.append(v/np.linalg.norm(v))
    V = np.asarray(rows)
    H = (V*E)@V.T
    np.testing.assert_allclose(V@V.T, np.eye(len(E)), atol=1e-12)
    assert np.all(np.diag(H, 1) > 0)
    assert np.linalg.norm(np.triu(H, k=2)) < np.max(abs(E))*1e-12
    return V


def test(V, E, m):
    r = len(E)-m
    d = r+1
    p = V[0]**2
    b = (V[:m]**2).sum(axis=0)
    ready = p@(1-b)
    assert ready <= r/d+1e-12
    var = p@(E-p@E)**2
    X = max((E-p@E)**2)/var
    if m > 1:
        assert np.min(b-p*(1+(E-p@E)**2/var)) > -1e-12
        h = 2*d*(np.sqrt(1+X)-1)-X if X < d*d-1 else r*r
        assert ready <= r/d-h/(X*d*d)+1.e-12
        delta = r/d-ready
        width = np.ptp(E)
        c = 2*d*(np.sqrt(2)-1)-1
        assert c*var <= width**2*d**2*delta+1.e-12
        for t in (.25/width, 1./width, np.pi/width):
            q = np.linalg.norm(V[m:]@(V[0]*np.exp(-1j*t*E)))**2
            assert q <= t*t*m*d*d*var*delta+1.e-12
            assert q <= (t*width*delta)**2*m*d**4/c+1.e-12
            assert c*q <= 2*d*d*delta*width*t+1.e-12
    return ready, X


if __name__ == '__main__':
    rng = np.random.default_rng(415)
    for _ in range(400):
        n = rng.integers(3, 16)
        E = np.sort(rng.normal(size=n))
        p = rng.exponential(size=n)
        test(path(E, p/p.sum()), E, rng.integers(2, n))
    print("400 paths with positive variance, 1200 time tests")
    for r in range(1, 12):
        E = np.arange(r+1)
        p = np.full(r+1, 1/(r+1))
        assert abs(test(path(E, p), E, 1)[0]-r/(r+1)) < 1.e-12
    print("one gate, 11 exact rank optima")
    m, r = 4, 3
    print("four gates and three ready positions, supremum 0.75")
    print("epsilon   readiness     X          inverse low gap at unit bandwidth")
    for j in range(1, 7):
        e = 10.**(-j)
        E = np.r_[np.arange(r+1), np.arange(1, m)/e]
        p = np.r_[np.full(r+1, (1-e)/(r+1)), np.full(m-1, e/(m-1))]
        value, X = test(path(E, p), E, m)
        print(f"{e:.6f}   {value:.8f}    {X:.3e}   {E[-1]:.0f}")
    assert .7499 < value < .75
    v0 = path(E, p)
    # At t = 2 pi / (r+1) the limiting low block has zero return amplitude.
    t0 = 2*np.pi/(r+1)
    prob = np.linalg.norm(v0[m:]@(v0[0]*np.exp(-1j*t0*E)))**2
    print(f"final path at t = pi/2 before rescaling, ready {prob:.7f}")
    assert prob > .999
