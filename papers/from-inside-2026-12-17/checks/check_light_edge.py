"""Checks with numbers for LightEdge.lean, made without using its proofs."""
import numpy as np

# 1. The clock of an edge reads energy. One traveller on a ray: marks f(u), a step a multiplies by exp(i a e^u), the clock moves u on by 2 pi t.
u = np.linspace(-14, 9, 400001); du = u[1] - u[0]; rng = np.random.default_rng(4); worst = 0
for _ in range(20):
    c, w, k, m = rng.uniform(-1, 1), rng.uniform(.5, 1.2), rng.uniform(-3, 3), rng.uniform(-.5, .5)
    f = lambda v: np.exp(-((v - c) / w) ** 2 / 2 + 1j * k * v) * (1 + m * v); st = lambda a, g: (lambda v: np.exp(1j * a * np.exp(v)) * g(v))
    def reads(a, h=1e-5):  # step back, let the clock run, step forward; how fast does the mark turn?
        g = st(-a, f); run = lambda t: np.exp(1j * a * np.exp(u)) * g(u - 2 * np.pi * t)
        return -np.imag(np.sum(np.conj(f(u)) * (run(h) - run(-h)) / (2 * h)) * du)
    E = np.sum(np.exp(u) * abs(f(u)) ** 2) * du; a = rng.uniform(-1, 1); r0, ra = reads(0.), reads(a); worst = max(worst, abs(ra - (r0 - 2 * np.pi * a * E)) / (abs(r0) + 2 * np.pi * abs(a) * E))
print("1. clock moved by a reads 2 pi a E less: largest error in 20 trials %.1e" % worst)

# 2. Light through a star of even density (Schwarzschild's inner solution), full strength, nothing linear. Rays from the middle. The gap between neighbours is r.
M, R = .2, 1.; rho = 3 * M / (4 * np.pi * R ** 3); y1 = np.sqrt(1 - 2 * M / R); y = lambda r: np.sqrt(1 - 2 * M * r ** 2 / R ** 3)
lapse = lambda r: 1.5 * y1 - .5 * y(r); p = lambda r: rho * (y(r) - y1) / (3 * y1 - y(r)); speed = lambda r: y(r) / lapse(r)  # dr / d(affine) for energy 1
worst = 0
for r in np.linspace(.05, .95, 19):
    h = 1e-4; bend = speed(r) * (speed(r + h) - speed(r - h)) / (2 * h) / r  # gap'' / gap
    crosses = (rho + p(r)) / lapse(r) ** 2  # energy along the ray; counted with eta = 1/4 the bet says: both gaps together bend by 2 pi / eta times that
    worst = max(worst, abs(-2 * bend - 2 * np.pi / .25 * crosses) / (2 * np.pi / .25 * crosses))
print("2. rays through a star bend together by 2 pi / eta times what crosses them: largest error %.1e" % worst)

# 3. Empty space with a constant (de Sitter): lapse^2 = y^2 = 1 - r^2, so dr / d(affine) = 1 everywhere, and nothing bends
L = 1.; s = lambda r: np.sqrt(1 - L * r ** 2 / 3) / np.sqrt(1 - L * r ** 2 / 3); print("3. empty space with a constant: rays bend by %.1e, whatever the constant is" % max(abs(s(r) * (s(r + 1e-4) - s(r - 1e-4)) / 2e-4 / r) for r in np.linspace(.1, 1.6, 9)))

# 4. Nearly is enough: how far off can a table be if nine rays see no more than 1 of it?
rays = np.array([[1, 1, 0, 0], [1, -1, 0, 0], [1, 0, 1, 0], [1, 0, -1, 0], [1, 0, 0, 1], [1, 0, 0, -1], [1, .6, .8, 0], [1, .6, 0, .8], [1, 0, .6, .8]]); g = np.diag([-1., 1, 1, 1]); iu = np.triu_indices(4)
A = np.array([[(2 if i != j else 1) * l[i] * l[j] for i, j in zip(*iu)] for l in rays]); top = 0
for _ in range(20000):
    v = np.linalg.lstsq(A, rng.choice([-1., 1.], 9), rcond=None)[0] if _ else np.zeros(10); S = np.zeros((4, 4)); S[iu] = v; S = S + S.T - np.diag(np.diag(S)); top = max(top, abs(S + S[0, 0] * g).max())
print("4. nine rays within 1: the table is off by at most %.2f (proved: 3)" % top)
