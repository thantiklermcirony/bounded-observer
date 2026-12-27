"""Integer strategy and adversary checks for the hidden receipt flag.

The floating search proposes a single pair of witnesses. The certified
inequalities below do not assume optimality or convergence of that search.
Needs R305 threshold.py, game.py and their dependencies in the same folder.
"""
from threshold import frame, root, score
from game import np, F, B, Q, N, eye, adj, grid, product, norm, gram, exact_effects

LOW = F(".62940")
HIGH = F(".62943")


def complex_matrix(T, scale=B):
    return (T[0].astype(float) + 1j*T[1].astype(float))/float(scale)


def roots(A):
    d, v = np.linalg.eigh(A)
    return np.stack([(v*np.sqrt(x))@v.conj().T for x in (d, 1-d)])


def search(A, V):
    # In the 35-dimensional sector of the packet-eight extreme pair,
    # alternate a polar response and density updates. G tracks a 2x2
    # Gram matrix of the two counterfactual vectors of decoder traces.
    p = np.array([float(1-HIGH), float(HIGH)])
    scale = np.sqrt(p)
    s = np.eye(2, dtype=complex)/2
    I = np.eye(35)
    r = I/35
    G = np.stack([.5*np.eye(2, dtype=complex)]*2)
    for k in range(1500):
        L = np.linalg.cholesky(G)
        R = np.stack([V@s@V.conj().T, r])
        M = np.einsum("aik,ijl,i->akjl", L, R, scale)
        M = (A[:, None]@M).swapaxes(1, 2).reshape((2, 35, 70))
        u, d, vh = np.linalg.svd(M, full_matrices=False)
        W = (u@vh).conj().swapaxes(1, 2).reshape((2, 2, 35, 35))
        T = W@A[:, None]
        z = np.einsum("akjl,ilj->aik", T, R)
        if k == 1499:
            left = u*np.sqrt(d)[:, None, :]
            Z = (u.conj().transpose(0, 2, 1)/np.sqrt(d)[:, :, None])@A
            right = (Z[:, None]@R[None, :, :, :])*scale[None, :, None, None]
            return s, r, W, z, left, right
        Z = z*scale[None, :, None]
        val = np.sum(abs(Z)**2, axis=(1, 2))
        Gp = (Z.conj()@Z.swapaxes(1, 2))/val[:, None, None]
        if k < 400:
            G = Gp*.995+np.eye(2)*.0025
        else:
            d0 = np.linalg.eigvalsh(G)[:, 0]
            d1, v = np.linalg.eigh(Gp)
            target = np.clip(d1[:, 0]*(d1[:, 0]/d0)**10, .00003, .2)
            G = (v*np.stack([target, 1-target], 1)[:, None, :])@v.conj().transpose(0, 2, 1)
        H = np.einsum("aik,akjl->ijl", z.conj(), T)
        H = H+H.conj().swapaxes(1, 2)
        Hx = V.conj().T@H[0]@V
        off = s[0, 1]-.65*Hx[0, 1]
        s[0, 1] = off/max(1, abs(off)*2)
        s[1, 0] = s[0, 1].conj()
        T = I-.31*(H[1]-np.linalg.eigvalsh(H[1])[0]*I)
        r = T@r@T.conj().T
        r = r/np.trace(r)*(1-1e-6)+1e-6*I/35


def minimum(T, scale):
    # Cholesky only proposes the certificate for this lower eigenvalue.
    H = complex_matrix(T, scale)
    val = int(np.floor(np.linalg.eigvalsh(H)[0]*10**8))-1
    L = grid(np.linalg.cholesky(H-np.eye(N)*val/10**8))
    c, d = product(L, adj(L))
    a, b = T
    delta = ((B**2*a-scale*c)*10**8 - val*scale*B**2*eye,
             (B**2*b-scale*d)*10**8)
    assert norm(delta)*10**22 < (10**8*scale*B**2)**2
    return F(val, 10**8)-F(1, 10**11)


def lower(effects, V, T, z):
    h = [(0*eye, 0*eye) for _ in range(2)]
    costs = [0, 0]
    for E, pair, traces in zip(effects, T, z):
        t = grid(np.vstack(pair))
        gram(t, E)
        for i, row in enumerate(traces):
            a, b = h[i]
            for k, x in enumerate(row):
                re, im = int(round(x.real*B)), int(round(x.imag*B))
                c, d = (part[k*N:(k+1)*N] for part in t)
                u, v = re*c+im*d, re*d-im*c
                a += u+u.T
                b += v-v.T
                costs[i] += re*re+im*im
    assert max(costs) < 2*B**2
    c, d = product(adj(V), product(h[0], V))
    radius = F(int(c[0, 1]**2+d[0, 1]**2), B**8)
    x = F(int(c.trace()), 2*B**4)-root(radius)[1]-F(costs[0], B**2)
    y = minimum(h[1], B**2)-F(costs[1], B**2)
    return (1-LOW)*x + LOW*y - F(5, 10**8)


def upper(effects, V, s, J, A, left, right):
    # Two exact input proposals, up to the certified packet-eight frame.
    sq = grid(s)
    c, d = sq
    assert np.all(c == c.T) and np.all(d == -d.T) and np.all(np.diag(c) == B//2)
    assert c[0, 1]**2+d[0, 1]**2 < B**2//4
    X = product(product(V, sq), adj(V))
    Y = product(grid(J), adj(grid(J)))
    tr = int(Y[0].trace())
    assert tr > 0
    total = 0
    for E, a, l, r in zip(effects, A, left, right):
        C = grid(a)
        gram(C, E)
        L = grid(l)
        R = [grid(m) for m in r]
        for i, (rho, scale, p) in enumerate(((X, B**3, 1-HIGH), (Y, tr, HIGH))):
            f = int(round(np.sqrt(float(p))*B))
            assert f > 0 and abs(F(f*f, B**2)-p) < F(1, 10**14)
            u, v = product(C, rho)
            m, n = product(L, R[i])
            assert norm((f*u-scale*m, f*v-scale*n))*10**22 < (scale*B**2)**2
        a0, a1 = map(norm, R)
        u, v = R[0]
        m, n = R[1]
        re = int((u*m+v*n).sum())
        im = int((u*n-v*m).sum())
        rad = F((a0-a1)**2 + 4*(re**2+im**2), B**4)
        lam = (F(a0+a1, B**2)+root(rad)[1])/2
        total += F(norm(L), B**2)*lam
    return total + F(6, 10**8)


def main():
    rows = exact_effects()
    E = rows[6]
    effects = (E, (Q*eye-E[0], -E[1]))
    l8, h8, V, gap = frame(rows[7])
    assert gap > F(".00401")
    assert F(".9174048") < l8 < h8 < F(".9174049")
    for M in effects:
        assert minimum(M, Q) > F(".006")
    for M in rows[:6]:
        _, U = np.linalg.eigh(complex_matrix(M, Q))
        def rayleigh(i):
            x = grid(U[:, [i]])
            return F(int(product(adj(x), product(M, x))[0].item()), norm(x)*Q)
        assert rayleigh(0) < F(".011011")-F(1, 10**14)
        assert rayleigh(-1) > F(".58")+F(1, 10**14)
    assert score(F(".011011"), F(".58"), 1) < F(".863")
    assert F(".39") + F(".61")*F(".863") < l8
    # The decomposition into two sectors is only a search shortcut.
    _, U = np.linalg.eigh(complex_matrix(rows[0], Q))
    a, b = U[:, 35:], U[:, :35]
    A = roots(complex_matrix(E, Q))
    s, r, W, z, L, R = search(a.conj().T@A@a, a.conj().T@complex_matrix(V))
    coeff = z[:, 1]/np.linalg.norm(z[:, 1], axis=1)[:, None]
    w = a@W@a.conj().T + coeff[:, :, None, None]*(b@b.conj().T)
    lo = lower(effects, V, w@A[:, None], z)
    hi = upper(effects, V, s, a@np.linalg.cholesky(r), A, a@L, R@a.conj().T)
    assert lo > F(".917406") and hi < F(".9174043")
    print("Packet eight optimum between 0.9174048 and 0.9174049.")
    print("Packet seven challenge above 0.917406 at 0.62940.")
    print("Packet seven challenge below 0.9174043 at 0.62943.")
    print("Hidden receipt threshold between 0.62940 and 0.62943.")


if __name__ == "__main__":
    main()
