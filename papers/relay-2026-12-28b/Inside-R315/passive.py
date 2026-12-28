"""R315. Finite passive clock, isolated ground and resonant reuse.
NumPy gives model checks. The timing guarantee uses rational inequalities.
"""
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def check(x, y, tol=1e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0)


def tensor(*vectors):
    v = vectors[0]
    for w in vectors[1:]:
        v = np.kron(v, w)
    return v


def proj(v):
    return np.outer(v, v.conj())


def row(z):
    # The input vector reaching the on output under a real switch rotation.
    return np.array([np.sqrt(z), np.sqrt(1-z)])


def carrier():
    # Three possible positions, one clock qubit and three spatial qubits.
    rates = np.array([7/8, 3/4, 1/2])
    switches = np.array([[1/2, 2/3, 3/4], [1/2]*3, [1/4, 1/3, 3/4]])
    tau = switches.prod(axis=1)
    packets = [tensor(*(row(t) for t in site)) for site in switches]
    sites = np.eye(3)
    flags = np.eye(2)
    clean = np.eye(48)[:, ::16]
    d = clean@np.sqrt(tau/tau.sum())
    K = np.eye(48)-clean@clean.T
    C = np.zeros_like(K)
    for j, n in enumerate(rates):
        C += tensor(proj(sites[j]), proj(row(n)), np.eye(8))
    for i, j in [(0, 1), (1, 2)]:
        for f in flags:
            # At i the arriving packet uses the destination j's switches.
            minus = (tensor(sites[i], f, packets[j])
                     - tensor(sites[j], f, packets[i]))/np.sqrt(2)
            K += proj(minus)
    check(C@C, C)
    check(K@d, np.zeros(48))
    check(d@C@d, 11/14)
    check(np.linalg.eigvalsh(clean.T@K@clean), [0, 1/16, 7/32])
    gap = np.linalg.eigvalsh(K)[1]
    assert gap > 1/49
    print(f"Carrier dimension 48, gap {gap:.8f}, mean {d@C@d:.8f}")
    return K, C, d, gap


def limits():
    # Fixed strength 1/(k*m), m unit target times. Bound m*b by H.
    for k in (160000, 500000000):
        H2 = F(33, 196)*F(49, k-49)**2
        joint = F(252, 10**6) if k == 160000 else F(805, 10**10)
        assert joint > H2 and 4*H2 < (joint-H2)**2
        reduced = F(791, 10**10) if k == 160000 else F(809, 10**17)
        assert 5*H2 < reduced
        print(f"k={k}: reduced below {float(reduced):.3e}, "
              f"joint below {float(joint):.3e}")


def residuals(K, C, d, coupling, tau):
    # Diagonal spin generator (+1,-1) with arbitrary degeneracy.
    # Each block includes the inverse ideal phase for comparison.
    mu = d@C@d
    operations = []
    for s in (1, -1):
        e, V = np.linalg.eigh(K+s*coupling*C)
        e -= s*coupling*mu
        # K d=0 gives a stable residual ground phase even at long times.
        e[0] = s*coupling*((d@C@V[:, 0])/(d@V[:, 0])-mu)
        U = (V*np.exp(-1j*e*tau/coupling))@V.T
        check(U.conj().T@U, np.eye(len(d)))
        operations.append(U)
    return operations


def alternating(K, C, d, gap, coupling, tau, m):
    # Flip the spin after every segment, undo the ideal spin-only circuit.
    U = residuals(K, C, d, coupling, tau)
    x = np.array([d, d], dtype=complex)
    for step in range(m):
        x = np.array([U[(i+step)%2]@x[i] for i in range(2)])
    half_diamond = abs(np.vdot(x[1], x[0])-1)/2
    # Half trace distance of joint states for a balanced two-sign input.
    overlap = (x@d).mean()
    joint = np.linalg.norm(x-overlap*d)/np.sqrt(2)
    mu = d@C@d
    b = coupling*np.sqrt(mu*(1-mu))/(gap-coupling)
    assert joint <= 2*m*b+m*tau*b**2 + 2.e-11
    assert half_diamond <= (4*m*m+m*tau)*b**2 + 2.e-11
    return joint, half_diamond


def resonance():
    K = np.diag([0., 1.])
    C = np.ones((2, 2))/2
    d = np.array([1., 0.])
    tau = np.pi**2/2
    print("Controlled resonance, fixed target time. m, joint, reduced")
    for m in (8, 32, 128, 512):
        alpha = np.arcsin(tau/((m+1)*np.pi))
        joint, red = alternating(K, C, d, 1., np.tan(alpha), tau, m)
        check(joint, abs(np.sin(m*alpha)))
        check(red, np.sin(m*alpha)**2)
        print(f"{m:3d} {joint:.8f} {red:.8f}")
    # Exact unit error by tuning the duration instead of fixing tau.
    m = 16
    alpha = np.pi/(2*m)
    tau = (m+1)*np.pi*np.sin(alpha)
    check(alternating(K, C, d, 1., np.tan(alpha), tau, m), [1., 1.])
    print("Tuned duration, 16 calls. Both errors reach 1.")


if __name__ == "__main__":
    limits()
    model = carrier()
    print("Three sites. m, inverse strength, balanced joint error, reduced error")
    for m, inv in [(1, 400), (1, 4000), (1, 40000), (1, 160000),
                   (8, 1280000), (16, 2560000)]:
        joint, red = alternating(*model, 1/inv, 1., m)
        if inv == 160000*m:
            assert red < 1e-7
        print(f"{m:2d} {inv:7d} {joint:.3e} {red:.3e}")
    resonance()
