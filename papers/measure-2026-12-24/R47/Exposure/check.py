"""Finite-dimensional checks for R47. Python 3.12 and NumPy."""
from fractions import Fraction as F
from math import comb, pi, sqrt
import numpy as np

PLUS = np.array([1., 1.])/sqrt(2)
MINUS = np.array([1., -1.])/sqrt(2)
ZERO, ONE = np.eye(2)
I = np.eye(2)
SINGLET = np.array([0., 1., -1., 0.])/sqrt(2)


def ket(v):
    return np.outer(v, np.conj(v))


def near(a, b, tol=1e-10):
    err = abs(np.asarray(a)-np.asarray(b)).max()
    assert err < tol, (err, a, b)


def dist(a, b):
    return np.sum(abs(np.linalg.eigvalsh(a-b)))/2


def partial(rho):
    x = rho.reshape(2, 2, 2, 2)
    return np.einsum("abcb->ac", x), np.einsum("abad->bd", x)


def state_after(rho, clock_vector):
    y = np.kron(I, clock_vector[:, None])
    out = y.conj().T @ rho @ y
    return out/np.trace(out)


def dephase(rho, e):
    f = np.subtract.outer(e, e)
    return rho * (abs(f) < 1e-12)


def common_erasure(rho, spectra):
    # Average over the sum of independently uniform exposures, using one
    # positive gap per factor. Duplicate factors have no effect on the zeros.
    gaps = sorted({a-b for energy in spectra for a in energy for b in energy if a-b > 1e-10})
    outputs = []
    for e in spectra:
        f = np.subtract.outer(e, e)
        avg = rho.astype(complex)
        for gap in gaps:
            avg *= np.sinc(f/gap)*np.exp(-1j*pi*f/gap)
        near(avg, dephase(rho, e))
        outputs.append(avg)
    return outputs


def windows():
    rng = np.random.default_rng(47)
    loads = np.add.outer([0., 3.], [1., 6.]).ravel()
    for j in range(100):
        def vector():
            x = rng.normal(size=2) + 1j*rng.normal(size=2)
            return x/np.linalg.norm(x)
        rho = ket(np.kron(vector(), vector()))
        read = vector()
        length, start = 10**rng.uniform(2., 5.), rng.uniform(-1e4, 1e4)
        conditioned, rates, gaps = [], [], []
        for k in (0, 33):
            e = np.sqrt(k+loads)
            gaps.append(min(np.diff(sorted(e))))
            freq = np.subtract.outer(e, e)
            mean = rho*np.exp(-1j*freq*(start+length/2))*np.sinc(freq*length/(2*pi))
            rates.append(np.trace(np.kron(I, ket(read))@mean).real)
            conditioned.append(state_after(mean, read))
        bound = 3*sum(1/x for x in gaps)/(length*max(rates))
        assert dist(*conditioned) <= bound+1e-12
    print("100 finite uniform windows and conditional distance bounds passed.")


def rational_grid():
    width = 12
    count = 0
    for i in range(width+1):
        for j in range(width+1-i):
            for k in range(width+1-i-j):
                l = width-i-j-k
                a, b, c, h = [F(v, width) for v in (i, j, k, l)]
                for m in range(width+1):
                    if m*m > j*k:
                        continue
                    w = F(m, width)
                    v = a*h-b*c
                    cost = abs(v)+max(abs(v), w)
                    assert cost >= w+max(0, w-F(1, 4))
                    if w*w <= a*h:
                        assert 2*w <= F(1, 2)
                    count += 1
    print(f"{count} rational stationary examples passed, including separability bounds.")


def stationary():
    for d in np.linspace(0, 1, 101):
        w = d/2
        b = max(.25, w)
        plus = np.diag([.5-b, b, b, .5-b])
        plus[1, 2] = plus[2, 1] = w
        minus = plus.copy()
        minus[1, 2] = minus[2, 1] = -w
        cost = w+max(0., w-.25)
        for state in (plus, minus):
            assert np.linalg.eigvalsh(state).min() > -1e-12
            near(dephase(state, np.sqrt([1, 2, 2, 3])), state)
            a, b = partial(state)
            near(dist(state, np.kron(a, b)), cost)
            near(dist(state_after(state, PLUS), state_after(state, MINUS)), d)
            phase = np.diag([1, np.exp(-.43j)])
            near(state_after(state, phase@PLUS),
                 phase@state_after(state, PLUS)@phase.conj().T)
        near(dist(state_after(plus, PLUS), state_after(minus, PLUS)), d)
    prod = ket(np.kron(PLUS, PLUS))
    states = common_erasure(prod, [np.sqrt(k+np.array([0, 1, 1, 2])) for k in (1, 7, 31)])
    for state in states:
        near(state, states[0])
        near(dist(state_after(state, PLUS), state_after(state, MINUS)), .5)
    print("101 optimal two-level contrasts, covariant rotations and common product erasure passed.")


def coarse_clock():
    energies, measurement = [], np.zeros((6, 6))
    for j, (d, e) in enumerate([(3, 2), (2, 1), (3, 1)]):
        u = (e*sqrt(1+132/(d*d-e*e))-d)/2
        assert u > 0
        energies += [u*u, (u+d)**2]
        s = slice(2*j, 2*j+2)
        measurement[s, s] = ket(MINUS if j == 2 else PLUS)
    answers = []
    for k in [0, 33]:
        e = np.sqrt(k+np.asarray(energies))
        clock = np.ones(6)/sqrt(6)
        for t in np.linspace(0, 15, 201):
            v = np.exp(-1j*t*e)*clock
            near(v.conj()@measurement@v, .5+np.cos(2*t)/6)
        answers.append(ket(np.exp(-.7j*e)*clock))
        body = np.sqrt(k+np.array([1, 9]))
        full = dephase(ket(np.kron(clock, PLUS)), np.add.outer(e, body).ravel())
        num = np.trace(np.kron(measurement, ket(PLUS))@full)
        den = np.trace(np.kron(measurement, I)@full)
        near(den, .5)
        near(num/den, 7/12 if k == 0 else .5)
    assert dist(*answers) > .01
    print("Coarse clock matches at 402 exposures across two sources, full states differ.")
    print("Under separate roots the conditional means are 7/12 and 1/2.")


def trials():
    loads = np.add.outer([0, 3], [1, 6]).ravel()
    initial = np.kron(np.kron(PLUS, ZERO), np.kron(ONE, PLUS))
    active = [2, 3, 10, 11]
    separate, joint = [], []
    for k in (0, 33):
        e = np.sqrt(k+loads)
        additive = np.add.outer(e, e).ravel()
        single = np.sqrt(k+np.add.outer(loads, loads).ravel())
        separate.append(additive)
        joint.append(single)
        delta = (e[2]-e[0])-(e[3]-e[2])
        for t in np.linspace(0, 40, 251):
            state = np.exp(-1j*t*additive)*initial
            near(abs(SINGLET@state[active])**2, (1-np.cos(delta*t))/4)
    def reduce_to_active(spectra):
        return [state[np.ix_(active, active)] for state in common_erasure(ket(initial), spectra)]
    sep0, sep1 = reduce_to_active(separate)
    joint0, joint1 = reduce_to_active(joint)
    near(dist(sep0, sep1), .25)
    near(np.trace(ket(PLUS)@state_after(sep0, PLUS)), .75)
    near(np.trace(ket(PLUS)@state_after(sep1, PLUS)), .5)
    for state in (joint0, joint1, sep1):
        near(state, np.eye(4)/4)
    print("Separate roots give distance 1/4 and one root gives zero after averaging.")
    print("Conditional plus probabilities with separate roots are 3/4 and 1/2.")
    for n in [1, 2, 8, 64, 256, 512]:
        # Average (3+cos u)^n / 4^n using the exact even moments of cosine.
        miss = sum(F(comb(n, 2*j)*3**(n-2*j)*comb(2*j, j), 4**(n+j))
                   for j in range(n//2+1))
        assert 0 < miss <= 1 and float(miss) < sqrt(pi/(2*n))
        print(f"Shared exposure, {n:3d} pairs, one-cycle miss {float(miss):.8f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    rational_grid()
    windows()
    stationary()
    coarse_clock()
    trials()
