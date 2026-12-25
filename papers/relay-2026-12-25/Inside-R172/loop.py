"""Assemble the local laboratory Hamiltonian, including the changed bit.
Compare all launch columns with analytic predictions. No orbit is preselected.
"""
from math import comb, pi, sqrt, cos, sin
import numpy as np

X = np.array([[0., 1.], [1., 0.]])
R = 2*np.ones((3,3))/3-np.eye(3)
tol = 2e-11


def check(m):
    assert abs(m).max() < tol, abs(m).max()


def build(n, boundary=True, defect=0.):
    omega = 1/n
    a, b = [0]+list(range(1,n))+[n], [0]+list(range(n+1,2*n))+[n]
    # One particle, position-major order, with three port states and a flag.
    q = n*3
    dim = 2*q
    ident = np.eye(dim)
    site = [slice(3*j,3*j+3) for j in range(n)]
    local = [np.eye(q) for k in range(n)]
    h = np.eye(q)*(n-1)*omega/4
    for k in range(n):
        local[k][site[k],site[k]] = R
        if k:
            h[site[k-1],site[k]] = -omega*sqrt(k*(n-k))*np.eye(3)/4
            h[site[k],site[k-1]] = h[site[k-1],site[k]].T
    M = np.kron(np.eye(n), R)
    check(M@h-h@M)
    H = np.kron(np.eye(2*n),np.kron(h,np.eye(2))+n*omega/2*ident)
    P = np.eye(len(H))
    sl = [slice(i*dim,(i+1)*dim) for i in range(2*n)]
    dressed = H.copy()
    prefix = ident.copy()
    for k in range(1,n+1):
        # Conditional two-site correction uses only a single bond.
        g = np.kron(local[k-1], X if k == 1 else np.eye(2))
        prefix = g@prefix
        if k < n:
            P[sl[k],sl[k]] = prefix
            bond = np.zeros_like(h)
            bond[site[k-1],site[k]] = h[site[k-1],site[k]]
            bond += bond.T
            corr = local[k-1]@bond@local[k-1]-bond
            if boundary:
                H[sl[k],sl[k]] += np.kron(corr,np.eye(2))
        w = -omega*sqrt(k*(2*n-k+1))/4
        if k == 1:
            w /= sqrt(2)
        for rail in (a,b):
            u,v = sl[rail[k-1]],sl[rail[k]]
            lab = g if rail is a else ident
            gain = 1+defect if rail is a and k==n else 1
            H[u,v] = H[v,u] = w*gain*lab
            gauge = np.kron(M,X) if k==n and rail is a else ident
            dressed[u,v] = dressed[v,u] = w*gauge
    check(prefix-np.kron(M,X))
    check(H-H.T)
    if boundary and not defect:
        check(P@H@P-dressed)
    return H, h, M


def main(n):
    H,h,M = build(n)
    q = len(h)
    init = np.arange(0,2*q,2)
    done = init+1
    eig,V = np.linalg.eigh(H)
    assert eig.min()>-tol
    e,U = np.linalg.eigh(h)
    reverse = np.kron(np.eye(n)[::-1],np.eye(3))
    T = 2*pi*n
    for f in (0.,.115,.42,.5,.71,.97,1.,1.27,1.8,2.):
        psi = (V*np.exp(-1j*f*T*eig))@V[init].T
        free = (U*np.exp(-1j*f*T*e))@U.T
        c,s = cos(f*pi/2),sin(f*pi/2)
        phase = np.exp(-1j*pi*n*f)
        check(psi[init]-phase*c**(2*n)*free)
        check(psi[done]-phase*(-1)**n*s**(2*n)*M@free)
        if f==1:
            check(psi[done]-reverse@M)
        tip = psi[n*2*q:(n+1)*2*q]
        check(tip.conj().T@tip-np.eye(q)*comb(2*n,n)*(c*s)**(2*n))
    # Every input must generate the same *clock* measure after a shift
    # by its own free eigenvalue. The total width for superpositions can differ.
    for j in range(q):
        mass = np.abs(V[init].T@U[:,j])**2
        xx = (eig-e[j])*T/pi
        expected = np.array([comb(2*n,k)/4**n for k in range(2*n+1)])
        table = np.array([mass[abs(xx-k)<1e-8].sum() for k in range(2*n+1)])
        check(table-expected)
        assert mass[np.abs(xx-np.rint(xx))>1e-8].sum() < tol
    # Measured sectors are graph distance 2n apart even with h on.
    graph = (abs(H)>1e-14)
    seen = np.zeros(len(H),dtype=bool)
    seen[init] = True
    for _ in range(2*n):
        assert not seen[done].any()
        seen |= graph@seen
    assert seen[done].all()
    misses = []
    for boundary,defect in [(False,0.),(True,.03)]:
        bad,_,_ = build(n,boundary,defect)
        eig,V = np.linalg.eigh(bad)
        output = (V[done]*np.exp(-1j*T*eig))@V[init].T
        score = abs(np.trace((reverse@M).T@output)/q)**2
        assert score<1-1e-6
        misses.append(1-score)
    print(f'{n:2} {len(H):4} {2*n:4} {T:9.5f}   {misses[0]:.7f}      {misses[1]:.7f}')


if __name__=='__main__':
    print('N  dim    d    T (W=1)   loss/no bond   loss/+3%')
    for n in range(2,8):
        main(n)
    print('Both return amplitudes, tip, energy measure, shortest paths,')
    print('boundary conjugation and combined mirror verified within 2e-11.')
    print('Loss = 1 - squared target overlap on half of a maximally entangled pair.')
