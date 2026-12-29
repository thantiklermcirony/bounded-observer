"""Finite patch in a three-dimensional periodic two-site cell. NumPy only.

A_n joins B_(n+d) with d=0,e1,e2,e3 and conductances 2,3,4,5.
Undisturbed harmonic positions are n and n-(3,4,5)/14. The patch raises
one edge conductance, lowers another and adds a four-terminal star.
Volumes A,B are 1,1.6. The star adds 1.25, its terminals gain or lose
small specified volumes. We compare unnormalised Fourier sums, in a gauge
where the displacement of the old sites has zero mean. No sampling.
"""
import numpy as np


def trial(L):
    cells = np.indices((L,)*3).reshape(3,-1).T
    n = len(cells)
    q = np.array([2.,3.,4.,5.])
    Q = q.sum()
    shifts = np.vstack([np.zeros(3,int),np.eye(3,dtype=int)])
    old = np.vstack([cells,cells-q[1:]/Q])
    t = np.array([0,n+L*L,n+L,1])  # A0, B_e1, B_e2, A_e3
    h = np.array([1.,4.,2.,3.])
    changes = [(1,.75),(2,-.55)]
    C = np.diag(h)-np.outer(h,h)/h.sum()
    for i,delta in changes:
        v = np.eye(4)[0]-np.eye(4)[i]
        C += delta*np.outer(v,v)

    # Columns of the zero-mean inverse Laplacian at the terminals.
    wave = 2*np.pi*cells/L
    b = q @ np.exp(1j*(shifts@wave.T))
    den = Q**2-abs(b)**2
    den[0] = 1
    a,bload = np.zeros((2,n,4),complex)
    for j,site in enumerate(t):
        (a if site<n else bload)[:,j] = np.exp(-1j*(wave@cells[site%n]))
    u = (Q*a+b[:,None]*bload)/den[:,None]
    v = (b.conj()[:,None]*a+Q*bload)/den[:,None]
    u[0] = (a[0]-bload[0])/(4*Q)
    v[0] = -u[0]
    G = np.fft.ifftn(np.stack([u,v]).reshape(2,L,L,L,4),
                     axes=(1,2,3)).reshape(2*n,4)
    assert abs(G.imag).max()<1e-11
    G = G.real
    force = np.linalg.solve(np.eye(4)+C@G[t], -C@old[t])
    assert abs(force.sum(axis=0)).max()<1e-12
    eta = G@force
    assert abs(eta.mean(axis=0)).max()<1e-12
    new = old+eta
    center = h@new[t]/h.sum()

    # Independent check using every original edge, seam lift and star edge.
    energy = np.zeros((3,3))
    res = np.zeros((2*n+1,3))
    if L==5:
        H = np.zeros((2*n+1,2*n+1))
        rhs = res.copy()
    def edge(i,j,w,lift):
        f = w*(points[i]-points[j]-lift)
        energy[:] += np.atleast_2d(f).T @ np.atleast_2d(f) / w
        np.add.at(res,i,f)
        np.add.at(res,j,-f)
        if L==5:
            H[i,i] += w
            H[j,j] += w
            H[i,j] -= w
            H[j,i] -= w
            rhs[i] += w*lift
            rhs[j] -= w*lift
    points = np.vstack([new,center])
    for d,w in zip(shifts,q):
        j = n+np.ravel_multi_index(((cells+d)%L).T,(L,)*3)
        edge(np.arange(n),j,w,((cells+d)//L)*L)
    for i,delta in changes:
        edge(t[0],t[i],delta,0.)
    for site,w in zip(t,h):
        edge(site,2*n,w,0.)
    assert abs(res).max()<1e-10
    if L==5:
        direct = np.linalg.solve(H[1:,1:],rhs[1:])
        assert abs(direct-(points[1:]-points[0])).max()<1e-10

    vol = np.repeat([1.,1.6],n)
    revised = np.r_[vol,1.25]
    revised[t] += [.2,-.1,.05,.1]
    base = np.vstack([old,h@old[t]/h.sum()])
    disp = points-base
    # Directional leading term from the acoustic pole. P uses the actual
    # finite-box force, A the cell conductance in harmonic coordinates.
    P = old[t].T@force
    A = np.diag(q[1:])-np.outer(q[1:],q[1:])/Q
    assert abs(P-P.T).max()<1e-11
    assert abs(energy-n*A+P).max()<1e-7
    for mode in ((1,0,0),(1,1,0)):
        k = 2*np.pi*np.array(mode)/L
        k2 = k@k
        before = vol@np.exp(-1j*(old@k))
        assert abs(before)<1e-8
        change = revised@np.exp(-1j*(points@k))-before
        linear = revised@(np.exp(-1j*(base@k))*(1-1j*(disp@k)))-before
        err = abs(change-linear)
        assert err <= .5*(revised@((disp@k)**2))+1e-9
        leading = 1.5 - 2.6*(k@P@k)/(k@A@k)
        print("%2d  %d%d%d    %.6f    %.6f    %.6f    %.6f    %.6f    %.6f    %.6f" %
              (L,*mode,np.linalg.norm(eta),abs(change),k2*abs(change)/8,err/k2,
               change.real,leading,(k@A@k)*abs(change)/(8*2.6)))


if __name__ == '__main__':
    assert __debug__
    print(" L  mode   ||eta||2    |delta|     |label|      error/k^2   Re delta    leading    |pitch mass|")
    for L in (5,8,12,20,32,48):
        trial(L)
    print("Zero charge, gauge, full vertex residuals and phase error bound passed.")
    print("Energy differences and independent L=5 solve passed. Finite models only.")
