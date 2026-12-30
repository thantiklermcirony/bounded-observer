"""Noncommuting short-table forecasts. No inversion on hidden coordinates."""
import numpy as np
from numpy.linalg import norm

rng = np.random.default_rng(413)


def adj(a):
    return a.conj().T


def noise(n):
    return rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))


def letters(n):
    z = [np.linalg.qr(noise(n))[0] for _ in range(2)]
    return z+[adj(a) for a in z]


def block(A, B, perturb):
    out = []
    for a,b in zip(A[:2], B[:2]):
        z = np.zeros((len(a), len(b)), dtype=complex)
        M = np.block([[a,z],[adj(z),b]])
        N = noise(len(M))
        Q = np.eye(len(M)) + perturb*N/norm(N)
        M = Q @ M
        out.append(M/np.linalg.norm(M,2))
    return out+[adj(a) for a in out]


def data(A, v):
    B = np.column_stack([v, A[0]@v])
    D = np.column_stack([B]+[a@B for a in A])
    return B, adj(D)@D


def test(A, T, path):
    L = len(path)
    v = np.eye(2,dtype=complex)[:,0]
    u = np.eye(len(T[0]),dtype=complex)[:,0]
    B,F = data(A,v)
    _,G = data(T,u)
    eps = abs(G-F).max()
    p = len(B)
    lam = np.linalg.eigvalsh(F[:p,:p]).min()
    P = [v]
    Q = [v]
    for i in path:
        P.append(A[i]@P[-1])
    for i in path[::-1]:
        Q.append(adj(A[i])@Q[-1])
    a = np.vdot(v,P[-1])
    x,y = (np.linalg.solve(B,np.array(seq).T).T for seq in [P,Q[::-1]])
    k = max(1.,abs(x).sum(axis=1).max(),abs(y).sum(axis=1).max())

    # From here to the prediction and its certificate, only use short G.
    def col(z,i=-1):
        w = np.zeros(len(G),dtype=complex)
        w[(i+1)*p:(i+2)*p] = z
        return w
    def ip(l,r):
        return np.vdot(l,G@r)
    def upper(w,e=0):
        return np.sqrt(max(0, ip(w,w).real + e*norm(w,1)**2))
    R, S = [], []
    prediction, cost = 0j, 0.
    for j,i in enumerate(path):
        f = col(x[j],i)
        g = col(y[j+1], (i+2)%4)
        R.append(f-col(x[j+1]))
        S.append(g-col(y[j]))
        prediction += ip(col(y[j+1]),f)
        cost += norm(y[j+1],1)*norm(x[j],1)
        if j:
            prediction -= ip(col(y[j]),col(x[j]))
            cost += norm(y[j],1)*norm(x[j],1)
    def budget(e=0):
        prev = 0.
        error = 0.
        for r,s in zip(R,S):
            error += prev*upper(s,e)
            prev += upper(r,e)
        return error + e*cost
    delta = budget()

    # Compare against the withheld product now.
    X = u
    for i in path:
        X = T[i]@X
    ans = np.vdot(u,X)
    assert abs(ans-prediction) <= delta+1e-10
    assert abs(ans-a) <= (2*L**2-1)*k*k*eps+1e-10
    if len(u)==p and lam>p*eps:
        d = 2*k*eps*np.sqrt(p/(lam-p*eps))
        assert abs(ans-a) <= k*eps+L*d+1e-10
        assert abs(ans-prediction) <= L*(L-1)*d*d/2+1e-10
    M = noise(len(G))
    H = M + adj(M)
    e = 1e-6
    G += e*H/abs(H).max()
    est = sum(ip(col(y[j+1]),col(x[j],i)) for j,i in enumerate(path))
    est -= sum(ip(col(y[j]),col(x[j])) for j in range(1,L))
    assert abs(ans-est) <= budget(e)+1e-10
    return abs(ans-a), abs(ans-prediction), delta


def main():
    rows = []
    for _ in range(16):
        A = letters(2)
        assert norm(A[0]@A[1]-A[1]@A[0]) > .001
        for hidden in [0,3]:
            T = block(A, letters(hidden), .0001)
            for L in [1,2,5,13,34,89]:
                row = test(A,T,rng.integers(0,4,size=L))
                if not hidden and L==13:
                    rows.append(row)
    print("192 noncommuting paths, including 96 with three extra directions.")
    print("All residual, reference, finite-rank (where available) and interval checks passed.")
    print("First 13-step example, same dimension. Errors against the withheld return.")
    print("Reference %.4g  corrected %.4g  residual budget %.4g" % rows[0])
    for h in [20,50,100,200,500]:
        theta = 1/h**2
        hidden = (np.sin(h*theta/2)/np.sin(theta)/h)**2
        fixed = np.sin(h*theta/2)/np.sin(theta)/h
        assert abs(hidden-.25)<.0001 and abs(fixed-.5)<.0001
        assert abs(1-np.exp(1j*np.pi/h)**h)>1.99999
    print("Small-angle ratios approach 1/4 and 1/2. Both rivals can reach error two.")


if __name__ == "__main__":
    main()
