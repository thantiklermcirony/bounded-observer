"""R96 projected exchange. Replay offline with Python and NumPy, assertions enabled."""
from fractions import Fraction as Q
from math import pi, sqrt, sin, asin, ceil, log
import numpy as np

if not __debug__:
    raise RuntimeError('Run without -O')
N = 12
EDGES = N*(N-1)  # both complete banks
SECTORS = [(2, 0), (4, 0), (2, 2), (4, 2)]  # G, A, B, AB
PAULI = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def close(a, b, tol=2.e-12):
    np.testing.assert_allclose(a, b, atol=tol, rtol=tol)


def parameters(d):
    return (6, Q(1), Q(1)) if d == 4 else (8, Q(2, 9), Q(2, 3))


def realify(A):
    return np.block([[A.real, -A.imag], [A.imag, A.real]])


def targets(d):
    """Independent R95 target in phase and spin coordinates."""
    D, A, B = parameters(d)
    basis = []
    for j, P in enumerate([np.eye(2)]+PAULI):
        t = -1j*realify(1j*P) if d == 4 else np.pad(P, ((0, 1), (0, 1)))
        t = (t-np.eye(d)*np.trace(t)/d)/sqrt(A if j == 0 else B)
        basis.append(t)
    return sum(np.kron(t, t) for t in basis)


def one_edge(d):
    D, _, _ = parameters(d)
    R = 1j*realify(1j*np.eye(2)) if d == 4 else np.diag([-1., -1., 1.])
    eye = np.eye(d)
    I = np.eye(d*d)
    close(R@R, eye)
    close(R.conj().T, R)
    omega = eye.flatten()/sqrt(d)
    swap = I.reshape(d, d, d, d).swapaxes(0, 1).reshape(d*d, d*d)
    accepted = (I-swap)/2 if d == 4 else I-np.outer(omega, omega)
    close(accepted@accepted, accepted)
    close(np.trace(accepted), D)
    # Input site and normalized blank, then swap the site with the first half.
    init = np.kron(eye, omega[:, None])
    port = d*np.kron(eye, accepted) @ np.kron(swap, eye) @ init
    close(port.conj().T@port, D*eye)
    # Apply a coherent parity bit before and after the local action.
    z = np.eye(2)[:, :1]
    C = np.kron((eye+R)/2, np.eye(2))+np.kron((eye-R)/2, PAULI[0])
    axes = np.eye(2*d**3).reshape(d, d*d, 2, d, d*d, 2)
    reorder = axes.transpose(0, 2, 1, 3, 4, 5).reshape(2*d**3, 2*d**3)
    tagged = np.kron(C, I) @ reorder
    out = tagged @ np.kron(port, np.eye(2)) @ C @ np.kron(eye, z)
    # Reshape to tag outcome, bus output, site action.
    matrices = out.reshape(d, 2, d*d, d).transpose(1, 2, 0, 3)
    for j, m in enumerate(matrices):
        close(R@m@R, (-1)**j*m)
    close(sum(m.conj().T@m for m in matrices.reshape(-1, d, d)), D*eye)
    even, odd = matrices

    def stack(arr, left):
        return np.vstack([np.kron(x, eye) if left else np.kron(eye, x) for x in arr])

    L, M = [stack(even, s) for s in (True, False)]
    U, V = [stack(odd, s) for s in (True, False)]
    T = np.vstack((L-M, U, -V))
    K = targets(d)
    close(T.conj().T@T, 2*D*I-2*K)
    bright = np.vstack((L+M, U, V))
    close(bright.conj().T@bright, 2*D*I+2*K)
    # A common parity record does not suppress exchange of odd channels.
    shared = np.vstack((L-M, U-V))
    bad = shared.conj().T@shared
    global_R = np.kron(R, R)
    local_R = np.kron(R, eye)
    close(global_R@bad@global_R, bad)
    close(local_R@K@local_R, K)
    miss = np.linalg.norm(local_R@bad-bad@local_R, ord=2)
    assert miss > 1
    # Verify eigenvectors of the full block without constructing its dark space.
    strength, basis = np.linalg.eigh(T.conj().T@T)
    assert strength.min() > .01
    upper_vectors = T@basis/np.sqrt(strength)
    close(upper_vectors.conj().T@upper_vectors, I)
    g, delta = .13, .9
    for sign in (-1, 1):
        energies = (delta+sign*np.sqrt(delta**2+4*g*g*strength))/2
        excited = upper_vectors*(energies/(g*np.sqrt(strength)))
        close(g*T.conj().T@excited, basis*energies)
        close(g*T@basis+delta*excited, excited*energies)
    print(f'd={d} PASS swapped blank, parity tags, dark and bright ports, {2*d*d} coupled eigenvectors')
    print(f'  shared-tag local parity commutator norm {miss:.6f}')


def eigenvalue(d, state, central=Q(1), spin=Q(1)):
    D, A, B = parameters(d)
    k, l = state
    # Both banks can carry the specified opposite charges and common spin.
    for sign in (-1, 1):
        n = N if d == 4 else 2*N//3+sign*k
        assert 0 <= n <= N and 0 <= l <= n and (n-l)%2 == 0
    assert k % 2 == 0 and 0 <= k <= N
    # Sum of squares on each individual bank, calculated separately.
    result = Q(0)
    for sign in (-1, 1):
        n = 2*N//3+sign*k
        st, sx = (N, 3*N) if d == 4 else (Q(n, 2)+2*(N-n), Q(9*n, 2))
        self_sum = st*central+sx*spin
        odd_sum = D*N-st-sx
        collective = central*k*k/A+spin*l*(l+2)/B
        result += (N-1)*(self_sum+odd_sum) - (collective-self_sum)
    center = 2*EDGES*(D-4)+2*N*N*(central+3*spin)
    assert result == center-2*(central*k*k/A+spin*l*(l+2)/B)
    return result


def launch(xi, g, duration, delta=1.):
    w = sqrt(delta*delta+4*g*g*xi)
    return 4*g*g*xi/w**2*sin(w*duration/2)**2


def random_stop(xi, g, gamma, delta=1):
    # The energy unit for the rate is hbar*gamma.
    return 2*g*g*xi/(delta**2+gamma**2+4*g*g*xi)


def invariant(y):
    G, A, B, AB = y
    return (G-A)*(B-AB)/((G-B)*(A-AB))


def timer(d, x, ratio):
    count = 0
    for ct, sx in [(Q(1), Q(1)), (Q(1, 4), Q(3)), (Q(3), Q(2, 3))]:
        values = [eigenvalue(d, s, ct, sx) for s in SECTORS]
        for g in (Q(1, 1000), Q(1, 50), Q(1)):
            for rate in (Q(1, 2), Q(1), Q(13)):
                for gain, offset in [(1, 0), (Q(9, 10), Q(3, 100))]:
                    y = [offset+gain*random_stop(q, g, rate) for q in values]
                    assert invariant(y) == (ratio*ct/sx)**2
                    count += 1
    print(f'  PASS {count} exact exponential-stop identities')
    g = Q(1, 50)
    y = [Q(3, 100)+Q(9, 10)*random_stop(q, g, 1) for q in x]
    G, A, B, AB = y
    three = (G-A)/(G-B)
    assert ratio < three < ratio*x[2]/x[1]
    score = (G-A)-3*(G-B)
    assert (score < 0) == (d == 4)
    n = ceil(14*log(100)/(2*float(score)**2))
    print('  random stop, recorded G A B AB', ' '.join(f'{float(q):.9f}' for q in y))
    print(f'  cross ratio {invariant(y)}, three-setting ratio {float(three):.7f}')
    print(f'  signed contrast {float(score):.9f}, sufficient independent shots per setting {n:,}')
    # Independent check via direct time integration in units hbar=Delta=1.
    nodes, weights = np.polynomial.legendre.leggauss(200)
    times = 20*(1+nodes)
    for xi in x:
        integral = 20*sum(w*np.exp(-t)*launch(float(xi), float(g), t)
                          for t, w in zip(times, weights))
        close(integral, float(random_stop(xi, g, 1)))
        # A rate that depends on the prepared sector hides all variation.
        fixed = Q(1, 5)
        rate2 = 2*g*g*xi/fixed-1-4*g*g*xi
        assert rate2 > 0 and 2*g*g*xi/(1+rate2+4*g*g*xi) == fixed
    print('  PASS direct time averages and a state-dependent timer hiding all four signals')


def check(d):
    D, A, B = parameters(d)
    ratio = 3*B/(2*A)
    x = [eigenvalue(d, state) for state in SECTORS]
    xg, xa, xb, xab = x
    assert (xg-xa)/(xg-xb) == ratio
    assert xg+xab == xa+xb
    assert x == ([1672, 1648, 1656, 1632] if d == 4 else [2172, 2064, 2148, 2040])
    print(f'd={d} xi(G,A,B,AB)', *x, 'squared splitting ratio', ratio)
    timer(d, x, ratio)
    # Additional null test. Multiplicity states with k=0 need not be exchange-odd.
    test, ref, slope = ((4, 2), (0, 4), 16) if d == 4 else ((4, 0), (0, 6), 72)
    for ct in [Q(1, 4), Q(1), Q(3)]:
        for sx in [Q(1, 2), Q(1), Q(2)]:
            diff = eigenvalue(d, test, ct, sx)-eigenvalue(d, ref, ct, sx)
            assert diff == -2*slope*(ct-sx)
    xmax = 2*D*EDGES+8*N
    assert eigenvalue(d, (0, 0)) == xmax
    print('  g/Delta, dressed ratio, maximum lower-state admixture, maximum launch transfer')
    for g in (.0001, .001, .01, .05, .5):
        # Use the bare vacuum + excited image blocks, hbar=Delta=1.
        W = np.array([sqrt(1+4*g*g*val) for val in x])
        Wmax = sqrt(1+4*g*g*xmax)
        low = -2*g*g*np.array(x, float)/(1+W)
        J = 2*g*g
        close(low, (1-W)/2)
        rel = (low[1]-low[0])/(low[2]-low[0])
        close(rel, float(ratio)*(W[0]+W[2])/(W[0]+W[1]), 1.e-9)
        assert float(ratio) <= rel <= float(ratio)*Wmax
        for j in (1, 2, 3):
            slope = (low[j]-low[0])/float((xg-x[j])/2)
            assert J/Wmax <= slope <= J
        print(f'  {g:.4f} {rel:.9f} {(1-1/Wmax)/2:.8f} {1-1/Wmax**2:.8f}')
        for i, xi in enumerate(x):
            h = np.array([[0., g*sqrt(xi)], [g*sqrt(xi), 1.]])
            e, v = np.linalg.eigh(h)
            close(e, [low[i], 1-low[i]])
            close(v[0, :]**2, [(1+1/W[i])/2, (1-1/W[i])/2])
            close(abs(v[1, 0]*v[1, 1]), g*sqrt(xi)/W[i])
            t = 1.2/Wmax
            close(abs(v[1] @ (np.exp(-1j*t*e)*v[0]))**2, launch(xi, g, t))
        for step in range(1, 101):
            t = (pi/2)*step/100/Wmax
            pg, pa, pb = [launch(y, g, t) for y in x[:3]]
            score = (pg-pa)/(pg-pb)
            assert float(ratio)*2/pi < score < float(ratio)*pi/2
    # One common setting for both devices. Demonstrate affine baseline
    # cancellation and two-duration reconstruction, with no phase calibration.
    g, t = .01, 1.
    assert sqrt(1+4*g*g*xmax)*t/2 < pi/4
    read = lambda y, t: .03+.9*launch(y, g, t)
    pg, pa, pb = [read(y, t) for y in x[:3]]
    score = (pg-pa)/(pg-pb)
    def sq(y):
        r = (read(y, 2*t)-read(y, 0))/(4*(read(y, t)-read(y, 0)))
        return asin(sqrt(1-r))**2
    exact = (sq(xg)-sq(xa))/(sq(xg)-sq(xb))
    close(exact, float(ratio), 1.e-10)
    print(f'  click probabilities G,A,B {pg:.9f} {pa:.9f} {pb:.9f}')
    print(f'  one-pulse ratio {score:.7f}, two-duration ratio {exact:.7f}')
    print('  PASS neutral bank sums, strength null, block spectra, 500 pulse settings')


if __name__ == '__main__':
    for d in (4, 3):
        one_edge(d)
        check(d)
