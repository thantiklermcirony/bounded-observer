"""R201. Synthetic angular spectra and opposite-charge control, with no fitted mass shell."""
import numpy as np

rng = np.random.default_rng(201)
ex, ey, ez = np.eye(3)
angle = 2 * np.pi * np.arange(9) / 9
phase = np.exp(-4j * angle)


def circles(e, f, g):
    return np.array([np.outer(np.cos(angle), u) + np.outer(np.sin(angle), v)
                     for u, v in [(e, g), (f, g), (e, f)]])


def project(n, w):
    return w - n * np.sum(n * w, axis=-1, keepdims=True)


def current(n, w):
    return project(n, w) / (1 - n @ w)[..., None]


def sq(w):
    return np.sum(w*w, axis=-1)


def infer(I):
    a, b, z = (2/9) * (I @ phase)
    return -4 * (a.real + b.real) + z.real - abs(z)


def boost(w, v):
    gamma = (1 - v @ v)**(-0.5)
    return (w + (gamma**2/(1+gamma) * (v @ w) - gamma) * v) / (gamma * (1-v @ w))


# Arbitrary tilt relative to principal axes, arbitrary nuisance vector.
for _ in range(512):
    frame = np.linalg.qr(rng.normal(size=(3, 3)))[0]
    n = circles(*frame)
    U = rng.normal(size=(2, 2)) @ frame[:2]
    A = np.outer(U[0], U[0]) - np.outer(U[1], U[1])
    nuisance = 5 * rng.normal(size=3)
    I = sq(project(n, nuisance + 2*n @ A))
    value = np.trace(A)**2
    assert abs(infer(I) - value) < 1e-10
    noisy = I + rng.uniform(-0.01, 0.01, I.shape)
    assert abs(infer(noisy) - value) <= 20 * 0.01
print("512 arbitrary planes and nuisance vectors. Exact inversion and bounded errors passed.")

# Full-profile alternative. Count the independent spherical polynomial samples.
grid = []
for z in np.linspace(-0.8, 0.8, 5):
    for phi in angle:
        r = np.sqrt(1-z*z)
        grid.append([r*np.cos(phi), r*np.sin(phi), z])
from itertools import product
powers = [p for p in product(range(5), repeat=3) if sum(p) <= 4]
design = np.prod(np.array(grid)[:, None, :]**np.array(powers), axis=2)
assert np.linalg.matrix_rank(design) == 25
print("Unknown plane. 45 fixed samples span all 25 spherical coefficients through degree 4.")

n = circles(ex, ey, ez)
for a, b in [(1, 1), (np.sqrt(3/7), 2*np.sqrt(3/7))]:
    A = np.diag([a, -b, 0])
    total = (3*(a*a+b*b) - (a-b)**2)
    obs = infer(sq(project(n, 2*n @ A)))
    assert abs(total - 6) < 1e-12 and abs(obs - (a-b)**2) < 1e-12
    print(f"Integrated coefficient / (16 pi/15) = {total:.6f}. Squared gap = {abs(obs):.6f}.")

# E=|p|^2/2 in the lab, each split has excess d. Rebin lab directions
# into the comoving chart with inverse aberration and the area Jacobian.
v = 0.6 * ex
gamma = (1-v @ v)**(-0.5)
target = (gamma**4 - gamma**2)**2
lab = np.array([boost(u, -v) for u in n.reshape(-1, 3)]).reshape(n.shape)
jac = (gamma*(1+n @ v))**-2
print(f"Moving quadratic branch. Target = {target:.8f}.")
print("delta      inferred squared gap     absolute error")
for d in [0.01, 0.0025, 0.000625, 0.00015625, 0.0000390625, 0.000009765625]:
    w = [v + np.sqrt(d)*u for u in (ex, -ex, ey, -ey)]

    def flux(dirs, velocities):
        a, b, c, e = [current(dirs, t) for t in velocities]
        return sq(a+b-c-e)

    lab_to_center = flux(lab, w) * jac / d**2
    direct = flux(n, [boost(t, v) for t in w]) / d**2
    assert np.max(abs(lab_to_center - direct)) < 2e-9
    obs = infer(lab_to_center)
    print(f"{d:.8f}         {obs:.8f}          {abs(obs-target):.8f}")
assert abs(obs-target) < 0.002

# Opposite charges. Check the four-exponent subtraction per angular ray.
d = 0.012
rays = rng.normal(size=(300, 3))
rays /= np.linalg.norm(rays, axis=1)[:, None]
for _ in range(100):
    dirs = rng.normal(size=(3, 3))
    dirs /= np.linalg.norm(dirs, axis=1)[:, None]
    X, Y, Z = [current(rays, v+np.sqrt(d)*u) - current(rays, v-np.sqrt(d)*u)
               for u in dirs]
    signal = (sq(X-Z)+sq(X+Z)-sq(Y-Z)-sq(Y+Z))/2
    assert np.max(abs(signal - sq(X) + sq(Y))) < 1e-12
print("Opposite charges. 30000 pointwise comparisons passed.")
