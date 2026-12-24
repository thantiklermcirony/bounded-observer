"""R117. Direct density-matrix and logical-channel checks. Assertions enabled."""
from math import acos

import numpy as np


def norm1(M):
    return np.linalg.svd(M, compute_uv=False).sum()


def factor(rng, d):
    return rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))


def state(rng, d):
    X = factor(rng, d)
    M = X @ X.conj().T
    return M/M.trace()


def port(rho, v, k):
    flags = (np.cos(v*k), -1j*np.sin(v*k))
    return tuple(f[:, None]*rho*f.conj() for f in flags)


def mode(rho, v, omega):
    return np.where((v[:, None]-v) == omega, rho, 0)


def theta(rho, v, s):
    return norm1(np.exp(s*(v[:, None]-v))*rho)


def mode_tests(rng):
    # Repeated gaps, degeneracies and a carrier whose largest occupied
    # coherence gap is smaller than its full width.
    v = np.array([1, 1, 2, 3, 4, 4])
    b = np.array([0, 1, 1, 2])
    total = (v[:, None]+b).ravel()
    for t in range(100):
        k = rng.uniform(.03, np.pi/8)
        rho = state(rng, len(v))
        if t % 2:
            rho = np.where((v[:, None] < 4) == (v < 4), rho, 0)
        tau = state(rng, len(b))
        parts = port(rho, v, k)
        last = 2 if t % 2 else 3
        for w in range(4):
            M = mode(rho, v, w)
            pre = norm1(M)
            post = sum(norm1(mode(P, v, w)) for P in parts)
            assert abs(post-np.cos(k*w)*pre) < 1e-12
        # The extreme frequency is a single tensor product, even though
        # the total energy sectors themselves have many degeneracies.
        ext = mode(np.kron(rho, tau), total, last + 2)
        exact = np.kron(mode(rho, v, last), mode(tau, b, 2))
        assert norm1(ext-exact) < 1e-12
        lost = sum(norm1(mode(np.kron(P, tau), total, last+2)) for P in parts)
        assert abs(lost - norm1(ext)*np.cos(k*last)) < 1e-12
        s = rng.uniform(.3, .8)
        assert abs(theta(np.kron(rho,tau), total,s) -
                   theta(rho,v,s)*theta(tau,b,s)) < 1e-11
        assert sum(theta(P, v, s) for P in parts) <= theta(rho, v, s)+1e-12
        # A large enough weight witnesses a strictly positive deficit.
        assert sum(theta(P, v, 9) for P in parts) < theta(rho,v,9)
    print("100 mixed carrier and clock pairs passed repeated and extreme gap tests.")


def cost_tests(rng):
    v = np.array([1, 1, 1, 3, 3])
    for _ in range(100):
        rho = state(rng, len(v))
        k = rng.uniform(0., np.pi/6)
        no_flag = sum(port(rho, v, k))
        assert abs(.5*norm1(rho-no_flag) -
                   (1-np.cos(2*k))*norm1(rho[3:,:3])) < 1e-12
    print("100 two-energy states attained the product-return lower bound.")


def subsystem(rng):
    # Three copies of a qutrit. Two share a speed. Arbitrary mixed gauge.
    G = np.array([1,1,2])
    v = np.repeat(G,3)
    k = np.pi/4
    gauge = state(rng,3)
    U = np.zeros((9,9), complex)
    for speed in np.unique(v):
        idx = np.where(v == speed)[0]
        U[np.ix_(idx,idx)] = np.linalg.qr(factor(rng,len(idx)))[0]
    assert np.max(abs(v[:,None]*U - U*v)) < 1e-12
    shifted = 0.
    for i,j in np.ndindex(3,3):
        message = np.zeros((3,3),complex)
        message[i,j] = 1.
        for stationary in (True, False):
            a = np.where(G[:,None] == G, gauge, 0) if stationary else gauge
            x = U @ np.kron(a,message) @ U.conj().T
            y = sum(port(x, v, k))
            z = U.conj().T @ y @ U
            rec = np.trace(z.reshape(3,3,3,3),axis1=0,axis2=2)
            assert norm1(rec-message) < 1e-12
            if stationary:
                assert norm1(y-x) < 1e-12
            else:
                shifted = max(shifted,norm1(y-x))
    assert shifted > 1e-4
    print("All nine matrix units recovered for both qutrit encodings.")
    print("Only the stationary gauge was returned by discarding the flag.")


def unrestricted():
    v = np.arange(1,4)
    W = np.array([[0,1/np.sqrt(2)], [1,0], [0,1/np.sqrt(2)]])
    for f in (np.cos(np.pi*v/8), np.sin(np.pi*v/8)):
        M = f[:,None]*W
        assert np.linalg.norm(M.T @ M - np.eye(2)/2) < 1e-12
    assert np.linalg.matrix_rank(W[1:2].T @ W[1:2]) == 1
    print("Three speeds pass ordinary compression but fail the sector test.")
    # The alias example exactly restores a logical system that itself evolves.
    v = np.array([1,3])
    Z = np.diag([1,-1])
    for i,j in np.ndindex(2,2):
        X = np.zeros((2,2))
        X[i,j] = 1.
        a,b = port(X, v, np.pi/4)
        assert norm1(Z @ a @ Z + b-X) < 1e-12
    print("A repeated port probability allowed both logical energies.")


def correlated():
    # Adapted from Ding, Hu and Fan, arXiv:2007.06247, Eqs. (3)-(9).
    # System and first reference qubit have the same energy difference.
    I = np.eye(2)
    X = np.array([[0,1],[1,0]])
    Z = np.diag([1,-1])
    H = np.diag([1,2])
    H2 = np.kron(H,I)+np.kron(I,H)
    tau = (I+np.sqrt(3)*X/4+5*Z/8)/2
    rho = (I+33*X/64)/2
    v = np.array([1,2])
    k = acos(32/33)
    assert 0 < k < np.pi/4
    attenuated = sum(port(rho,v,k))
    assert norm1(attenuated-(I+X/2)/2) < 1e-12
    w = np.array([0,-np.sqrt(3)/2, .5,0])
    Ks = (np.eye(4)-np.outer(w,w), np.outer([1.,0,0,0],w))
    out = np.zeros((8,8),complex)
    ref = np.zeros((4,4))
    for label in range(2):
        flag = np.diag([1-label,label])
        local = X if label else I
        V = np.kron(local,local)
        target = local @ tau @ local
        ref += np.kron(target,flag)/2
        operators = [V @ K @ V for K in Ks]
        assert norm1(sum(K.T @ K for K in operators)-np.eye(4)) < 1e-12
        for K,delta in zip(operators,(0,2*label-1)):
            assert norm1(H2 @ K - K @ H2 - delta*K) < 1e-12
        result = sum(K @ np.kron(attenuated,target) @ K.T for K in operators)
        tr0 = np.trace(result.reshape(2,2,2,2),axis1=0,axis2=2)
        tr1 = np.trace(result.reshape(2,2,2,2),axis1=1,axis2=3)
        assert norm1(tr0-target) < 1e-12
        assert norm1(tr1-rho-(-1)**label*Z/8) < 1e-12
        out += np.kron(result,flag)/2
    assert norm1(np.trace(out.reshape(2,4,2,4),axis1=0,axis2=2)-ref) < 1e-12
    assert norm1(np.trace(out.reshape(2,4,2,4),axis1=1,axis2=3)-rho) < 1e-12
    witness = np.trace(np.kron(Z,np.kron(I,Z)) @ out).real
    distance = .5*norm1(out-np.kron(rho,ref))
    assert abs(witness-.25) < 1e-12 and distance >= .125 - 1e-12
    print(f"Exact-marginal example. Joint trace distance {distance:.9f},"
          f" correlation witness {witness:.6f}.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions")
    rng = np.random.default_rng(11766)
    mode_tests(rng)
    cost_tests(rng)
    subsystem(rng)
    unrestricted()
    correlated()
