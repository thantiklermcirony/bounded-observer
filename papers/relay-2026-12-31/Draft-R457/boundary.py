"""Largest-eigenvalue growth for a single boundary pair. Synthetic tests."""
import numpy as np

tol = 3e-10
rng = np.random.default_rng(45703)


def adj(x):
    return x.conj().T


def normal(x):
    return x / np.linalg.norm(x)


def complex_draw(m, n):
    return rng.normal(size=(m, n)) + 1j*rng.normal(size=(m, n))


def trb(x, q):
    a = len(x)//q
    return np.trace(x.reshape(a, q, a, q), axis1=1, axis2=3)


def eigen(x):
    return np.linalg.eigvalsh(x)[-1]


def directional(rho, inside, h, q):
    # h is the boundary h on a,b including identity on the rest of A.
    lam = eigen(trb(rho, q))
    diff = -1j * trb(h @ rho - rho @ h, q) / lam
    v = inside
    return np.vdot(v, diff @ v).real, eigen(diff)


def witness(q):
    eye = np.eye(q)
    v = eye.reshape(-1) / q**.5
    P = np.kron(np.outer(v, v), eye)
    swap = np.eye(q*q).reshape(q,q,q,q).transpose(0,1,3,2).reshape(q*q,q*q)
    S = np.kron(eye, swap)
    W = (1-1j)/q * np.eye(q**3) + 1j*S
    R = q*W @ P @ adj(W)
    assert np.linalg.norm(P@S@P - P/q) < tol
    assert np.linalg.norm(trb(R,q)-np.eye(q*q)) < tol
    assert abs(np.trace(P@S@R)-(1/q+1j*(q-1/q))) < tol
    assert np.linalg.eigvalsh(R)[0] >= -tol
    rho = R/q**2
    slope, right = directional(rho,v,S,q)
    assert abs(slope-2*(q-1/q)) < tol
    assert slope-tol <= right <= 2*np.sqrt(q*q-1)+tol
    if q == 2:
        assert abs(right-3) < tol
    step = 1e-6
    U = np.eye(q**3)*np.cos(step)-1j*S*np.sin(step)
    check = np.log(eigen(trb(U@rho@adj(U),q))*q*q)/step
    assert abs(check-right) < .0002
    print(f"{q:2} {slope:13.8f} {right:15.8f} {2*np.sqrt(q*q-1):15.8f}")


def stress(q, rest, rank):
    # Optimize over all norm-one boundary interactions for each random state.
    xi = normal(complex_draw(rest*q*q, rank))
    rho = xi @ adj(xi)
    eig,V = np.linalg.eigh(trb(rho,q))
    v = V[:,-1]
    R = rho/eig[-1]
    P = np.kron(np.outer(v,v.conj()), np.eye(q))
    C = P@R@P
    assert eigen(R) <= q+tol
    assert abs(np.trace(C)-1) < tol
    assert np.linalg.norm(R@P-C)**2 <= q-1/q+tol
    G = (1j*(P@R-R@P)).reshape(rest,q*q,rest,q*q).trace(axis1=0,axis2=2)
    assert np.linalg.norm(trb(G,q)) < tol
    assert np.linalg.norm(G.reshape(q,q,q,q).trace(axis1=0,axis2=2)) < tol
    e,U = np.linalg.eigh(G)
    h = (U*np.sign(e)) @ adj(U)
    val,_ = directional(rho, v, np.kron(np.eye(rest),h), q)
    assert abs(val-abs(e).sum()) < tol
    assert val <= (3 if q==2 else 2*np.sqrt(q*q-1))+tol
    return val


if __name__ == "__main__":
    print(" q   swap slope      right rate     general cap")
    for q in range(2,7):
        witness(q)
    for q in (2,3,4):
        values = [stress(q,r,k) for r in (1,2,4) for k in (1,2,q*q,3*q*q)
                  for _ in range(20)]
        print(f"q={q} states={len(values)} largest optimized slope={max(values):.6f}")
    print("Single-bond and marginal checks passed.")
