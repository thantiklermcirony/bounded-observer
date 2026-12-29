"""Arc.md. Direct dynamics, necessity and approach to the elliptic limit."""
import numpy as np
from math import sin, cos, pi, sqrt, asin
from ledger import (I, adj, kron, close, norm2, rand, stats, parts, basis)

HALF = pi/2
random = np.random.default_rng(40409)


def cost(m, x, y):
    h = y-x
    return cos(x)**2*sin(h)**2 + sin(x)**2*(
        sin(h)**2/m + (m-1)*4*sin(h/2)**4/m**2)


def direct(d):
    m = d*d-1
    F = basis(d)
    O = F.reshape(-1,d)/sqrt(m)
    U = np.linalg.qr(rand(d,d))[0]
    R = F.reshape(m,-1).conj() @ (U @ F @ adj(U)).reshape(m,-1).T/d
    close(R.imag,0.)
    close(kron(R,U)@O,O@U)
    restore = np.zeros((d*d,d*d),complex)
    restore[0,0] = 1
    restore[1:,1:] = R
    count = 0
    for N in (1,2,4,7,12):
        increments = random.dirichlet(np.ones(N))*HALF
        for angles in (increments, np.full(N,HALF/N)):
            psi = kron(I(m+1)[:,:1], I(d)/sqrt(d))
            x = 0.
            target = I(d)
            for h in angles:
                c,s = cos(h),sin(h)
                W = np.block([[c*I(d),-s*adj(O)],
                              [s*O,I(m*d)+(c-1)*O@adj(O)]])
                V = kron(restore,U)@W
                close(adj(V)@V,I(d**3))
                # Fresh maximally entangled probe with U removed from output only.
                test = kron(I(m+1),adj(U))@V
                _,_,_,_,_,_,r,p = stats(test,psi,d)
                close(r,1.)
                close(p,cost(m,x,x+h))
                psi = V@psi
                x += h
                target = U@target
                q = norm2(parts(kron(I(m+1),adj(target))@psi,d)[1])
                close(q,sin(x)**2)
                count += 1
            close(q,1.)
    return count


def stress(d):
    m = d*d-1
    count = 0
    # Arbitrary coherent states, including states outside the intended orbit.
    for _ in range(250):
        k = int(random.integers(1,6))
        W = np.linalg.qr(rand(k*d,k*d))[0]
        g,h = parts(rand(k*d,d),d)
        x = random.uniform(0,HALF)
        psi = g*cos(x)/sqrt(norm2(g))+h*sin(x)/sqrt(norm2(h))
        _,_,_,_,_,_,_,p = stats(W,psi,d)
        y = asin(sqrt(min(1.,norm2(parts(W@psi,d)[1]))))
        if y>x and cos(y-x)>=1/(m+1):
            assert p+1e-11 >= cost(m,x,y)
            count += 1
    return count


def interpolate(d):
    m = d*d-1
    # The path uses equal increments of L. A convergent upper example.
    grid = np.linspace(0, HALF, 32769)
    v = np.hypot(np.cos(grid),np.sin(grid)/sqrt(m))
    l = np.r_[0,np.cumsum((v[1:]+v[:-1])*.5*(grid[1]-grid[0]))]
    z = (3+sqrt(9+8*(m+1)*(m-1)))/(4*(m+1))
    x = asin(z)
    best = (cost(m,0.,x)+cost(m,x,HALF))/2
    # Analytic derivative root compared with dense scan.
    prices = (1+np.sin(grid)**4-(np.sin(grid)*(m-1+np.sin(grid))/m)**2)/2
    assert best-1e-13<=min(prices)<best+2e-9
    if d==2:
        assert round(best,9) == .421293822
    print(f"d={d}: two turns optimum={best:.9f}, L={l[-1]:.9f}, L squared={l[-1]**2:.9f}")
    for n in (16,256,4096):
        arc = np.interp(np.linspace(0,l[-1],n+1),l,grid)
        val = n*sum(cost(m,a,b) for a,b in zip(arc[:-1],arc[1:]))
        print(f"  N={n:4d}, equal L increments, N squared times mean={val:.7f}")
    assert abs(val-l[-1]**2)<.0015


if __name__ == "__main__":
    print("Direct unitary checks:",sum(direct(d) for d in (2,3,4,5)))
    print("Upward steps in 1000 random models checked:",sum(stress(d) for d in (2,3,4,5)))
    for d in (2,3,4,8):
        interpolate(d)
    print("All examples are synthetic. The equal-distance paths need not minimize finite cost.")
