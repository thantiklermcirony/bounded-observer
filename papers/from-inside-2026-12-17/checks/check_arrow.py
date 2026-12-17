"""The arrow in one question: does r(2) < r(1)^2 turn up exactly where there is an arrow? Random webs of jumps; and how much of the arrow one question shows."""
import numpy as np
rng = np.random.default_rng(1)
def stay(K):
    v, U = np.linalg.eig(K.T); p = np.real(U[:, np.argmin(abs(v - 1))]); return p / p.sum()
def worst(K, p):
    """Least r(2) - r(1)^2 over all questions: many starts, then downhill."""
    n = len(p); s = np.sqrt(p); M = s[:, None] * K / s[None]; M2 = M @ M; best = 9
    for _ in range(60):
        v = rng.normal(size=n); step = .5
        def val(v): v = v - s * (s @ v); v = v / np.linalg.norm(v); return v @ M2 @ v - (v @ M @ v) ** 2, v
        c, v = val(v)
        for _ in range(300):
            d, q = val(v + step * rng.normal(size=n))
            if d < c: c, v = d, q
            else: step *= .97
        best = min(best, c)
    return best
print("places  arrow?   left over round loops   least r(2) - r(1)^2")
for n in (3, 4, 6):
    for arrow in (False, True):
        for _ in range(3):
            if arrow: K = rng.random((n, n)) + .02
            else: S = rng.random((n, n)) + .02; K = S + S.T
            K = K / K.sum(1, keepdims=True); p = stay(K); F = p[:, None] * K
            print("  %d     %-5s    %.4f                  %+.5f" % (n, arrow, abs(F - F.T).max(), worst(K, p)))
K = np.array([[.1, .8, .1], [.1, .1, .8], [.8, .1, .1]]); p = stay(K); f = np.array([1., 0, 0]) - 1 / 3; r = [(p * f) @ np.linalg.matrix_power(K, t) @ f / ((p * f) @ f) for t in (1, 2)]
print("three places, mostly going round: the question 'is it at the first place?' gives r(1) = %.3f, r(2) = %.3f, r(1)^2 = %.3f" % (r[0], r[1], r[0] ** 2))
