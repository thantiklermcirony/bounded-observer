"""R317. Finite spin checks for the single layered profile of Spin.md.

Only NumPy is required. The coefficient of P**2 has no extra factor two.
No rounding certificates are asserted for numerical values.
"""
import os
for variable in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
                 "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[variable] = "1"
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

GAP = 2.0
PI = np.pi


def check(actual, expected, tol=3e-11):
    np.testing.assert_allclose(actual, expected, atol=tol, rtol=0)


def averages(L, gap=GAP):
    # Brillouin sums including the zero momentum with zero weight.
    d2 = (2*np.sin(PI*np.arange(L)/L))**2
    r = d2[:, None]+d2
    e = c = 0.
    for u in d2:
        w = np.sqrt(r+u)
        e += np.sum(w)
        c += np.sum(w*w/(w+gap))
    return e/L**3, c/L**3


def static(a):
    eta = np.sqrt(a/(2*GAP))
    for hi, lo in [(1., 1.), (1.7, .29), (.03, 4.)]:
        n, d = (hi+lo)/2, (hi-lo)/2
        h = 2*hi*lo/(hi+lo)
        for B in (-2., -.5, .0, .25, 1.):
            y = d*B/n
            v = np.array([eta*y, 1])
            H = h*B*B/2*np.eye(2)+n*GAP*np.outer(v, v)
            ground = np.array([1., -eta*y])
            check(H@ground, h*B*B/2*ground)
            check(np.linalg.eigvalsh(H), h*B*B/2+np.array([0, n*GAP*(v@v)]))
            u = d*B*np.sqrt(GAP/2)
            affine = n*B*B/2*np.eye(2)+np.array([[0., u], [u, n*GAP]])
            assert np.linalg.eigvalsh(affine)[0] >= h*B*B/2-1e-12
    print("Positive face, rotating ground spin and affine lower bound passed")


def vacuum(L, a):
    # Independent real-space curl and one-spin virtual excitations.
    eye = np.eye(L)
    shift = np.roll(eye, -1, axis=0)-eye
    factors = [[shift if i == j else eye for j in range(3)] for i in range(3)]
    x, y, z = (np.kron(np.kron(i, j), k) for i, j, k in factors)
    o = np.zeros_like(x)
    curl = np.block([[o, -z, y], [z, o, -x], [-y, x, o]])
    U, w, _ = np.linalg.svd(curl)
    keep = w > 1e-10
    assert keep.sum() == 2*(L**3-1)
    w = w[keep]
    magnetic = U[:, keep]*np.sqrt(w/2)
    f = np.sqrt(2)*np.cos(2*PI*np.arange(L)/L)
    c2 = np.repeat(((np.roll(f, -1)-f)/2)**2, L**2)
    cost = np.concatenate([0*c2, c2, c2])
    weight = cost@(magnetic**2)/L**3
    contact = (a-1)*np.sum(weight)/2
    virtual = -a*GAP*np.sum(weight/(GAP+w))/2
    e, c = averages(L)
    g = np.sin(PI/L)**2
    check(contact, g*e*(a-1)/3)
    check(virtual, -a*g*(e-c)/3)
    print(f"Vacuum excess over arithmetic, L={L}, direct {contact:.8f}, "
          f"virtual {virtual:.8f}, sum {contact+virtual:.8f}")


def shell(L, M, a):
    # 12 lowest photon states split into 3 blocks of 4 by magnetic axis.
    # At each face keep the matching block. All other modes are spectators
    # whose disconnected contribution is removed by the ground subtraction.
    length = L*M
    vol = length**3
    q = 2*PI/length
    w = 2*np.sin(q/2)
    assert M > 2 and w < GAP
    xyz = np.indices((length,)*3).reshape(3, -1)
    f = np.sqrt(2)*np.cos(2*PI*xyz[0]/L)
    c = (np.sqrt(2)*np.cos(2*PI*(xyz[0]+1)/L)-f)/2
    g = np.sin(PI/L)**2
    check(c@c/vol, g)
    for normal in (1, 2):
        phases = np.vstack([sign*q*(xyz[j]+.5)
                            for j in range(3) if j != normal
                            for sign in (1, -1)])
        b = np.sqrt(w/(2*vol))*np.exp(1j*phases.T)
        # Columns B_f |one_j>, rows vacuum and normalized occupation pairs.
        # The common c multiplies each column. Include sqrt(2) for duplicates.
        columns = np.zeros((vol, 11, 4), dtype=complex)
        columns[:, 0, :] = b
        r = 0
        for i in range(4):
            for j in range(i, 4):
                r += 1
                if i == j:
                    columns[:, r, j] = np.sqrt(2)*b[:, j].conj()
                else:
                    columns[:, r, j] = b[:, i].conj()
                    columns[:, r, i] = b[:, j].conj()
        columns *= c[:, None, None]
        denom = np.array([GAP-w]+[GAP+w]*10)
        V = columns.reshape(-1, 4)
        # Relative to static harmonic Maxwell, the direct coefficient is a.
        shift = a/2*(V.conj().T@V)
        shift -= (a*GAP/2)*V.conj().T@(columns/denom[None, :, None]).reshape(-1, 4)
        ground = a/2*np.sum(abs(b*c[:, None])**2)*(1-GAP/(GAP+w))
        shift -= ground*np.eye(4)
        check(shift, -g*a*w**3/(2*(GAP**2-w*w))*np.eye(4))
    dx = np.trace(shift).real/4
    inv_response = -g*w**3/(2*dx)
    print(f"Shell L={L}, M={M}, photon {w:.8f}, relative shift {dx:.9f}, "
          f"inverse response {inv_response:.8f}")
    return w*w, inv_response


def small_matrix(a):
    # Two degenerate modes and a spectator, one spin. Full finite-source
    # diagonalization independent of the shell contractions. Through order
    # two a cold one-photon input needs at most two quanta per mode.
    I = np.eye(3)
    osc = np.diag(np.sqrt([1., 2.]), 1)
    annih = [np.kron(np.kron(osc, I), I), np.kron(np.kron(I, osc), I),
             np.kron(np.kron(I, I), osc)]
    w = .71
    freq = np.array([w, w, 1.27])
    photons = sum(n*(A.T@A) for A, n in zip(annih, freq))
    b = np.array([.36+.12j, -.27j, .31-.04j])
    lower = sum(v*A for v, A in zip(b, annih))
    field = lower+lower.conj().T
    X = np.array([[0., 1.], [1., 0.]])
    up = np.diag([0., 1.])
    down = np.eye(2)-up
    z, c = .31, -.74
    def read(p):
        n, d = 1+z*p, c*p
        H = np.kron(photons, np.eye(2))+np.kron(np.eye(27), n*GAP*up)
        H = H+d*np.sqrt(a*GAP/2)*np.kron(field, X)
        H += d*d/(2*n)*np.kron(field@field, a*down-np.eye(2))
        e = np.linalg.eigvalsh(H)
        return np.array([e[0], *(e[1:3]-e[0])])
    def second(h):
        return (read(h)+read(-h)-2*read(0))/(2*h*h)
    est = (4*second(1/256)-second(1/128))/3
    vacuum2 = c*c/2*np.sum(abs(b)**2*((a-1)-a*GAP/(GAP+freq)))
    shell2 = c*c*((a-1)-a*GAP**2/(GAP**2-w*w))*np.sum(abs(b[:2])**2)
    check(est, [vacuum2, shell2, 0.], 2e-8)
    print(f"54-state diagonalization a={a:.7f}, vacuum {est[0]:.7f}, "
          f"bright shift {est[1]:.7f}, dark shift below 2e-8")


if __name__ == "__main__":
    print("Spin gap 2, sums on periodic cubes. No claim of certified precision.")
    for L in (8, 16, 32, 64, 128):
        e, c = averages(L)
        a = e/c
        print(f"L={L:3d}  F_L={1-c/e:.9f}  tuning e_L/c_L={a:.9f}")
    print("Use the last finite tuning for every remaining check.")
    static(a)
    small_matrix(1.)
    small_matrix(a)
    for L in (3, 4, 5):
        vacuum(L, a)
    x1, r1 = shell(4, 3, a)
    x2, r2 = shell(4, 4, a)
    x3, r3 = shell(4, 5, a)
    observed = -(x2-x1)/(r2-r1)
    omega = np.sqrt(x1+observed*r1)
    check(observed, a, 1.e-8)
    check(omega, GAP, 1.e-8)
    check(r3, (omega**2-x3)/observed, 1.e-8)
    print(f"Recovered from two shell coefficients a={observed:.8f}, gap={omega:.8f}")
    # Two different gaps. Same total static strength and finite-grid tuning.
    c1, c3 = [averages(128, gap)[1] for gap in (1., 3.)]
    p = (c-c3)/(c1-c3)
    assert 0 < p < 1
    check(a*(p*c1+(1-p)*c3)/e, 1.)
    xs = np.array([x1, x2, x3])
    many = 1/(a*(p/(1-xs)+(1-p)/(9-xs)))
    assert np.all(many < np.array([r1, r2, r3]))
    chord = many[2]+(many[0]-many[2])*(x2-x3)/(x1-x3)
    assert many[1] > chord
    print(f"Matched two-gap control. Inverse response above chord by {many[1]-chord:.8f}.")
