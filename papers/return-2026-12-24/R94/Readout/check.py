"""R94. Quantum record checks. Python 3 and NumPy. Units hbar = 1."""
from math import ceil, log, pi, sin, sqrt
import numpy as np


def close(x, y):
    assert np.max(np.abs(x-y)) < 2e-11, (x, y)


def evolution(h, time=1.):
    e, u = np.linalg.eigh(h)
    return (u * np.exp(-1j*time*e)) @ u.conj().T


def source(r):
    # Basis |B at source 1>, |B at source 2>, then R record positions.
    s = np.zeros((r+2, 2), complex)
    s[:2] = np.array([[1, 1], [1, -1]])/sqrt(2)
    return s


def score(out, s):
    # Exact source fidelity and optimal single-site decoding.
    overlap = abs((s.conj().T @ out).diagonal())**2
    p = abs(out[2:])**2
    guesses = np.maximum(p[:, 0], p[:, 1]) + np.maximum(1-p[:, 0], 1-p[:, 1])
    return min(overlap), guesses/2


def ceiling(r, f, budget):
    return .5+min(1-f, sin(min(pi/2, budget))**2)/(2*ceil(r/2))


def check_construction():
    n = 0
    for r in (1, 2, 3, 4, 5, 8, 11, 32):
        s = source(r)
        for f in (0., .5, .9, 1.):
            for budget in (.1, pi/4, pi/2, 3.):
                theta = min(np.arccos(sqrt(f)), budget)
                target = np.zeros_like(s)
                for j in (0, 1):
                    if j < r:
                        target[2+j::2, j] = 1/sqrt(len(range(j, r, 2)))
                h = 1j*theta*(target@s.conj().T-s@target.conj().T)
                close(np.ptp(np.linalg.eigvalsh(h)), 2*theta)
                out = evolution(h)@s
                close(out.conj().T@out, np.eye(2))
                fidelity, guesses = score(out, s)
                close(fidelity, np.cos(theta)**2)
                close(min(guesses), ceiling(r, f, budget))
                close(evolution(h, -1)@out, s)
                if r <= 5:
                    # Independently trace every other two-level system out.
                    for j in range(r):
                        rho = []
                        for bit in (0, 1):
                            vec = np.zeros(2**(r+2), complex)
                            vec[2**np.arange(r+2)] = out[:, bit]
                            mat = np.moveaxis(vec.reshape([2]*(r+2)), -j-3, 0).reshape(2, -1)
                            rho.append(mat@mat.conj().T)
                        close(.5+sum(abs(np.linalg.eigvalsh(rho[0]-rho[1])))/4, guesses[j])
                n += 1
    print(f"PASS {n} sparse optimal writers, source retention, reversals and local decoding")
    print("worst local binary success, equal priors")
    print("R    F>=0,A<=pi/2   F>=0.90,A<=pi/2   F>=0,A<=pi/6")
    for r in (1, 2, 3, 4, 10, 101):
        print(f"{r:3}  {ceiling(r,0,pi/2):.8f}     {ceiling(r,.9,pi/2):.8f}       {ceiling(r,0,pi/6):.8f}")


def arbitrary_interactions():
    rng = np.random.default_rng(943)
    count = 0
    for r in range(1, 13):
        s = source(r)
        for _ in range(25):
            out, budget = s.copy(), 0.
            for _ in range(3):
                a = rng.normal(size=(r+2, r+2)) + 1j*rng.normal(size=(r+2, r+2))
                h = a+a.conj().T
                h *= rng.uniform(.01, 1.8)/np.ptp(np.linalg.eigvalsh(h))
                budget += np.ptp(np.linalg.eigvalsh(h))/2
                out = evolution(h)@out
            f, guesses = score(out, s)
            assert min(guesses) <= ceiling(r, f, budget)+2e-12
            count += 1
    print(f"PASS {count} time-varying sector Hamiltonians with three successive pulses")


def prospective_test():
    n, r, alpha = 10000, 10, .05
    retention = .92-sqrt(log((r+2)/alpha)/(2*n))
    observed = .53-sqrt(log((r+2)/alpha)/(4*n))
    allowed = ceiling(r, retention, pi/2)
    assert observed > allowed
    print("Hypothetical test only, simultaneous 95% lower bounds, 10000 trials per sign")
    print(f"F >= {retention:.6f}, worst success >= {observed:.6f}, model ceiling {allowed:.6f}")


def degenerate():
    s = source(0)
    z = s @ np.diag([1., -1.]) @ s.T
    y = np.array([[0., -1j], [1j, 0.]])
    h = np.kron(z, y)
    for angle in (0., .1, pi/8, pi/4):
        u = evolution(h, angle)
        rho = []
        for bit in (0, 1):
            init = np.kron(s[:, bit], np.array([1., 0.]))
            final = (u@init).reshape(2, 2)
            close(final@final.conj().T, np.outer(s[:, bit], s[:, bit]))
            rho.append(final.T@final.conj())
            mixed = np.kron(np.outer(s[:, bit], s[:, bit]), np.eye(2)/2)
            close(u@mixed@u.conj().T, mixed)
        close(.5+sum(abs(np.linalg.eigvalsh(rho[0]-rho[1])))/4,
              (1+sin(2*angle))/2)

    def tensor(*ops):
        v = np.array(1.)
        for op in ops:
            v = np.kron(v, op)
        return v

    # Three fresh distinguishable memories. Source states are not disturbed.
    free = 7.*np.eye(16)  # one excitation plus common rest mass
    u = np.eye(16)
    for j in range(3):
        a = tensor(z, *(y if i == j else np.eye(2) for i in range(3)))
        u = evolution(a, pi/4)@u
    for bit in (0, 1):
        own = s[:, bit]
        blank = np.array([1., 0.])
        init = tensor(own, *([blank]*3))
        final = u@init
        close(final, tensor(own, *([own]*3)))
        close(u.conj().T@final, init)
        close(final.conj()@free@final, init.conj()@free@init)
    print("PASS width-limited degenerate pointer, mixed blank failure, three copies and inverse")


def minimum(s, r, k):
    a = r/k
    return max(0., sqrt((1-a)*s)-sqrt(a*(1-s)))**2


def general_codes():
    count = 0
    for k in range(2, 14):
        i = np.arange(k)
        basis = np.exp(2j*pi*np.outer(i, i)/k)/sqrt(k)
        for r in range(1, k):
            for f in (.1, .5, .9, 1.):
                goal = r/k + f*(1-r/k)
                q = minimum(goal, r, k)
                states = np.vstack((basis[:r]*sqrt((1-q)*k/r), basis[r:]*sqrt(q*k/(k-r))))
                close((abs(states)**2).sum(axis=0), 1.)
                close((abs(states[r:])**2).sum(axis=0), q)
                close(abs((basis.conj().T@states).diagonal())**2, goal)
                stationary = np.eye(k)
                stationary[:, r:] *= f
                stationary[0, r:] += 1-f
                close(np.trace(stationary)/k, goal)
                close(stationary[r:].sum()/k, goal-r/k)
                count += 1
    print(f"PASS {count} optimal coherent and energy-diagonal codes for K=2..13")
    print("K=2, rank=1, success=0.99, required mean energy / gap")
    print(f"coherent {minimum(.99,1,2):.8f}, energy-diagonal {(.99-.5):.8f}")


if __name__ == "__main__":
    check_construction()
    arbitrary_interactions()
    prospective_test()
    degenerate()
    general_codes()
