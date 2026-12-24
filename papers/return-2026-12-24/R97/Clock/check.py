"""R97. Two matched output lines with a reversible ready flag. Python + NumPy."""

from fractions import Fraction as F
from math import e, factorial, log10, pi, sqrt

import numpy as np

XI = {"real": (1672, 1648, 1656, 1632), "complex": (2172, 2064, 2148, 2040)}
g, delta2, gap, nu = F(1, 25), 13, 1, 4
L, J = 12287, 10
lo, hi = 1024, 2048


def ratio(p):
    G, A, B, AB = p
    return (G-A)*(B-AB)/((G-B)*(A-AB))


def eigendata(L, u, a):
    """Eigenvalue angles by monotone bisection, and rows of eigenvectors."""
    assert u > 0 and abs(a) < 2-u
    targets = pi*np.arange(1, L+2)
    left, right = (targets-pi)/(L+1), targets/(L+1)
    for _ in range(60):
        t = (left+right)/2
        phi = np.arctan2(u*np.sin(t), (2-u)*np.cos(t)-a)
        small = (L+1)*t+phi < targets
        left, right = np.where(small, t, left), np.where(small, right, t)
    c, s = np.cos(t), np.sin(t)
    D = ((2-u)*c-a)**2 + (u*s)**2
    dphi = u*(2-u-a*c)/D
    norm = np.sqrt((L+1+dphi)/2)

    def row(j):
        return np.sin((L+1-j)*t)/norm/(sqrt(u) if j == 0 else 1)

    return 2*c, row


def verify_lines():
    """Direct evolution, including both ports, signal copy and ready bit."""
    dim, gate = 7, 4
    for u, a in ((0.31, -0.85), (1.4, 0.55), (1, 0), (1.02, -.25)):
        eig, row = eigendata(dim, u, a)
        U = np.array([row(j) for j in range(dim+1)])
        H = np.diag(np.ones(dim), 1)
        H[0, 1] = sqrt(u)
        H = H+H.T
        H[0, 0] = a
        assert np.max(abs(U.T@U - np.eye(dim+1))) < 2e-13
        assert np.max(abs(H@U - U*eig)) < 2e-13
        # Four memory states at each vertex. Bits 0 and 1 are signal, ready.
        n = 4*(1+2*dim)
        K = np.zeros((n, n))
        K[:4, :4] = np.eye(4)*a
        p = 0.372
        for port in (0, 1):
            for j in range(1, dim+1):
                frm = 0 if j == 1 else port*dim+j-1
                to = port*dim+j
                hop = sqrt(u*(p if port else 1-p)) if j == 1 else 1
                mask = (port if j == 1 else 0) + 2*(j == gate)
                for b in range(4):
                    K[4*to+(b ^ mask), 4*frm+b] = hop
        K = np.tril(K)+np.tril(K, -1).T
        val, vectors = np.linalg.eigh(K)
        for tau in (.83, 2.3, 5.9, 16.7, 31.1):
            evolved = vectors @ (vectors[0]*np.exp(-1j*tau*val))
            memory = (abs(evolved)**2).reshape(-1, 4).sum(axis=0)
            reduced = U @ (U[0]*np.exp(-1j*tau*eig))
            assert abs(sum(abs(reduced[gate:])**2)-sum(memory[2:])) < 1e-12
            assert abs(memory[3]/sum(memory[2:])-p) < 1e-11


verify_lines()
print("PASS direct diagonalization of two output lines with signal and ready bits")
print("PASS eigenvector formula at four detunings and couplings")

# Uniform bounds in the whole chosen band, with no setting-dependent timing.
d = .70**2
TV = [4*1.05/(pi*d)]
for j in range(1, J):
    TV.append(2*sqrt(1.05)*((j+1)+.25*j+.05*(j-1)+1.30)/(pi*d))
logtail = log10(2)+(L+1)*log10(2*e*hi/(L+1))
assert logtail < -500
failure = (sqrt(sum(x*x for x in TV))/lo + 1e-12)**2  # conservative tail
print(f"L={L}, ready j>={J}, u in [0.95,1.05], |a|<=0.25")
print(f"Phase-averaged ready >= {1-2*(J-1+1/.95)/(L+1):.8f}")
print(f"Finite line amplitude tail log10 <= {logtail:.3f}")
print(f"All times in [{lo},{hi}] ready >= {1-failure:.8f} (rounded)")
print(f"Record loss in one further unit <= {(2**J/factorial(J))**2:.8e}")

for name, values in XI.items():
    probs = [g*g*x/(delta2+g*g*x) for x in values]
    assert ratio(probs) == (F(9, 4) if name == "real" else F(81, 4))
    assert ratio([F(3, 100)+F(9, 10)*p for p in probs]) == ratio(probs)
    # A reference port leaking the setting can force every fraction to 1/2.
    assert all(g*g*x/(g*g*x+g*g*x) == F(1, 2) for x in values)
    print(f"\n{name}, conditional ratio = {ratio(probs)}")
    contrast = -2*probs[0]-probs[1]+3*probs[2]
    assert (contrast < 0) == (name == "real")
    assert abs(contrast) > 6*hi*1.6e-7/(1-failure)
    print(f"Conditional sign contrast = {float(contrast):.9f}")
    print("setting    u          signal       phase ready   min ready (17 times)")
    unconditional = []
    for state, x, p in zip(("G", "A", "B", "AB"), values, probs):
        u = float((delta2+g*g*x)/nu**2)
        a = -gap/nu
        assert .95 <= u <= 1.05 and abs(a) <= .25
        eig, row = eigendata(L, u, a)
        R = np.array([row(j) for j in range(J)])
        assert np.max(abs(R@R.T-np.eye(J))) < 1e-10
        phase_ready = 1-np.sum((R*R[0])**2)
        assert phase_ready >= 1-2*(J-1+1/u)/(L+1)
        amps = (R*R[0]) @ np.exp(-1j*np.outer(eig, np.linspace(lo, hi, 17)))
        ready = 1-np.sum(abs(amps)**2, axis=0)
        assert min(ready) >= 1-failure
        print(f"{state:5s}  {u:.7f}  {float(p):.9f}  {phase_ready:.9f}   {min(ready):.11f}")
        # Deliberate failure: no conditioning, L=1 at dimensionless time 2.94.
        freq = sqrt(u+a*a/4)
        unconditional.append(float(p)*u/freq**2*np.sin(2.94*freq)**2)
    wrong = ratio(unconditional)
    assert abs(wrong-float(ratio(probs))) > 1e-4
    print(f"Control, single step, blank counted as no, tau=2.94, ratio = {wrong:.7f}")
print("\nPASS calibrated common gain, setting-dependent reference failure, blank control")
