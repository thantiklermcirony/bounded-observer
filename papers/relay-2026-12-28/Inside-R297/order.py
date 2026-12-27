"""R297. Equal-energy orders, two independent starts and an outside reader.

Requires NumPy. All state dimensions are finite. No Monte Carlo averages
are used. The stirring check enumerates one exact signed-permutation menu.
"""

from itertools import permutations, product
from math import sqrt

import numpy as np


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-12, rtol=0.)


def control_menu(d):
    for p in permutations(range(d)):
        for signs in product((-1., 1.), repeat=d):
            yield np.eye(d)[:, p] * np.array(signs)[None, :]


def metrics(x, y):
    """x,y are d by k matrices. Compute hit and sharp extremal ratios."""
    k = x.shape[1]
    p, q = x @ x.conj().T, y @ y.conj().T
    a, b = np.trace(p).real, np.trace(q).real
    p, q = p/a, q/b
    s, t = np.linalg.eigvalsh(p), np.linalg.eigvalsh(q)
    r = np.trace(p @ q).real
    low, high = s @ t[::-1], s @ t
    assert low - 2e-12 <= r <= high + 2e-12
    return 2*a*b/(k*k), r, low, high


def observe(first, second, reference=True):
    """Project the full amplitudes on the two exchanged order outcomes.

    Leave the two hidden residual spaces untouched. The four axes
    are reference 1, residual 1, reference 2 and residual 2.
    """
    x, y = first
    u, v = second
    k = x.shape[1]
    forward = np.einsum("di,ej->idje", x, v) / k
    reverse = np.einsum("di,ej->idje", y, u) / k
    if reference:
        reverse = reverse.transpose(2, 1, 0, 3)
    plus = np.linalg.norm(forward + reverse)**2 / 2
    minus = np.linalg.norm(forward - reverse)**2 / 2
    return plus + minus, plus - minus


def witnesses():
    # A single repeated isometry on invariant weight sectors 3,2,1,0.
    # At 3 emit 1 or 2. At 2 or 1 emit the remaining energy.
    eye = np.eye(2, dtype=complex)
    a = eye / sqrt(2)
    check(a.conj().T @ a + a.conj().T @ a, eye)
    for label, turn, mean, r, bare in (
            ("same", eye, 1., .5, 1.),
            ("minus", -eye, -1., .5, 1.),
            ("opposite phases", np.diag([1., -1.]), 0., .5, 0.),
            ("orthogonal", None, 0., 0., 0.)):
        x, y = a, None if turn is None else turn @ a
        if turn is None:
            x = np.vstack([a, np.zeros_like(a)])
            y = np.vstack([np.zeros_like(a), a])
        check(x.conj().T @ x, eye/2)
        check(y.conj().T @ y, eye/2)
        # Logical x,y signs in the output from the mixed input I/2.
        check(2*np.trace(x.conj().T @ y).real / 2, mean)
        hit, value, _, _ = metrics(x, y)
        check([hit, value], [.5, r])
        check(observe((x, y), (x, y)), [.5, .5*r])
        check(observe((x, y), (x, y), False), [.5, .5*bare])
        print(f"{label:17}  d={x.shape[0]}  single={mean: .1f}"
              f"  pair with reference={r:.1f}  without={bare:.1f}")


def isometry(rng, rows, cols):
    z = rng.normal(size=(rows, cols)) + 1j*rng.normal(size=(rows, cols))
    q, r = np.linalg.qr(z)
    phase = np.diag(r)
    q *= phase / abs(phase)
    check(q.conj().T @ q, np.eye(cols))
    return q


def finite_body():
    # 5,4,4,3 levels at weights 3,2,1,0 with a vacuum alternative.
    # One fixed draw supplies a nontrivial example. A two-dimensional
    # code is the first two columns of the initial sector.
    rng = np.random.default_rng(297)
    top = isometry(rng, 5 + 4 + 4, 5)
    left = isometry(rng, 4 + 3, 4)
    right = isometry(rng, 4 + 3, 4)
    x = left[4:] @ top[5:9, :2]
    y = right[4:] @ top[9:, :2]
    hit, r, low, high = metrics(x, y)
    assert 0 < low < r < high < 1
    # Align the two residual spectra in both orders without changing
    # any count probabilities on the input code.
    sx = np.linalg.eigh(x @ x.conj().T)[1]
    sy = np.linalg.eigh(y @ y.conj().T)[1]
    for target, dest in [(high, sx), (low, sx[:, ::-1])]:
        y2 = dest @ sy.conj().T @ y
        check(y2.conj().T @ y2, y.conj().T @ y)
        check(observe((x, y2), (x, y2)), [hit, hit*target])
    print(f"Shrinking body   hit={hit:.7f}  r={r:.7f}"
          f"  sharp interval=[{low:.7f}, {high:.7f}]")

    menu = list(control_menu(3))
    pairs = [(x, u @ y) for u in menu]
    one = np.mean([x.conj().T @ z for _, z in pairs], axis=0)
    check(one, 0.)
    same = np.mean([observe(v, v) for v in pairs], axis=0)
    fresh = np.mean([observe(v, w) for v in pairs for w in pairs], axis=0)
    common = np.mean([observe((u @ x, u @ y), (u @ x, u @ y))
                      for u in menu], axis=0)
    check(same, [hit, hit/3])
    check(fresh, [hit, 0.])
    check(common, [hit, hit*r])
    check(observe((x, y), (x, y), False)[1],
          2*abs(np.trace(x.conj().T @ y))**2 / 4)
    print(f"All {len(menu)} rotations   held for pair={same[1]/hit:.7f}"
          f"  redrawn={abs(fresh[1])/hit:.7f}"
          f"  common to both paths={common[1]/hit:.7f}")


def sectors():
    # A conserved hidden label splits the residual as 1 + 2.
    x = np.sqrt(np.array([.6, .2, .2]))[:, None] / sqrt(2)
    y = np.sqrt(np.array([.4, .3, .3]))[:, None] / sqrt(2)
    values = []
    for sign in (-1., 1.):
        for w in control_menu(2):
            u = np.zeros((3, 3))
            u[0, 0] = sign
            u[1:, 1:] = w
            pair = (x, u @ y)
            hit, score = observe(pair, pair)
            values.append(score / hit)
    check(np.mean(values), .6*.4 + .4*.6/2)
    print("Two unmixed sectors of dimensions 1 and 2   mean=%.7f"
          % np.mean(values))


if __name__ == "__main__":
    witnesses()
    finite_body()
    sectors()
    print("All finite checks passed.")
