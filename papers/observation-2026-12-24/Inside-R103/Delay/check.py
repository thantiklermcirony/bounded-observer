"""A relative rate source in the R101 homogeneous model. Requires NumPy."""
import numpy as np

assert __debug__
w = np.array([884, 3094, 4760, 4250, 2380, 833, 168, 15])/16384
m = np.arange(2, 10)
theta = 2*np.pi*np.arange(9)/9
d = len(w)
I = np.eye(d)
J = np.diag(np.array([43, 67, 83, 91, 91, 83, 67, 43])/2)
hop = np.diag(np.sqrt([595/4, 315, 1755/4, 484, 1755/4, 315, 595/4]), 1)
J = J+hop+hop.T
spec, V = np.linalg.eigh(J)
K = (V*np.sqrt(spec))@V.T

def check(a, b):
    assert np.allclose(a, b, rtol=0, atol=5e-10), np.max(abs(a-b))

def tn(a):
    return np.linalg.svd(a, compute_uv=False).sum()

def polar(a):
    u, _, vh = np.linalg.svd(a)
    return u@vh

def check_readout(unitary):
    z, v = np.linalg.eig(unitary)
    check(v.conj().T@v, I)
    check((v*z)@v.conj().T, unitary)
    return z, v.conj().T

def delay(h):
    return np.sqrt(w[:, None])*np.exp(-1j*h[:, None]*theta)

def harmonic(Y):
    return (Y*np.exp(1j*theta))@Y.conj().T/len(theta)

def cap(M, eps):
    # Sharp for eps=0. For eps>0 this only bounds the best classical memory.
    ans = abs(M[0, 0])+tn(M[1:, 1:])
    for r in (M[0, 1:], M[1:, 0]):
        s = np.linalg.norm(r)
        if s < 1e-14:
            ans += s
        else:
            b = min(1-eps, eps*(np.abs(r).sum()/s)**2)
            ans += s*(np.sqrt((1-eps)*b)+np.sqrt(eps*(1-b)))
    return ans

def examples(M):
    # Construct a binary level filter, then an optimal angle measurement per branch.
    def filtered(e):
        p = np.r_[1-e, np.full(d-1, e)]
        return sum(tn(np.sqrt(q[:, None]*q[None, :])*M) for q in (p, 1-p))
    check(filtered(0), cap(M, 0))
    assert filtered(.01) <= cap(M, .01)+1e-12
    assert cap(M, .01) < tn(M)
    return filtered(.01)

def stationary(ell, omega, E, L, T, Y):
    # One complementary register per source sector, with no label delivered.
    lam = (m[:, None]+omega+(2*ell/9)*E[None, :]).ravel()
    complement = 100-lam
    assert complement.min() > 0
    check(lam+complement, 100.)
    # A matrix row is a matter basis vector, a column is a reference vector.
    matter = L@np.kron(V, I)
    amps = np.kron(V[0], np.sqrt(w))
    joint = matter*amps
    x = np.pi*np.arange(d)/4
    angle = 2*np.pi*np.arange(d)/d
    j = np.tile(np.arange(d), d)
    basis = np.exp(-1j*complement[:, None, None]*x[None, :, None]
                   +1j*j[:, None, None]*angle[None, None, :]).reshape(d*d, d*d)/d
    check(basis.conj().T@basis, np.eye(d*d))
    conditioned = (joint@basis.conj()).reshape(d*d, d, d)
    check(np.sum(abs(conditioned)**2, axis=0), np.full((d, d), 1/64))
    for r, a in enumerate(angle):
        twist = L@np.kron(I, np.diag(np.exp(1j*np.arange(d)*a)))@L.conj().T
        for s, t in enumerate(x):
            corrected = d*np.exp(-100j*t)*(twist@conditioned[:, s, r])
            check(corrected, matter@(amps*np.exp(-1j*lam*t)))
            if s == 4:
                check(corrected[-d:], -np.exp(-1j*np.pi*omega)*(T@Y[:, ell]))

def run(k):
    E = np.hypot(k, m)
    omega = E.sum()
    # Each branch is a cyclic permutation of eight masses over four +/- pairs.
    signs = np.array([1, -1]*4)
    for j in range(d):
        check(np.hypot(np.roll(m, -j), signs*k).sum(), omega)
        check((signs*k).sum(), 0)
        assert np.roll(m, -j)[0] == m[j]
    Y = delay(E)
    M = harmonic(Y)
    frozen = harmonic(delay(np.full(d, omega)))
    check(frozen, np.zeros_like(M))
    check(M[0, 0], 0)
    z, T = check_readout(polar(M))
    L = np.eye(d*d, dtype=complex)
    L[-d:, -d:] = T
    launch = np.kron(I[0], np.sqrt(w))
    Yout = []
    mean, ratecost = [], []
    for ell, phi in enumerate(theta):
        stationary(ell, omega, E, L, T, Y)
        shift = 2*ell/9
        bare = np.kron(K, I)+np.kron(I, np.diag(omega+shift*E))
        H = L@bare@L.conj().T
        D = H@H  # D/gamma
        evals, vec = np.linalg.eigh(D)
        check(np.sqrt(evals), np.sort((m[:, None]+omega+shift*E).ravel()))
        # Density event at x=pi on the positive reduced branch.
        state = vec@(np.exp(-1j*np.pi*np.sqrt(evals))*(vec.conj().T@launch))
        check(state[:-d], 0)
        check(state[-d:], -np.exp(-1j*np.pi*omega)*(T@Y[:, ell]))
        Yout.append(state[-d:])
        mean.append(np.vdot(launch, D@launch).real)
        ratecost.append(2*shift*(w@m+omega)*(w@E)+shift**2*(w@E**2))
    check(np.subtract(mean, mean[0]), ratecost)
    measured = np.real((z.conj()@(abs(np.array(Yout).T)**2))@np.exp(1j*theta)/9)
    check(measured, tn(M))
    check(mean[0], w@((m+omega)**2))
    small = examples(M)
    if not k:
        c = np.sqrt(w[1:]*w[:-1])
        check(tn(M), c.sum())
        check(cap(M, .01), c.sum()-c[0]*(1-2*np.sqrt(.01*.99)))
        check(small, cap(M, .01))
    # Additional positive-energy detector model from R102.
    mu = m/E
    scores = []
    for cosine in [1, 0]:
        p = (1+cosine*mu)/2
        scores.append(sum(tn(np.sqrt(q[:, None]*q[None, :])*M) for q in (p, 1-p)))
    check(scores[1], measured)
    assert scores[0] <= measured+1e-12
    # Cost of blindly using the rest-ladder readout on a moving clock.
    # The free wrap phase of the eight-point Fourier grid is fixed to zero.
    grid = np.roll(I, 1, axis=0)
    old = np.trace(grid.T@M).real
    print('k^2 %.8f, total free energy %.9f, momentum 0' % (k*k, omega))
    print('  mean D/gamma, zero shift %.7f, differential %.7f' %
          (mean[0], np.mean(mean)))
    print('  common rate score 0, differential optimum %.10f, rest grid %.10f' %
          (measured, old))
    print('  classical exact %.10f, at 1 percent feasible %.10f, upper %.10f' %
          (cap(M, 0), small, cap(M, .01)))
    print('  positive-energy port extension, real %.10f, quadrature %.10f' % tuple(scores))
    assert measured-cap(M, .01) > .027

check(spec, m**2)
check(V[0]**2, w)
check((V*np.exp(-1j*np.pi*m))@V.T@I[0], -I[-1])
check(K@K, J)
for k in (0., np.sqrt(65/3)):
    run(k)
print('18 source sectors and both calibration controls passed.')
print('1152 complementary-clock outcomes, total frequency 100, all corrected states matched.')
