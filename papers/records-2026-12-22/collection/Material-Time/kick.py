"""Direct ordered oscillator evolution for Kick.md. Python 3 and NumPy."""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

from math import atan, atan2, cosh, exp, log, sqrt, tanh

import numpy as np


# Chronological integrated coefficients of Q^2, -1/2, X, and Y.
PULSES = ((.18, .25, .9, 0.), (.27, .25, 0., 1.2),
          (.31, .25, -.5, 0.), (.24, .25, 0., -.9))
SQUEEZES = (0., log(2))
U, V = np.asarray(PULSES).sum(axis=0)[2:]
AREA = sum(old[2]*new[3]-old[3]*new[2]
           for i, new in enumerate(PULSES) for old in PULSES[:i])/2
assert np.allclose(np.sum(PULSES, axis=0), [1., 1., .4, .3])
assert abs(AREA-.66) < 1e-14


def propagator(generator):
    """Apply the matrix exponential to all input columns."""
    vals, vecs = np.linalg.eigh(generator)

    def apply(strength, inputs):
        return vecs @ (np.exp(-1j*strength*vals)[:, None]*(vecs.conj().T @ inputs))

    return apply


def squeezed_column(n, squeeze):
    """Project an infinite squeezed vacuum, then normalize at this cutoff."""
    phase = np.exp(2j*atan2(V, U))
    col = np.zeros(n, complex)
    col[0] = 1/sqrt(cosh(squeeze))
    for i in range(2, n, 2):
        col[i] = -phase*tanh(squeeze)*sqrt((i-1)/i)*col[i-2]
    return col/np.linalg.norm(col)


def inner(x, y):
    return np.sum(x.conj()*y, axis=0)


def prediction(theta):
    w = 1-1j*theta
    signal = np.exp(-.5j*theta)*np.array(
        [w**(-.5), w**(-1.5), (3*w**(-2.5)-2*w**(-1.5)+w**(-.5))/2])
    noise = np.array([(U*U+V*V)*exp(-2*r)/2 for r in SQUEEZES])
    vis = np.exp(-theta**2*noise/2)
    contrast = 3*theta**2/(8*(1+theta**2)**1.25)*vis
    return signal[:, None]*vis, vis, contrast


def run(n, theta, verbose=False):
    gen = np.diag(np.sqrt(np.arange(1, n)), 1)
    Q, P = (gen+gen.T)/sqrt(2), 1j*(gen.T-gen)/sqrt(2)
    Q2 = Q @ Q
    Q2[-1, -1] += n/2  # Compress Q^2 itself, including the edge contribution.
    K = (Q@P+P@Q)/2
    signal_in = np.eye(n, 3, dtype=complex)
    clock_in = np.column_stack([squeezed_column(n, r) for r in SQUEEZES])
    pulses = [(propagator(a*Q2-w*np.eye(n)/2), propagator(u*Q+v*P))
              for a, w, u, v in PULSES]
    integrated = propagator(U*Q+V*P)
    expected, vis, target = prediction(theta)
    phi = 2.5*atan(theta)-theta/2
    errors = np.zeros(6)
    for order in (1, -1):
        signal, clock = {}, {}
        phase = order*AREA*(theta/2)**2
        phase_meas, shifts, shear = [], [], []
        for sign in (1, -1):
            strength = sign*theta/2
            s, c = signal_in.copy(), clock_in.copy()
            for signal_kick, clock_kick in pulses[::order]:
                s = signal_kick(strength, s)
                c = clock_kick(strength, c)
            signal[sign], clock[sign] = s, c
            assert np.max(abs(inner(s, s)-1)) < 1e-11
            assert np.max(abs(inner(c, c)-1)) < 1e-11
            # Compare against a single exponential only AFTER ordered evolution.
            ref = integrated(strength, clock_in)
            phase_meas.append(np.angle(inner(ref, c)[0]))
            defect = np.linalg.norm(c-np.exp(1j*phase)*ref, axis=0)
            xp = np.array([inner(c, Q@c), inner(c, P@c)]).real
            shifts.append(xp[:, 0])
            sym = inner(s, K@s).real
            shear.append(sym[1])
            branch_err = [defect.max(),
                          np.max(abs(xp-strength*np.array([[V], [-U]]))),
                          np.max(abs(sym+sign*theta*(np.arange(3)+.5)))]
            errors[:3] = np.maximum(errors[:3], branch_err)
        cv = inner(clock[1], clock[-1])
        overlap = inner(signal[1], signal[-1])[:, None]*cv
        clicks = (1+np.real(np.exp(-1j*phi)*overlap))/2
        contrast = clicks[1]-(clicks[0]+clicks[2])/2
        errors[3:] = np.maximum(errors[3:], [np.max(abs(cv-vis)),
                                              np.max(abs(overlap-expected)),
                                              np.max(abs(contrast-target))])
        if verbose:
            print(f"  order {order:+d}, vacuum phases (+,-) {phase_meas[0]:+.9f}"
                  f" {phase_meas[1]:+.9f}  predicted {phase:+.9f}")
            print("    clock (X,Y) shifts (+,-)", np.round(shifts, 9).tolist())
            print("    signal symmetrized QP, n=1 (+,-)", np.round(shear, 9).tolist())
            for name, iv, vv, ic, cc in zip(("vacuum", "squeezed"), cv, vis,
                                             contrast, target):
                print(f"    {name:9s} visibility {iv.real:.10f} vs {vv:.10f},"
                      f" C {ic:.10f} vs {cc:.10f}")
    return errors


def main():
    print("Absolute errors, maximum over order, input states and applicable branches")
    for theta in (2., 1.3):
        print(f"Pulse area theta = {theta}")
        print(" levels    branch norm    clock shift    signal QP     visibility"
              "       overlap       contrast")
        for n in (8, 16, 32, 48, 64, 96, 128, 160):
            err = run(n, theta)
            print(f"{n:7d}  "+" ".join(f"{e:13.4e}" for e in err))
        print("At 160 levels. Each visibility and C is computed vs predicted.")
        err = run(160, theta, True)
        assert np.max(err) < 1e-8
    print("All final comparisons passed.")


if __name__ == "__main__":
    main()
