"""R352. Float64 diagnostics for Margin.md. Run python -B stress.py (NumPy)."""
import sys
sys.dont_write_bytecode = True
from itertools import product as strings
from math import sqrt
import numpy as np
import gate
import margin

if not __debug__:
    raise RuntimeError("Assertions required.")

TOL = 2e-11
TESTS = {}
for i, w, p in margin.script():
    assert margin.ideal(i, w) == (2*p, 0)
    assert TESTS.setdefault((i, w), p) == p
    assert abs(abs(gate.product(gate.R, w)[i-1, i-1])**2-p) < TOL
L = max(len(w) for _, w in TESTS)
assert len(TESTS) == 110 and L == 24
assert sum(p != 0.5 for p in TESTS.values()) == 86

def monitor(gates, launches):
    a, b = launches[:2]
    d = len(a)
    assert abs(np.vdot(a, b)) < TOL
    assert abs(np.linalg.norm(a)-1)+abs(np.linalg.norm(b)-1) < TOL
    for G in gates:
        assert np.linalg.norm(G.conj().T@G - np.eye(d)) < TOL
    extreme, half, error = 0, 1, 0
    for (i, w), target in TESTS.items():
        seed = launches[i-1]
        p = abs(np.vdot(seed, gate.product(gates, w)@seed))**2
        error = max(error, abs(p-target))
        if target == 0.5:
            half = min(half, p)
        else:
            extreme = max(extreme, abs(target-p))
    cross = abs(np.vdot(b, gate.product(gates, '11')@a))**2
    return extreme, half, cross, error

def lower(d, eps):
    _, _, _, four, general = margin.bound(eps)
    return four if d == 4 else general

def perturb():
    # Each gate has its own fixed premultiplier exp(i*t*K). One physical
    # implementation is shared by the two seeds throughout each experiment.
    rng = np.random.default_rng(35219)
    def kick(d, t):
        A = rng.standard_normal((d, d))+1j*rng.standard_normal((d, d))
        lam, V = np.linalg.eigh(A+A.conj().T)
        phases = np.exp(1j*t*lam/np.max(abs(lam)))
        return (V*phases)@V.conj().T
    print("Shared complex unitary perturbations. Twelve realizations per row.")
    print("d     t       max extreme    min half      max cross loss   certified floor")
    for d in (4, 5, 6, 7):
        for t in (2e-5, 1e-4):
            eps = (L*t)**2
            best = lower(d, eps)
            worst, half, loss = 0, 1, 0
            for _ in range(12):
                ideal, seeds = gate.implementation(d, mixed=False)
                gates = [kick(d, t)@G for G in ideal]
                assert max(np.linalg.norm(U-V, 2) for U, V in zip(gates, ideal)) <= t+TOL
                a, b, cross, _ = monitor(gates, seeds)
                # Telescoping: state deviation <= L*t, so ideal extremes
                # err by <= (L*t)^2, and a general probability by <= L*t.
                assert a <= eps+TOL and b >= 0.5-L*t-TOL and b >= 0.47
                assert cross >= best-TOL
                worst, half, loss = max(worst, a), min(half, b), max(loss, 1-cross)
            print(f"{d}  {t:7.0e}   {worst:11.3e}    {half:.7f}    {loss:12.3e}      {best:.8f}")
    gates, seeds = gate.implementation(8, mixed=False)
    _, _, cross, err = monitor(gates, seeds)
    assert err < TOL and cross < TOL
    print("Dimension 8, separate copy labels: private error and cross below 2e-11.")

def complex_launch():
    # Only the two launch rays of Margin.md are used. They remain orthogonal.
    # With all four orthogonal seeds instead, also rotate e3 in the 2,3 block.
    theta = (1e-8, 1e-7, 1e-6, 0.001, 0.1, 0.5)
    def second(t):
        return sqrt(1-t)*gate.E[1]+1j*sqrt(t)*gate.E[2]
    print("Real gates. Second launch = sqrt(1-theta)e2 + i sqrt(theta)e3.")
    print("theta       max schedule error    cross loss")
    for t in theta:
        seeds = (gate.E[0], second(t))
        a, b, cross, err = monitor(gate.R, seeds)
        assert abs(cross-(1-t)) < TOL
        assert abs(err-4*t*(1-t)) < TOL and err <= 5*t+TOL
        if t <= 1e-6:
            assert a <= 5*t+TOL and b >= .47 and cross >= lower(4, 5*t)-TOL
        print(f"{t:8.1e}    {err:15.8g}    {1-cross:10.3e}")
    # For an arbitrary real word M the probability change is
    # t(d^2-a^2)+t(1-t)((b-c)^2-(d-a)^2) on its 2,3 block [[a,b],[c,d]].
    # Check the identity as well as the bounds on a finite word sample.
    Q = np.stack([second(t) for t in theta])
    ts = np.array(theta)
    count = 0
    for k in range(9):
        for word in strings('123', repeat=k):
            M = gate.product(gate.R, word)
            assert not M.imag.any()
            (a, b), (c, d) = M.real[1:3, 1:3]
            p = abs(np.sum((Q@M.T)*Q.conj(), axis=1))**2
            delta = ts*(d*d-a*a)+ts*(1-ts)*((b-c)**2-(d-a)**2)
            assert np.max(abs(p-a*a-delta)) < TOL
            assert np.all(abs(delta) <= 5*ts+TOL)
            assert np.all(abs(delta) <= 4*ts*(1-ts)+TOL)
            count += 1
    print(f"All {count} real words through length 8 checked at {len(ts)} launch angles.")
    print("Finite floating-point checks only.")

if __name__ == '__main__':
    perturb()
    complex_launch()
