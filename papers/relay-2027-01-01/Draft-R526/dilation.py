"""Reproducible finite checks for Dilation.md. Python 3.10+ and NumPy."""
import numpy as np

rng = np.random.default_rng(526)
tol = 2e-10


def check(condition):
    if not condition:
        raise ArithmeticError("dilation check failed")


def adj(a):
    return a.conj().T


def op(a):
    return float(np.linalg.norm(a, ord=2)) if a.size else 0.0


def tr(a):
    return float(np.linalg.svd(a, compute_uv=False).sum())


def close(a, b):
    check(np.allclose(a, b, rtol=0.0, atol=tol))


def normal(m, n):
    return rng.normal(size=(m, n)) + 1j * rng.normal(size=(m, n))


def unitary(n):
    return np.linalg.qr(normal(n, n))[0]


def rank(a):
    return int(np.sum(np.linalg.svd(a, compute_uv=False) > tol))


def align(a, d):
    # Complete both singular-vector bases even if the product has rank zero.
    left, _, right_h = np.linalg.svd(a @ adj(d))
    return left @ right_h


def gram_check(b, c, a, d, u):
    v = np.vstack((b, a))
    w = np.vstack((c, u @ d))
    eye = np.eye(v.shape[1])
    close(adj(v) @ v, eye)
    close(adj(w) @ w, eye)
    close(adj(u) @ u, np.eye(u.shape[0]))
    joint = np.hstack((a, u @ d))
    gram = adj(joint) @ joint
    check(rank(gram) <= a.shape[0])
    t = adj(a) @ u @ d
    cost = 2 * eye - adj(b) @ c - adj(c) @ b - t - adj(t)
    close(adj(v - w) @ (v - w), cost)
    gap = op(v - w)
    close(gap**2, np.linalg.eigvalsh(cost)[-1])
    close(op(np.kron(v - w, np.eye(3))), gap)
    return gap


def exact():
    count = 0
    for n in range(1, 7):
        for f in range(n + 3):
            for r in range(min(n, f) + 1):
                right = unitary(n)
                x = rng.uniform(0.1, 0.95, size=r)
                g = np.pad(x, (0, n-r))
                b = unitary(n) @ np.diag(np.sqrt(1-g)) @ adj(right)
                root = np.diag(np.sqrt(x)) @ adj(right)[:r]
                a = unitary(f)[:, :r] @ root
                d = unitary(f)[:, :r] @ root
                close(rank(a), r)
                close(gram_check(b, b, a, d, align(a, d)), 0)
                count += 1
    print(f"Exact alignments with ranks including zero and full: {count}")


def perturbed():
    count = 0
    for n in range(2, 8):
        for f in range(1, n + 1):
            for scale in (0.0005, 0.02, 0.3, 1.0, 3.0):
                w, z, left = unitary(n), unitary(n), unitary(n)
                rot = z @ np.diag(np.exp(1j * scale * rng.normal(size=n))) @ adj(z)
                g = rng.uniform(0.2, 0.8, size=f)
                h = np.clip(g + scale * rng.uniform(-0.2, 0.2, size=f), 0.05, 0.95)

                def maps(r, vec):
                    b = left @ np.diag(np.sqrt(1-np.pad(r, (0, n-f)))) @ adj(vec)
                    root = np.diag(np.sqrt(r)) @ adj(vec)[:f]
                    return b, unitary(f) @ root, vec[:, :f] @ root

                b, a, ga = maps(g, w)
                c, d, hd = maps(h, rot @ w)
                delta = op(b - c)
                eta = op(adj(a) @ a - adj(d) @ d)
                u = align(a, d)
                p = a @ adj(u @ d)
                close(p, adj(p))
                check(np.linalg.eigvalsh(p)[0] >= -tol)
                small = gram_check(b, c, a, d, u)
                large = gram_check(b, c, ga, hd, np.eye(n))
                check(small**2 <= delta**2 + 2*eta + tol)
                check(large**2 <= delta**2 + eta + tol)
                if delta <= 1:
                    check(eta <= delta * (2-delta) + tol)
                count += 1
    print(f"Complex perturbations, two widths and a three-level reference: {count}")


def sharp():
    print("delta       scalar gap    one level     two levels")
    for delta in (0., 0.0001, 0.01, 0.1, 0.3, 0.7, 1.):
        a = np.sqrt(delta * (2-delta))
        scalar = gram_check(np.eye(1), (1-delta)*np.eye(1),
                            np.zeros((1, 1)), a*np.eye(1), np.eye(1))
        b, c = np.diag([1-delta, 1]), np.diag([1, 1-delta])
        x, y = np.array([[a, 0]]), np.array([[0, a]])
        for phase in np.arange(32) * np.pi/16:
            one = gram_check(b, c, x, y, np.array([[np.exp(1j*phase)]]))
            close(one, np.sqrt(4*delta-delta**2))
        two = gram_check(b, c, np.diag([a, 0]), np.diag([0, a]), np.eye(2))
        close(two, scalar)
        close(two, np.sqrt(2*delta))
        print(f"{delta:<11.4f} {scalar:.9f}   {one:.9f}   {two:.9f}")


def bell():
    # Use a basis with H in the first slot. Each rank-one branch's output
    # vector is encoded as the unit vector of its own labelled output line.
    e = np.eye(4)
    h = e[:1]
    proj = adj(h) @ h
    off = e - proj
    for i, k in [(1, 1), (2, 2), (4, 4), (8, 8), (16, 4)]:
        b = off + np.sqrt(1-(i+k)/20) * proj
        root = np.sqrt((i+k)/20) * h
        split = np.sqrt(np.array([[i], [k]])/(i+k))
        d = np.vstack((np.sqrt(i/20)*h, np.sqrt(k/20)*h))
        close(split @ root, d)
        a = np.vstack((root, np.zeros_like(root)))
        check(rank(d) == 1)
        close(gram_check(b, b, a, d, align(a, d)), 0)
    print("Shared-complement splitters checked: 5")
    count = 0
    for weights in ((8, 2, 2, 8), (8, 2, 2, 8), (9, 1, 1, 9), (1, 9, 9, 1)):
        for idx, j in enumerate(weights):
            if j > 2:
                continue
            b = np.sqrt(j/20)*h
            s = np.sqrt(1-j/20)
            a = np.vstack((off + s*proj, np.zeros((2, 4))))
            d = np.vstack([e[1:]] + [np.sqrt(w/20)*h for k, w in enumerate(weights)
                                    if k != idx])
            check(rank(d) == rank(a) == 4)
            check(sum(rank(row[None, :]) for row in d) == 6)
            close(gram_check(b, b, a, d, align(a, d)), 0)
            count += 1
    print(f"Matched single Bell losses: {count}; residual rank 4, labelled levels 6")
    for j in (1, 2):
        s = np.sqrt(1-j/20)
        c = np.kron(off+s*proj, np.eye(3))
        reflect = np.kron(2*proj-e, np.eye(3))
        signs = []
        for sign in (1, -1):
            psi = (np.eye(12)[0] + sign*np.eye(12)[4])/np.sqrt(2)
            rho = np.outer(psi, psi)
            dephased = (rho+reflect @ rho @ reflect)/2
            signs.append((dephased, c @ rho @ c))
            close(tr(c @ (rho-dephased) @ c), s)
        close(signs[0][0], signs[1][0])
        close(tr(signs[0][1]-signs[1][1]), 2*s)
        for _ in range(64):
            raw = normal(12, 4)
            rho = raw @ adj(raw)
            rho /= np.trace(rho)
            err = c @ ((rho-reflect @ rho @ reflect)/2) @ c
            check(tr(err) <= s+tol)
            close(np.trace(err), 0)
        print(f"j={j} retained-herald worst trace-norm gap {s:.9f}, 64 random states")


if __name__ == "__main__":
    exact()
    perturbed()
    sharp()
    bell()
    print("PASS. Synthetic matrix checks only.")
