"""R196. Closed finite examples of emission, absorption and memory transfer."""

import math
import numpy as np


def near(x, y):
    np.testing.assert_allclose(x, y, rtol=3e-10, atol=2e-10)


def adj(x):
    return x.conj().T


def trace_norm(x):
    return np.linalg.svd(x, compute_uv=False).sum()


def check_bound():
    rng = np.random.default_rng(120196)
    for k in range(240):
        d, e = 1 + k % 5, 1 + k % 7
        v = rng.normal(size=(2, d, e)) + 1j*rng.normal(size=(2, d, e))
        eta = rng.random(2)
        a, b = [x * math.sqrt(q)/np.linalg.norm(x) for x, q in zip(v, eta)]
        lost = trace_norm(adj(a)@a-adj(b)@b)/2
        phase = trace_norm(a@adj(b))
        tag = np.zeros((d, d), complex)
        h = np.block([[tag, a@adj(b)], [b@adj(a), tag]])
        near(phase, trace_norm(h)/2)
        assert phase**2 + lost**2 <= eta.mean()**2+1e-10
        assert phase <= math.sqrt(eta.prod()) + 1e-10
    print("240 accepted-state bounds passed with unequal efficiencies and arbitrary residual spaces.")


def acceptance(d, length, phase):
    """Unconditional hit probability with both reference pulses pure."""
    h = np.arange(1, d)
    corr = np.maximum(0., 1.-2*h/length)*np.maximum(0., 1.-h/length)
    return (d + 2*np.sum((d-h)*corr*np.cos(h*phase)))/d**2


def devices(d, rate, gamma):
    # Label (memory, emitted, polarization, mode). Last mode d denotes a hit.
    labels = [(b, m, pol, j) for b in range(2) for m in (0, 1)
              for pol in range(m+1) for j in range(d+1)]
    n = len(labels)
    identity = np.eye(n, dtype=complex)
    emit = identity.copy()
    detect = identity.copy()
    lookup = {label: identity[i] for i, label in enumerate(labels)}
    for b in range(2):
        wave = [1., 0.] if b == 0 else [gamma, math.sqrt(1.-abs(gamma)**2)]
        for j in range(d):
            x = lookup[b, 0, 0, j]
            y = sum(v*lookup[b, 1, p, j] for p, v in enumerate(wave))
            emit += (math.sqrt(1-rate)-1)*(np.outer(x, x.conj())+np.outer(y, y.conj()))
            emit += math.sqrt(rate)*(np.outer(y, x.conj())-np.outer(x, y.conj()))
        for m in (0, 1):
            for p in range(m+1):
                x = sum(lookup[b, m, p, j] for j in range(d))/math.sqrt(d)
                y = lookup[b, m, p, d]
                # Rotation from bright state x into hit y at angle pi/2.
                detect += np.outer(y, x)-np.outer(x, y)-np.outer(x, x)-np.outer(y, y)
    near(adj(emit)@emit, identity)
    near(adj(detect)@detect, identity)
    return labels, emit, detect


def terminal(emit, detect, time):
    """Diagonalize the entire three-position controller in a common energy shell."""
    n = len(emit)
    zero = np.zeros_like(emit)
    h = 2*np.eye(3*n)-math.sqrt(2)*np.block([
        [zero, adj(emit), zero],
        [emit, zero, adj(detect)],
        [zero, detect, zero]])
    w, v = np.linalg.eigh(h)
    near(w, np.repeat([0., 2., 4.], n))
    z = (v*np.exp(-1j*time*w))@adj(v)
    end = z[2*n:, :n]
    near(end, -np.exp(-2j*time)*np.sin(time)**2 * (detect@emit))
    return end


def run_shells(rate, gamma, x, detector_x, detector_t, time):
    d, p, r, length = 3, 11, 7, 9
    nmax = p+d-1
    # Complete list of total shell labels occupied by the launch.
    a, b = np.meshgrid(np.arange(2*nmax, 2*nmax+length),
                       np.arange(nmax, nmax+length))
    ij = np.arange(d)
    k = p+ij
    shell = np.unique(np.column_stack(((2*k+a[..., None]).ravel(),
                                      (k+b[..., None]).ravel())), axis=0)
    u, v = shell.T
    labels, emit, detect = devices(d, rate, gamma)
    transfer = terminal(emit, detect, time)
    launch = np.zeros((len(labels), len(u), 2), dtype=complex)
    hits = {}
    for index, (bit, m, pol, j) in enumerate(labels):
        n = 0 if j == d else p+j-m*r
        right = u-2*(n+m*r)
        left = v-(n+m*r)
        assert right.min() >= 0 and left.min() >= 0
        assert np.array_equal(3*n+3*m*r+right+left, u+v)
        assert np.array_equal(n+m*r+right-left, u-v)
        if j == d:
            hits[m, pol, bit] = index
        if j != d and not m:
            support = (2*nmax <= right) & (right < 2*nmax+length)
            support &= (nmax <= left) & (left < nmax+length)
            phase = -n*x-right*(detector_x-detector_t)+left*(detector_x+detector_t)
            launch[index, :, bit] = support*np.exp(1j*phase)/(length*math.sqrt(d))
    near(np.sum(abs(launch)**2, axis=(0, 1)), [1., 1.])
    out = (transfer@launch.reshape(len(labels), -1)).reshape(launch.shape)
    # Trace away both outgoing detector pulses, unobserved radiation and failed events.
    states = []
    for code in ([1., 0.], [0., 1.], [1., 1.], [1., -1.]):
        psi = out@(np.array(code)/np.linalg.norm(code))
        state = np.zeros((5, 5), complex)
        for m in (0, 1):
            for pol in range(m+1):
                amps = psi[[hits[m, pol, bit] for bit in range(2)]]
                pair = slice(2*m, 2*m+2)
                state[pair, pair] += amps@adj(amps)
        state[4, 4] = 1.-np.trace(state).real
        assert np.linalg.eigvalsh(state).min() > -1e-9
        states.append(state)
    classical = trace_norm(states[0]-states[1])/2
    coherent = trace_norm(states[2]-states[3])/2
    phi = detector_x-x-3*detector_t
    accept = acceptance(d, length, phi)*np.sin(time)**4
    near(classical, accept)
    near(coherent, accept*((1-rate)+rate*abs(gamma)))
    return len(shell)


def contact_test():
    # One band, one memory value, no radiation. Fix momentum zero.
    # The bare contact connects every compatible incoming/outgoing pair.
    width = 3
    initial = [(n, a, a+n) for n in range(1, width+1) for a in range(1, 10-n)]
    final = [(c, c) for c in range(1, 10)]
    energies = np.array([3*n+a+b for n, a, b in initial]+[c+d for c, d in final])
    n_in = len(initial)
    v = np.zeros((len(energies), len(energies)), dtype=complex)
    v[n_in:, :n_in] = 1j/math.sqrt(width)
    v += adj(v)
    gap = energies[:, None]-energies[None, :]
    avg = v*(gap == 0)
    for k, (n, a, b) in enumerate(initial):
        for j, (c, d) in enumerate(final):
            assert (avg[j+n_in, k] != 0) == (c == a+2*n and d == b+n)
    tau = math.pi/2
    norm = lambda x: np.linalg.norm(x, ord=2)
    bound = sum(2*norm(v*(gap == w))/abs(w) for w in np.unique(gap) if w != 0)
    bound *= 1+tau*(norm(v)+norm(avg))
    def unit(h, t):
        w, q = np.linalg.eigh(h)
        return (q*np.exp(-1j*t*w))@adj(q)
    ref = unit(avg, tau)
    selected = (energies[:n_in] == 14)
    assert sum(selected) == width
    bright = np.r_[selected/math.sqrt(width), np.zeros(len(final))]
    near(ref@bright, np.eye(len(energies))[n_in+final.index((7,7))])
    errors = []
    for eps in (1/20, 1/200, 1/2000):
        t = tau/eps
        actual = np.exp(1j*t*energies)[:, None]*unit(np.diag(energies)+eps*v, t)
        errors.append(norm(actual-ref))
        assert errors[-1] <= eps*bound
    assert errors[2] < errors[1] < errors[0]
    print("Projected contact test. Full operator errors at coupling 1/20, 1/200, 1/2000:",
          ", ".join(f"{e:.6f}" for e in errors))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    check_bound()
    count = 0
    for rate in (0., .4, 1.):
        for gamma in (0., .3+.4j, -1., 1.):
            for when in (.63, math.pi/2):
                for shift in (0., .45, 1.9):
                    count += run_shells(rate, gamma, .31, .31+.75+shift, .25, when)
    print(f"72 full launch and readout cases across {count} occupied shell instances passed.")
    print("Every shell conserves energy and momentum including radiation, detector recoil and storage.")
    print("Blank and missed events counted. Controller spectrum, terminal amplitudes and both codes verified.")
    contact_test()

    d, p, r, length = 16, 64, 60, 1600
    peak = acceptance(d, length, 0.)
    near(peak, 1-(d*d-1)/(d*length)+(d*d-1)/(3*length**2))
    mean = p+(d-1)/2
    print(f"Deterministic emission. Mean momentum {mean:.1f} -> {mean-r:.1f}. "
          f"Radiated fraction {r/mean:.6f}.")
    print(f"At alignment: hit {peak:.8f}, best bit success {(1+peak)/2:.8f}.")
    print(f"At offset 2 pi / 16: hit {acceptance(d, length, 2*math.pi/d):.8f}.")
    print(f"Uniformly random relative phase: mean hit {1/d:.8f}.")
    print("Conditional phase contrast with common / orthogonal radiation: 1 / 0.")
    print(f"Detector mean energy {3*(p+d-1)+length-1}, input {3*mean:.1f}, "
          f"radiated {3*r}, residual {3*(mean-r):.1f}.")


if __name__ == "__main__":
    main()
