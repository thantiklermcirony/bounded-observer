"""High precision replay of Springs.md, using mpmath 1.3.0 only.

Run python -B springs.py without -O. No files, random inputs or remote data.
Unit masses and hbar, diagonal 3, unit links, site order Q0,P0,Q1,P1,...
The initial hidden covariance is I/2. Finite-time numerical checks test the
coefficients and comparison generator. They do not prove optimality.
"""
from mpmath import mp as m


def fmt(x):
    return m.nstr(x, 8, strip_zeros=False)


def near(x, target, rtol):
    assert abs(x - target) <= m.mpf(rtol) * abs(target), (x, target)


def symplectic(n):
    J = m.zeros(2*n)
    for j in range(n):
        J[2*j, 2*j+1] = 1
        J[2*j+1, 2*j] = -1
    return J


def matter(n, s):
    A = 3*m.eye(n+1)
    for j in range(1, n+1):
        A[j-1, j] = A[j, j-1] = -s if j == n else -1
    return A


def normal_modes(n, s, t):
    """Obtain recorder rows and dressed variance from independent modes."""
    lam, O = m.eigsy(matter(n, s))
    assert min(lam) > 0
    U = m.zeros(2, 2*n+2)
    dressed = m.mpf(0)
    for k in range(n+1):
        w = m.sqrt(lam[k])
        dressed += O[0, k]**2 / (2*w)
        c, d = m.cos(w*t), m.sin(w*t)
        M = m.matrix([[c, d/w], [-w*d, c]])
        for j in range(n+1):
            U[:, 2*j:2*j+2] += O[0, k]*O[j, k]*M
    return U, dressed


def direct(n, s, t, derivative=False):
    """Independent propagator. A block exponential gives the s derivative."""
    N = 2*n + 2
    B = m.zeros(N)
    A = matter(n, s)
    for i in range(n+1):
        B[2*i, 2*i+1] = 1
        for j in range(n+1):
            B[2*i+1, 2*j] = -A[i, j]
    if not derivative:
        return m.expm(t*B)[:2, :]
    # Upper right block of exp(t [[B,dB],[0,B]]) equals d exp(t B).
    T = m.zeros(2*N)
    T[:N, :N] = T[N:, N:] = B
    T[N-3, 2*N-2] = T[N-1, 2*N-4] = 1
    W = m.expm(t*T)
    return W[:2, :N], W[:2, N:]


def fock_block(V):
    """Exact 0,1,2 Fock compression of a centred single-mode Gaussian.

    Expand exp(|a|^2)<a|rho|a> = c exp(h a*^2 + b |a|^2 + h* a^2)
    with c = det(V+I/2)^(-1/2). The powers of a*,a have coefficients
    rho_ij/sqrt(i! j!). This gives a finite-dimensional measurement of
    the coefficient in (4), without applying the limiting commutator.
    """
    W = V + m.eye(2)/2
    D = W**-1
    h = (D[1, 1] - D[0, 0] - 2*m.j*D[0, 1])/4
    b = 1 - (D[0, 0]+D[1, 1])/2
    g = m.sqrt(2)*h
    return m.matrix([[1, 0, g.conjugate()], [0, b, 0],
                     [g, 0, abs(g)**2+b*b]]) / m.sqrt(m.det(W))


def fixed(n, t, full, cut):
    """Test all four mean coefficients, (2) and the measurement in (4)."""
    for i in range(2):
        for j in range(2):
            p = 4*n + j - i
            near(full[i, j] - cut[i, j], t**p/m.factorial(p), 6*t*t)
    V, W = full*full.T/2, cut*cut.T/2
    power = t**(4*n-2)
    beta = m.mpf(2)**(4*n-4)/m.factorial(4*n-2)
    scaled = (V[1, 1] - W[1, 1])/power
    near(scaled, beta, 6*t*t)
    eig = m.eighe(fock_block(V)-fock_block(W), eigvals_only=True)
    advantage = sum(x for x in eig if x > 0)/(2*power)
    near(advantage, (1 + m.sqrt(3))*beta/8, 12*t*t)
    return scaled, advantage


def squeezed(n, t, full, cut):
    """Return success, limiting success and scaled launch energy."""
    one = n == 1
    eps = m.mpf('0.01')
    r = m.matrix([[0, 1]]) if one else m.matrix([[1, -t/2]])
    v = (r*cut[:, :2]).T
    v /= m.norm(v)
    u = symplectic(1)*v
    a = eps*t if one else t**4/m.sqrt(2)
    V = a*a*v*v.T + u*u.T/(4*a*a)
    near(m.det(V), m.mpf("0.25"), '1e-45')

    def width(U):
        x, z = r*U[:, :2], r*U[:, 2:]
        return m.sqrt((x*V*x.T + z*z.T/2)[0, 0])

    p, q = width(full), width(cut)
    if one:
        def success(w1, w0):
            threshold = m.sqrt(eps)
            return m.ncdf(threshold/w0) + m.ncdf(-threshold/w1) - m.mpf("0.5")
        pos = 0
        value = success(p/t, q/t)
        limit = success(m.sqrt(eps**2+m.mpf('0.5')), eps)
        coefficient = 3/(8*eps**2)
    else:
        xi = m.factorial(4*n)/(6*(2*n-1)*m.sqrt(2))
        pos = xi/t**(4*n-3)
        d = abs((r*(full-cut))[0, 0]*pos)
        value = (m.ncdf(d/(2*p)) + m.ncdf(d/(2*q)))/2
        limit = m.ncdf(1)
        coefficient = 3*xi**2/2
    E = (3*(pos**2+V[0, 0])+V[1, 1])/2
    scaled = E*t**(8*n-6)
    near(scaled, coefficient, 10*t*t)
    assert m.mpf("0.5") < value < 1 and m.mpf("0.5") < limit < 1
    near(value, limit, 30*t*t)
    return value, limit, scaled


def generator(n, s, t):
    """Verify section 4 against the derivative of the entire evolution."""
    U, dU = direct(n, s, t, derivative=True)
    X, Z = U[:, :2], U[:, 2:]
    dX, dZ = dU[:, :2], dU[:, 2:]
    J, Jh, J0 = symplectic(n+1), symplectic(n), symplectic(1)
    R = m.matrix([[t**-3, -t**-2/2], [0, t**-1]])
    C = R*Z*Jh
    F = C.T*(C*C.T)**-1
    L = F*R*dX
    D = R*dZ-R*X*J0*L.T
    H = F*D+D.T*F.T-F*(D*C.T)*F.T
    G = m.zeros(2*n+2)
    G[2:, :2], G[:2, 2:], G[2:, 2:] = L, L.T, H
    tol = m.mpf('1e-75')
    assert m.norm(U*J*U.T-J0) < tol
    assert m.norm(G-G.T) < tol
    assert m.norm(dU-U*J*G) < tol
    assert m.norm(L) < 10*t**(4*n-3)
    assert m.norm(H) < 10*t**(2*n-3)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for this replay.")
    m.dps = 100
    print("n t  dVarP/t^(4n-2)  FockAdv/t^(4n-2)  success  E*t^(8n-6)")
    for n in (1, 2, 3):
        previous = m.inf
        for t in map(m.mpf, ('0.1', '0.01', '0.001')):
            full, g1 = normal_modes(n, 1, t)
            cut, g0 = normal_modes(n, 0, t)
            assert m.norm(full-direct(n, 1, t)) < m.mpf('1e-90')
            assert m.norm(cut-direct(n, 0, t)) < m.mpf('1e-90')
            var, adv = fixed(n, t, full, cut)
            value, limit, energy = squeezed(n, t, full, cut)
            error = abs(value-limit)
            assert error < previous/10
            previous = error
            print(n, t, *(fmt(x) for x in (var, adv, value, energy)))
        assert g1 > g0
        print("  limit", fmt(limit), "dressed dVarQ at launch", fmt(g1-g0))
    near(g1-g0, m.mpf("0.0001551890444708869"), "1e-14")
    for n in (2, 3):
        for s in (0, m.mpf('0.5'), 1):
            generator(n, s, m.mpf('0.01'))
    print("Normal modes, direct propagation and six generator tests passed.")


if __name__ == "__main__":
    main()
