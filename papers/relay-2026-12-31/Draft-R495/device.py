"""Unit-gap reader with truth after the guess. Run with Python 3.11 and NumPy."""
from math import sqrt
import numpy as np

c = 1 / sqrt(5)
p, q = (1-c)/2, (1+c)/2
pairs = ((p, q), (q, p))
signs = (1, -1)
band0, band1 = np.sqrt([[p, 0, q, 0], [0, q, 0, p]])
energy = np.array([e+j for e in (0, 1, sqrt(5), 1+sqrt(5)) for j in (0, 1)])


def check(actual, expected):
    error = np.max(np.abs(actual - expected))
    if not np.isfinite(error) or error > 3e-12:
        raise AssertionError((actual, expected))


def device(s, r, fractions):
    """Both pair settings t = cos(theta) are fixed before seeing the input sign."""
    V = np.zeros((8, 4, 8), complex)  # signal x qubit, flag (y, ell), input
    for i, (P, Q) in enumerate(pairs):
        a, h = sqrt(P*s), sqrt(Q*r)
        A, k, t = a*a + h*h, 4*i, fractions[i]
        for j, y in enumerate(signs):
            m = np.array([1, y*complex(t, sqrt(1-t*t))]) / sqrt(2)
            V[k, 2*j, k] = V[k+3, 2*j+1, k+3] = 1/sqrt(2)
            V[k+1, 2*j, k+1:k+3] = a*m.conj()/sqrt(A)
            V[k+2, 2*j+1, k+1:k+3] = h*m.conj()/sqrt(A)
    V = V.reshape(32, 8)
    check(V.conj().T @ V, np.eye(8))
    check(energy.repeat(4)[:, None] * V, V * energy)
    return V


def turn(ref, fractions):
    s, r = abs(ref)**2  # use both populations to avoid cancellation near s = 1
    check(s+r, 1.)
    V = device(s, r, fractions)
    branches, contrast = [], 0.
    for x in signs:
        msg = (band0 + x*band1)/sqrt(2)
        out = (V @ np.kron(msg, ref)).reshape(2, 2, 2, 2, 2)
        mean = np.zeros((2, 2), complex)
        predicted = np.zeros((2, 2))
        for i, (P, Q) in enumerate(pairs):
            t = fractions[i]
            a2, h2 = P*s, Q*r
            A, b, f = a2+h2, sqrt(P*r), sqrt(Q*s)
            d = 2*c*sqrt(s*r)*t
            diag = a2 + h2*(1-A)/A
            off = 0.
            for j, y in enumerate(signs):
                den = 1+x*y*d
                # Pair and guess read out before using x for the phase correction.
                prob = np.sum(abs(out[i, :, :, j, :])**2)
                check(prob, den/4)
                contrast += x*y*prob/2
                z = b + x*y*f*complex(t, -sqrt(1-t*t))
                phase = z.conjugate()/abs(z) if z else 1
                # R = den - A, evaluated stably at destructive interference.
                R = (b-f)**2 + 2*b*f*(1+x*y*t)
                off += sqrt(A*R)/2
                for e, weight in enumerate((a2, h2)):  # ell = 2e
                    check(out[i, 1-e, :, j, e], 0.)
                    raw = out[i, e, :, j, e]
                    mass = np.vdot(raw, raw).real
                    check(mass, weight*den/(4*A))
                    if weight == 0:
                        check(raw, 0.)
                        continue
                    U = np.diag([1, phase] if e == 0 else [phase, x])
                    check(U.conj().T @ U, np.eye(2))
                    ket = U @ raw / sqrt(mass)
                    rho = np.outer(ket, ket.conj())
                    target = np.array([[A, sqrt(A*R)], [sqrt(A*R), R]])/den
                    check(rho, target if e == 0 else target[::-1, ::-1])
                    mean += mass*rho
                    branches.append((mass/2, ket))
            predicted += np.array([[diag, off], [off, 1-diag]])/2
        check(mean, predicted)
    check(sum(m for m, _ in branches), 1.)
    check(contrast, c*sqrt(s*r)*sum(fractions))
    return branches, contrast


def full(n, s):
    """Scalar recursion for the fixed full-contrast policy."""
    if n == 0:
        return 0.
    d = 2*c*sqrt(s*(1-s))
    return d + sum((1+r*d)*full(n-1, (P*s+Q*(1-s))/(1+r*d))/4
                   for P, Q in pairs for r in signs)


if __name__ == "__main__":
    grid = [*np.linspace(0, 1, 65), p, q, p+1e-9, q-1e-9, 1e-12, 1-1e-12]
    settings = [(0, 0), (1, 1), (0, 1), (1, 0), (.2, .8), (.65, .35)]
    zero = 0
    for s in grid:
        for t in settings:
            leaves, _ = turn(np.sqrt([s, 1-s]), t)
            zero += 16-len(leaves)
    check(zero, 16*len(settings))
    print(len(grid)*len(settings), "devices. Isometry and energy conservation passed.")
    print("Both pairs, signs, guesses and flags. Zero-mass branches checked:", zero)
    print("Probabilities, contrast, conditional and sign-wise mean corrected states passed.")
    print("Full contrast from balanced input, all histories (fixed policy)")
    print("turns  histories  total contrast  expected correct")
    nodes, score = [(1., np.sqrt([.5, .5]))], 0.
    for n in range(1, 4):
        children = []
        for prior, ref in nodes:
            leaves, gain = turn(ref, (1, 1))
            score += prior*gain
            children.extend((prior*m, ket) for m, ket in leaves)
        nodes = children
        check(sum(m for m, _ in nodes), 1.)
        check(score, full(n, .5))
        print(f"{n:5}  {len(nodes):9}  {score:14.9f}  {(n+score)/2:16.9f}")
