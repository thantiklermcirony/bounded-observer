"""Numerical checks for Rival.md. Python 3.11 and NumPy, stdout only."""
import numpy as np
if not __debug__:
    raise RuntimeError("Enable assertions.")


I = np.eye(2, dtype=complex)
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
Z = np.array([0., 0., 1.])
singlet = np.array([0., 1., -1., 0.])/np.sqrt(2)
singlet_pair = np.kron(singlet, singlet).reshape(2, 2, 2, 2).transpose(0, 2, 1, 3).ravel()


def close(x, y):
    np.testing.assert_allclose(x, y, atol=1e-11, rtol=1e-11)


def unit(x):
    return x/np.linalg.norm(x)


def pauli(x):
    return np.einsum("a,aij->ij", x, S)


def rho(x):
    return (I+pauli(x))/2


def circle(t):
    return np.array([np.cos(t), np.sin(t), 0.])


def apply_joint(L, d, rot):
    # (T after input rotation) tensor identity applied to the maximally entangled pair.
    def act(A):
        tr = np.trace(A)
        xyz = np.einsum("aij,ji->a", S, A)
        return (tr*I+pauli(d*tr+L@rot@xyz))/2

    basis = np.eye(4).reshape(4, 2, 2)
    return sum(np.kron(act(E), E) for E in basis)/2


def check(L, d, p, q, r):
    P, Q = unit(p), unit(q)
    U, V = unit(P+Q), unit(P-Q)
    W = unit(np.cross(U, V))
    flip = 2*np.outer(W, W)-np.eye(3)
    A, B = [apply_joint(L, d, R) for R in [np.eye(3), flip]]
    close(np.trace(A.reshape(2, 2, 2, 2), axis1=0, axis2=2), I/2)
    close(np.trace(B.reshape(2, 2, 2, 2), axis1=1, axis2=3), rho(d))
    # Remote rank-one effects test steering. Their transposes prepare the named directions.
    for x in (U, V, W, -U, -V, -W, unit(U+V+W)):
        for shared, R in [(A, np.eye(3)), (B, flip)]:
            local = np.einsum("ijkl,lj->ik", shared.reshape(2, 2, 2, 2), rho(x).T)
            close(local, rho(d+L@R@x)/2)
            assert np.linalg.eigvalsh(local).min() >= -1e-12
    both = np.real(singlet_pair@np.kron(A, B)@singlet_pair)
    H = (1-d@d)*np.eye(3)-L.T@L
    close(16*both, U@H@U+V@H@V-W@H@W)
    close(4*both, 1-(1+d@d)/2-0.5+np.trace(A@B))
    h = np.sqrt(max(0., np.linalg.norm(p+q+r)**2+sum(1-x@x for x in [p, q, r])))
    miss = np.linalg.norm(d+L@r-p)/2
    if both >= -1e-11:
        assert miss <= 64*h+1e-9
    return both, np.trace(A@B).real, miss


def rival(theta):
    alpha = 2*np.pi/3
    p, q, r = circle(-alpha-theta), circle(0.), circle(alpha-theta)
    X, Y = (p+q)/2, (p-q)/2
    A, B = (q+r)/2, (q-r)/2
    a, b, c, d0 = map(np.linalg.norm, (X, Y, A, B))
    s = d0/b
    t = s*s*a/c
    v = s*np.sqrt(np.sqrt(3)*np.sin(theta)/(1-np.cos(alpha+theta)))/c
    L = np.outer(t*unit(A)+v*Z, unit(X))+s*np.outer(unit(B), unit(Y))
    d = (c-t*a)*unit(A)-v*a*Z
    close(L.T@L, np.diag([s*s, s*s, 0.]))
    close(L.T@d, np.zeros(3))
    close(d@d, 1-s*s)
    close(L@p+d, q)
    close(L@q+d, r)
    both, paired, miss = check(L, d, p, q, r)
    close(both, -s*s/16)
    close(paired, (2-3*s*s)/4)
    # Averaging the ordinary and reflected reference conventions erases one column.
    pooled = [apply_joint(L, d, flag*np.outer(unit(X), unit(X))) for flag in (1, -1)]
    assert min(np.linalg.eigvalsh(A).min() for A in pooled) > -1e-12
    close(singlet_pair@np.kron(*pooled)@singlet_pair, 0.)
    h = 2*np.sin(theta/2)
    delta = h*h/8
    close(delta, np.trace(rho(p)@rho(q)@rho(r)).real+1/8)
    close(h, np.linalg.norm(p+q+r))
    print(f"{theta:.0e}   {delta:.6e}   {miss:.7f}   {miss/delta**0.25:.6f}   "
          f"{miss/np.sqrt(delta):.4f}   {both:.7f}   {paired:.7f}")


if __name__ == "__main__":
    print("Rival. Negative entries diagnose an incompatible extension, never frequencies.")
    print("theta   delta          distance    over d^1/4  over d^1/2   two-minus   overlap")
    for k in (1, 2, 3, 4, 5, 6):
        rival(10.**-k)
    # Qubit rotations and reflections can both have H=0.
    a = 2*np.pi/3
    rot = np.column_stack([circle(a), circle(a+np.pi/2), Z])
    for L in (rot, rot@np.diag([1, 1, -1])):
        both, _, miss = check(L, np.zeros(3), circle(0.), circle(a), circle(2*a))
        close((both, miss), (0., 0.))
    print("Rotation and reflection controls pass the one scalar check.")
