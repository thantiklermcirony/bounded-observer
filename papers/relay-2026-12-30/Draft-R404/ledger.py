"""Ledger.md. Test necessity, then build a different device for the same data.
Python 3, NumPy. All dimensions and matrices here are synthetic.
"""
import numpy as np
from math import sqrt

rng = np.random.default_rng(40408)
I = np.eye
kron = np.kron
tol = 3e-10


def adj(x):
    return x.conj().T


def norm2(x):
    return float(np.vdot(x, x).real)


def close(x, y):
    np.testing.assert_allclose(x, y, atol=tol, rtol=tol)


def rand(n, k):
    return rng.normal(size=(n, k))+1j*rng.normal(size=(n, k))


def basis(d):
    # Normalized Hermitian generators. Hidden index first throughout.
    f = []
    for i in range(1, d):
        z = np.zeros(d)
        z[:i], z[i] = 1., -i
        f.append(np.diag(z)*sqrt(d/(i*(i+1))))
        for j in range(i):
            e = np.outer(I(d)[i], I(d)[j])
            f.extend([sqrt(d/2)*(e+e.T), 1j*sqrt(d/2)*(e-e.T)])
    F = np.array(f)
    m = d*d-1
    close(F.conj().reshape(m,-1) @ F.reshape(m,-1).T/d, I(m))
    return F


def kept(F):
    # Construct using an orthogonal projector, not an assumed attainable interval.
    m, d, _ = F.shape
    tuples = kron(I(m), F.reshape(m,-1)).reshape(m*m,m,d,d)
    complement = np.array([F/sqrt(m)]+[
        (f@F-I(m)[j,:,None,None]*I(d))/sqrt(m-1) for j, f in enumerate(F)])
    flat = complement.reshape(m+1,-1)
    close(flat @ adj(flat)/d, I(m+1))
    # The projected, redundant rows form a Parseval frame.
    T = tuples.reshape(m*m,-1)
    T -= (T@adj(flat)/d)@flat
    T = T.reshape(m*m,m,d,d).transpose(0,2,1,3).reshape(m*m*d,m*d)
    return T/sqrt(m-1/(m-1))


def trace_blocks(M, d):
    return np.trace(M.reshape(-1,d,M.shape[1]//d,d),axis1=1,axis2=3)/d


def setup(d):
    F = basis(d)
    m = len(F)
    O = F.reshape(-1,d)/sqrt(m)
    K = I(d*m)-O@adj(O)
    J = kept(F)
    close(adj(O)@O, I(d))
    close(adj(J)@J, K)
    close(J@O, 0.)
    close(trace_blocks(J,d), 0.)
    close(trace_blocks(K,d), I(m)*(1-1/m))
    return O, K, J


def gram(x, y):
    a = np.stack([x.ravel(), y.ravel()])
    return (a@adj(a)).real


def parts(v, d):
    # Each vector is a matrix with the spectator as column.
    g = np.kron(trace_blocks(v, d).reshape(-1,1), I(d))
    return g, v-g


def fresh(W, psi, d):
    # Independently apply every hidden column to a normalized Bell input.
    H = psi.reshape(-1, d*d)
    M = W @ kron(H,I(d)/sqrt(d))
    return norm2(M), norm2(M)-d*norm2(trace_blocks(M,d))


def stats(W, psi, d):
    g, h = parts(psi,d)
    a, b = norm2(g), norm2(h)
    wg, dg = parts(W@g,d)
    wh, dh = parts(W@h,d)
    P, Q = gram(wg,wh), gram(dg,dh)
    r, p = fresh(W,psi,d)
    R, per = fresh(W,h,d)
    w = max(0., R-per)
    m = d*d-1
    z = (m*R-P[1,1]-Q[1,1])/(m-1)
    close([r,p],[P[0,0]+Q[0,0]+R,Q[0,0]+R-w])
    close([P.sum(),Q.sum()], [norm2(t) for t in parts(W@psi,d)])
    assert np.linalg.eigvalsh(np.diag([a,b])-P-Q).min() > -tol
    assert -tol<=z<=b+tol
    z = min(b,max(0.,z))
    assert abs(m*sqrt(w)-sqrt(Q[1,1])) <= (m-1)*sqrt(z)+2e-7
    return a,b,P,Q,z,w,r,p


def columns(P):
    vals, v = np.linalg.eigh(P)
    return np.diag(np.sqrt(np.maximum(vals,0)))@v.T


def build(d, resources, data, w=None):
    O,K,J = resources
    m = d*d-1
    a,b,P,Q,z,basew,_,_ = data
    if w is None:
        w = basew
    u,v = columns(P).T
    s,t = columns(Q).T
    tv = np.linalg.norm(t)
    l = (m*sqrt(w)-tv)/(m-1) * (t/tv if tv>1e-14 else I(2)[0])
    assert norm2(l) <= z+tol
    resid = sqrt(max(0.,z-norm2(l)))
    col0 = np.vstack([kron(u[:,None],I(d)),kron(s[:,None],O),
                      np.zeros((J.shape[0],d))])
    col1 = np.vstack([kron(v[:,None],adj(O)),
                      kron(t[:,None],O@adj(O))+kron(l[:,None],K),resid*J])
    W = np.hstack([col0/sqrt(a) if a>1e-19 else col0*0,
                   col1/sqrt(b) if b>1e-19 else col1*0])
    psi = np.vstack([sqrt(a/d)*I(d),sqrt(b/d)*O])
    assert np.linalg.eigvalsh(adj(W)@W).max()<=1+tol
    close(W@psi,(col0+col1@O)/sqrt(d))
    actual = stats(W,psi,d)
    for x,y in zip(actual[:6],(a,b,P,Q,z,w)):
        close(x,y)
    close(actual[6],data[6])
    close(actual[7],data[7]+basew-w)
    return actual


def demo():
    for d in (2,3,4,5):
        m = d*d-1
        res = setup(d)
        n = 0
        for trial in range(12 if d<4 else 4):
            h = 1+trial%5
            raw = rand(d*h,d*h)
            W = np.linalg.qr(raw)[0] if trial%2 else raw/np.linalg.norm(raw,2)
            psi = kron(I(h)[:,:1],I(d)/sqrt(d)).astype(complex)
            for step in range(4):
                data = stats(W,psi,d)
                a,b,P,Q,z,w,r,p = data
                lo = (max(0.,sqrt(Q[1,1])-(m-1)*sqrt(z))/m)**2
                hi = ((sqrt(Q[1,1])+(m-1)*sqrt(z))/m)**2
                if trial%2:
                    close(z,b)
                    close(r,1.)
                for ww in (lo,hi,.75*lo+.25*hi,w):
                    build(d,res,data,ww)
                    n += 1
                psi = W@psi
        print(f"d={d}, {n} reconstructed steps, both endpoints and interior checks passed.")
    res = setup(2)
    for i in range(100):
        a,b = rng.random(2)/2
        M = rng.normal(size=(4,2))
        M = M/np.linalg.norm(M,2)@np.diag(np.sqrt([a,b]))
        P,Q = M[:2].T@M[:2], M[2:].T@M[2:]
        z = (0.,rng.random()*b,b,Q[1,1])[i%4]
        R = (P[1,1]+Q[1,1]+2*z)/3
        w = ((sqrt(Q[1,1])+2*sqrt(z))/3)**2
        r,p = P[0,0]+Q[0,0]+R,Q[0,0]+R-w
        data = a,b,P,Q,z,w,r,p
        build(2,res,data)
        build(2,res,data,(max(0.,sqrt(Q[1,1])-2*sqrt(z))/3)**2)
        if i%4==3:
            close(p,Q[0,0]+P[1,1]/3)
    print("100 independent Gram tables, both endpoints realized, including selective losses.")
    print("All tests synthetic. No global fit inferred from sampled cases.")


if __name__ == "__main__":
    demo()
