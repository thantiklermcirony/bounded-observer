"""Site.md. Full spin plus wave calculation against independent scalar formulas."""
import numpy as np
from math import sqrt
from ledger import adj, basis, close, norm2, parts, fresh
from transport import spectrum

rng = np.random.default_rng(40413)


def evolution(H,t):
    w,Z = np.linalg.eigh(H)
    return (Z*np.exp(-1j*t*w))@adj(Z)


def spin_system(D):
    # Memory index first. One scalar root, three spin labels per exterior mode.
    n = len(D)-1
    O = basis(2).reshape(6,2)/sqrt(3)
    cross = np.kron(D[1:,:1],O)
    H = np.block([[np.zeros((2,2)),adj(cross)],
                  [cross,np.kron(D[1:,1:],np.eye(6))]])
    close(adj(H),H)
    return H


def compute(D,t,full=False):
    V = evolution(D,t)
    h,T = V[1:,0],V[1:,1:]
    T0 = evolution(D[1:,1:],t)
    A,F = V[0,0].real,(V@V)[0,0].real
    close([A,F],[V[0,0],(V@V)[0,0]])
    a,f = A*A,F*F
    c = a*a+norm2((T+2*T0)@h)/9
    G = a+c-1-abs(F)
    close(norm2(h),1-a)
    eig, vec = np.linalg.eigh(D)
    weights = abs(vec[0,:])**2
    close(weights@(eig**2),1.)
    rho = weights@(eig**4)-1
    assert -1e-11<=rho<=1+1e-11
    if F>=0:
        eps = 1+F-2*a
        close(eps,2*(weights@(np.cos(t*eig)-A)**2))
        close(G,(1-a)**2-eps-(F-a)**2/3-2*norm2((T-T0)@h)/9)
        assert G>=2*(1-a)**2/3-t**4*(rho/2+(1-a)/18)-1e-10
    if t==.5:
        assert G>1/600
    if t==2/3 and rho<=.5+1e-11:
        assert G>1/30
    if full:
        H = spin_system(D)
        U = evolution(H,t)
        v = np.zeros((len(U),2),complex)
        v[:2] = np.eye(2)/sqrt(2)
        first = U@v
        second = U@first
        r,w = fresh(U,first,2)
        close([norm2(parts(first,2)[0]),norm2(parts(second,2)[0]),r,r-w],
              [a,f,1.,c])
    return a,c,f,G,rho


def from_eigen(w,weights=None):
    # Cyclic spectral representation with root at coordinate zero.
    if weights is None:
        weights = np.full(len(w),1/len(w))
    x = np.sqrt(weights)
    n = len(w)
    u = np.eye(n)[0]-x
    R = np.eye(n) if norm2(u)<1e-20 else np.eye(n)-2*np.outer(u,u)/norm2(u)
    C = np.sqrt(w)[:,None]*R
    return np.block([[np.zeros_like(C),adj(C)],[C,np.zeros_like(C)]])


def torus(dims):
    # Group equal frequencies to numerical precision. Only the root spectral
    # subspace is used. Subtracting the root preserves that reducing space.
    x = spectrum(dims).ravel()
    z,n = np.unique(x.round(13),return_counts=True)
    D = from_eigen(z,n/len(x))
    a,c,f,G,rho = compute(D,2/3)
    close(rho,2/27)
    close(a,np.mean(np.cos((2/3)*np.sqrt(x)))**2)
    close(f,np.mean(np.cos((4/3)*np.sqrt(x)))**2)
    assert G>3/40
    print(f"{dims}, a={a:.10f}, c={c:.10f}, f={f:.10f}, witness={G:.10f}")


if __name__ == "__main__":
    count=0
    for n in (1,2,3,5,8):
        for i in range(6):
            z = rng.random(n) if i>1 else np.full(n,i)
            D = from_eigen(np.r_[1+z,1-z])
            # Change exterior basis by a complex unitary.
            r = len(D)-1
            Q = np.eye(len(D),dtype=complex)
            Q[1:,1:] = np.linalg.qr(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))[0]
            D = Q@D@adj(Q)
            for t in (.5,2/3,1.,2.3):
                compute(D,t,True)
                count += 1
            _,_,_,g,rho = compute(D,.02)
            assert abs(g/.02**4-(2/3-rho/2))<.001
    print(f"{count} explicit spin dynamics agree with three scalar rates, 30 fourth-order checks.")
    for dims in [(8,8,8),(4,8,16),(10,10,10),(5,10,20)]:
        torus(dims)
    print("Synthetic tests. Floating point is not used to prove the uniform lower bounds.")
