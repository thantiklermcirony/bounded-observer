"""Numerical checks for Order.md. Python 3.11 and NumPy.

The two-qubit tests propagate density matrices and trace out each detector
in turn. The stationary examples solve the transfer boundary equation using
the decaying mirror line. No finite time or finite packet claim is tested.
"""
import numpy as np


def check(a, b, tol=2e-10):
    error = np.max(abs(np.asarray(a)-b))
    assert error < tol, error


def qubit(p, coherence):
    """p is the initial zero population. coherence includes phase and purity."""
    x = np.sqrt(p*(1-p))*coherence
    return np.stack((p, x.conj(), x, 1-p), axis=-1).reshape(-1, 2, 2)


def distances(r, inputs=None):
    # r[trial, source, left, right] is the conditional reflected phase.
    trials = r.shape[0]
    assert r.shape == (trials, 2, 2, 2)
    check(abs(r), 1)
    if inputs is None:
        # Product of two balanced coherent settings.
        inputs = np.full((trials, 4, 4), 0.25)
    phases = r.reshape(trials, 2, 4)
    output = inputs[:, None]*phases[..., :, None]*phases[..., None, :].conj()
    check(np.trace(output, axis1=-2, axis2=-1), 1)
    output = output.reshape(trials, 2, 2, 2, 2, 2)
    left = np.trace(output, axis1=3, axis2=5)
    right = np.trace(output, axis1=2, axis2=4)

    def distance(states):
        diff = states[:, 0]-states[:, 1]
        check(diff, diff.conj().transpose(0, 2, 1))
        return abs(np.linalg.eigvalsh(diff)).sum(axis=1)/2
    return distance(left), distance(right)


def test_bounds(dl, dr, rho):
    def g(x):
        assert np.max(x) < 1+1e-10
        return 1-np.sqrt(np.maximum(0, 1-x*x))
    assert np.max(g(dl)-rho*rho*(2-g(dr))) < 1e-10
    K = (1+rho)/(1-rho)
    assert np.max((1+np.minimum(dl, dr))/2-K*K/(1+K*K)) < 1e-10


def product_tests():
    rng = np.random.default_rng(474)
    n = 10000
    draws = rng.random((n, 9))
    p, q, rho, u, v = draws[:, :5].T
    # The scalar normalization of the two map coefficients cancels.
    A = np.exp(2j*np.pi*u)[:, None, None]
    B = (rho*np.exp(2j*np.pi*v))[:, None, None]
    z = np.exp(2j*np.pi*draws[:, 5:].reshape(n, 2, 2))
    f = (A*z+B)/(B.conj()*z+A.conj())
    r = np.stack((z, f), axis=2)
    for mixed in (False, True):
        if mixed:
            p[:4], q[:4] = [0, 0, 1, 1], [0, 1, 0, 1]
        w = np.exp(2j*np.pi*rng.random((2, n)))
        if mixed:
            w *= rng.random((2, n))
        a, b = qubit(p, w[0]), qubit(q, w[1])
        states = np.einsum("nij,nkl->nikjl", a, b).reshape(n, 4, 4)
        dl, dr = distances(r, states)
        test_bounds(dl, dr, rho)
        # Independent formulas for the two reduced coherences.
        ml = (f*z.conj()*np.column_stack((q, 1-q))[:, None, :]).sum(axis=2)
        mr = (p[:, None]*z[:, :, 1]*z[:, :, 0].conj()
              + (1-p[:, None])*f[:, :, 1]*f[:, :, 0].conj())
        check(dl, abs(a[:, 1, 0]*(ml[:, 0]-ml[:, 1])))
        check(dr, abs(b[:, 1, 0]*(mr[:, 0]-mr[:, 1])))
        print("seeded product inputs", "mixed" if mixed else "pure", n)


def real_map(z, rho):
    return (z+rho)/(1+rho*z)


def boundary():
    rho, phi = np.meshgrid(np.linspace(0, .9999, 101),
                           np.linspace(np.pi/4, np.pi/2, 101))
    tau = np.arcsin(rho*np.sin(phi))
    keep = tau <= np.pi/4
    rho, phi, tau = rho[keep], phi[keep], tau[keep]
    assert len(rho) == 8070
    z0 = np.exp(-1j*(phi+tau))
    z0 = np.column_stack((z0, z0.conj()))
    ratio = np.tan((np.pi-phi+tau)/2)/np.tan((phi+tau)/2)
    z1 = real_map(z0, ((1-ratio)/(1+ratio))[:, None])
    check(z1[:, 0], np.exp(-1j*(np.pi-phi+tau)))
    z = np.stack((z0, z1), axis=-1)
    f = real_map(z, rho[:, None, None])
    check(f[:, 0], np.exp(2j*tau[:, None])*z[:, 0])
    dl, dr = distances(np.stack((z, f), axis=2))
    check(dl, np.sin(2*tau))
    check(dr, np.sin(2*phi))
    # The unsquared tradeoff at the boundary uses the indicated cosine signs.
    check(1-np.cos(2*tau), rho*rho*(1-np.cos(2*phi)))
    print("asymmetric boundary points", len(rho))

    rho = np.linspace(0, .9999, 401)
    r = np.empty((len(rho), 2, 2, 2), complex)
    for a in (0, 1):
        for b in (0, 1):
            r[:, :, a, b] = real_map(np.array([1j, -1j]), (a-b)*rho[:, None])
    dl, dr = distances(r)
    K = (1+rho)/(1-rho)
    check(dl, dr)
    check((1+dl)/2, K*K/(1+K*K))
    print("simultaneous optima", len(K))


def transfer(E, d, c):
    check(c*c+d*d, 1)
    B = 2-c
    return np.array([[1, E+d], [d-E, 4*B-3-E*E]])/B


def frame(k):
    b = 1j*np.exp(.5j*k)
    return np.array([[1, 1], [b, b.conj()]])


def single_site():
    # Q^-1 T_+^-1 T_- Q. Both transfers have the same diagonal alpha
    # in the travelling frame. beta_+^* beta_- has imaginary part
    # 4*(B-1)*sin(mu)/(B^2*cos(k/2)), with B=4/3.
    for i in range(1, 1024):
        k = np.pi*i/1024
        E = 2*np.sin(k/2)
        c = np.cos(k/2)
        Q = frame(k)
        T = [transfer(E, s*np.sqrt(5)/3, 2/3) for s in (1, -1)]
        rel = np.linalg.solve(Q, np.linalg.solve(T[0], T[1]@Q))
        alpha = rel[0, 0]
        check(alpha, 13/8-1j*np.sqrt(5)/(4*c))
        check(abs(alpha)**2/(169/64+5/(16*c*c)), 1)
        check(rel[1, 1], alpha.conjugate())
        check(rel[0, 1], rel[1, 0].conjugate())
    print("one signed site, both parts of alpha and squared modulus", 1023)


def physical():
    E = np.sqrt(2)
    Q = frame(np.pi/2)
    A = transfer(E, 0, 1)
    P = transfer(E, np.sqrt(5)/3, 2/3)
    eye = np.eye(2)
    check(A@A, -eye)
    check(P@P@P, -eye)
    # Rightmost transfer encountered first.
    idle = A@A@P@P@P
    left = P@P@A@P@A
    right = A@P@P@A@P
    check(idle, eye)
    check(left@right, eye)
    check(right@left, eye)
    F = np.linalg.solve(Q, left@Q)
    beta = -(6-7*np.sqrt(5/2)-1j*(14+3*np.sqrt(5/2)))/8
    check(F, np.array([[21/8, beta.conjugate()], [beta, 21/8]]))
    check(abs(beta), np.sqrt(377)/8)
    xi = -beta/abs(beta)
    K = ((21+np.sqrt(377))/8)**2

    # An independent eigensolver identifies the stable boundary line.
    h = 13*E-12
    v = np.sqrt(601-h*h)
    dm, cm = (-5*h-24*v)/601, (-24*h+5*v)/601
    mirror = transfer(E, dm, cm)
    eig, basis = np.linalg.eig(mirror)
    j = np.argmin(abs(eig))
    line = basis[:, j]/basis[0, j]
    check(line, np.array([1, 1.5]))
    check(np.prod(eig), 1)
    assert .78 < eig[j] < .80
    print("mirror stable multiplier %.10f" % eig[j])

    def reflection(m):
        # Choose the outgoing coefficient so that m Q (1,r)^t is
        # proportional to the decaying eigenvector of the mirror.
        a, b = np.array([-line[1], line[0]])@m@Q
        assert abs(b) > 1e-8
        return -a/b

    sources = []
    for sign in (1, -1):
        z = sign*1j*xi
        t = (-1+z.imag/(1+z.real))/E
        W = 1.5
        a, b, g = 1-W*t, -4*t, E+W-(3-W*E)*t
        assert a*a+b*b > g*g
        J = np.sqrt(a*a+b*b-g*g)
        d, c = (a*g+b*J)/(a*a+b*b), (b*g-a*J)/(a*a+b*b)
        source = transfer(E, d, c)
        check(reflection(source), z)
        sources.append(source)
        print("source %+d slope %.9f sine %.9f cosine %.9f" % (sign, t, d, c))

    print("repetitions    K^n           individual P   joint P")
    for n in (1, 2, 3):
        r = np.empty((1, 2, 2, 2), complex)
        for j, src in enumerate(sources):
            for a, l in enumerate((idle, left)):
                for b, m in enumerate((idle, right)):
                    device = src@np.linalg.matrix_power(m, n)@np.linalg.matrix_power(l, n)
                    r[0, j, a, b] = reflection(device)
        dl, dr = distances(r)
        dist = K**n
        prob = dist**2/(1+dist**2)
        check((1+dl)/2, prob)
        check((1+dr)/2, prob)
        # Opposite Pauli Y readouts, compared with the best individual
        # success and with the joint probability for each source separately.
        for j, sign in enumerate((1, -1)):
            state = r[0, j]/2
            L = np.array([1, -1j*sign])/E
            R = L.conj()
            check(np.linalg.norm(L.conj()@state)**2, prob)
            check(np.linalg.norm(state@R.conj())**2, prob)
            check(abs(L.conj()@state@R.conj())**2, prob**2)
        print("%5d       %12.6f     %.10f   %.10f" % (n, dist, prob, prob**2))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    product_tests()
    boundary()
    single_site()
    physical()
    print("stationary numerical checks passed")
