"""Direct delayed projective histories with faithful, nonstationary starts."""
from math import pi, sqrt, cos
import numpy as np
from scipy.linalg import block_diag
from scipy.special import roots_legendre

X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
I = np.eye(2)
rng = np.random.default_rng(39618)
tol = 2.e-10
steps = [pi/8,pi*sqrt(3)/8]
Q = np.kron(Z,I)
W = np.kron(I,Z)
A = np.kron(X,I)
B = np.kron(Z,X)
T = np.kron(I,X)


def raw(d):
    return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))


def faithful(d):
    R = raw(d)
    R = R @ R.conj().T
    return .93*R/np.trace(R)+.07*np.eye(d)/d


def rotate(H,t):
    w,u = np.linalg.eigh(H)
    return (u*np.exp(-1j*w*t)) @ u.conj().T


def read(q):
    return [(np.eye(len(q))+s*q)/2 for s in [1,-1]]


def observable(H,q,t):
    U = rotate(H,t)
    return U.conj().T @ q @ U


def delayed(H,q,s,t,rho):
    # No initial measurement until s. The same H acts on both intervals.
    U,V = rotate(H,s),rotate(H,t-s)
    total = 0.
    for a,e in enumerate(read(q)):
        for b,f in enumerate(read(q)):
            K = f @ V @ e @ U
            total += (-1)**(a+b)*np.trace(K @ rho @ K.conj().T).real
    value = np.trace(rho @ observable(H,q,s) @ observable(H,q,t)).real
    assert abs(total-value)<tol
    return total


def witness(H,q,h,p,rhos):
    n = len(p)
    F = np.array([[delayed(H,q,min(i,k)*h,max(i,k)*h,rhos[min(i,k)])
                   for k in range(n)] for i in range(n)])
    return p @ F @ p,F


def check(H,q,h,p,rho):
    value,F = witness(H,q,h,p,[rho]*len(p))
    assert np.min(np.linalg.eigvalsh(F))>-tol
    filt = sum(c*observable(H,q,i*h) for i,c in enumerate(p))
    w,u = np.linalg.eigh(rho)
    root = (u*np.sqrt(w)) @ u.conj().T
    assert abs(value-np.linalg.norm(filt @ root)**2)<tol
    energies,V = np.linalg.eigh(H)
    phase = np.exp(1j*h*(energies[:,None]-energies[None,:]))
    spectral = (V.conj().T @ q @ V)*np.polynomial.polynomial.polyval(phase,p)
    assert np.linalg.norm(spectral-V.conj().T @ filt @ V)<tol
    tau = np.linalg.norm(spectral)**2/len(q)
    assert value>=len(q)*min(w)*tau-tol
    return value,F,tau


def polynomial(h,kind):
    if kind=="idle":
        return np.array([-1.,1.])
    p = np.array([1.,-2*cos((2*sqrt(2) if kind=="together" else 2)*h),1.])
    return np.convolve([-1.,1.],p) if kind=="together" else p


def devices():
    H = raw(4)
    H = .72*(H+H.conj().T)
    print("Grid, type, off-model state-weighted witness, off-model tracial witness")
    for j,h in enumerate(steps,1):
        for kind,G in [("idle",B),("single",A),("separate",A+T),("together",A+B)]:
            rho = faithful(4)  # Fresh per device, question and grid, fixed over delays.
            assert np.linalg.norm(rho.imag)>.01 and np.linalg.norm(G@rho-rho@G)>.01
            p = polynomial(h,kind)
            v,F,tau = check(G,Q,h,p,rho)
            assert abs(v)<tol and abs(tau)<tol
            for i,k in np.ndindex(F.shape):
                gap = (i-k)*h
                target = 1. if kind=="idle" else cos(2*gap)
                if kind=="together":
                    target = (1+cos(2*sqrt(2)*gap))/2
                assert abs(F[i,k]-target)<tol
            value,_,tau = check(H,Q,h,p,faithful(4))
            assert value>.001
            print(f"{j} {kind:9s} {value:.8f} {tau:.8f}")
    print("Canonical histories matched every lag and all ideal filters vanished.")
    return H


def varying():
    # The second block is static. Its mass w changes the single-frequency
    # filter. Varying w with the first delay can cancel the scalar witness.
    H = block_diag(X,0.*X)
    q = block_diag(Z,Z)
    def state(w):
        return block_diag((1-w)*(I+.37*Z+.21*Y)/2,w*(I+.2*X)/2)
    print("Grid, common-state witness, varying-state witness, varying negative, invisible sector")
    for j,h in enumerate(steps,1):
        c = cos(2*h)
        p = polynomial(h,"single")
        rho0 = state(c/2)
        assert min(np.linalg.eigvalsh(rho0))>.01
        fixed,_,tau = check(H,q,h,p,rho0)
        varying,F = witness(H,q,h,p,[rho0,state(.5),rho0])
        negative,_ = witness(H,q,h,p,[rho0,state(.85),rho0])
        invisible,_ = witness(H,q,h,p,[state(0.)]*3)
        assert abs(fixed-4*(1-c)**2*c/2)<tol and tau>.01
        assert abs(varying)<tol and negative<-.01 and abs(invisible)<tol
        assert abs(F[0,1]-c)>.01  # Only the scalar witness is fooled.
        print(f"{j} {fixed:.8f} {abs(varying):.8f} {negative:.8f} {abs(invisible):.8f}")


def changing_full_table():
    # Stronger decoy for the degree-two single filter. One static line plus
    # two three-level systems, each tuned to one grid. Trace(Q)=3 forbids
    # a genuine pure single-frequency operator on this seven-dimensional space.
    v = np.array([.5,sqrt(.5),.5])
    z = np.eye(3)-2*np.outer(v,v)
    q = block_diag(1.,z,z)
    H = block_diag(0.,*[np.diag([0.,1.,2.])*pi/(2*h) for h in steps])
    eye = np.eye(7)
    delta = .01
    print("Changing starts, full degree-two table: grid, minimum eigenvalue, common-state witness")
    for j,h in enumerate(steps):
        v0 = np.zeros(7)
        v0[1+3*j:4+3*j] = v
        v2 = rotate(H,-2*h) @ v0
        basis = [np.outer(x,x.conj()) for x in (eye[0],v0,v2)]
        def lags(r):
            return np.array([delayed(H,q,0,k*h,r) for k in range(3)])
        aim = np.cos(2*h*np.arange(3))
        weights = np.linalg.solve(np.column_stack([lags(r) for r in basis]),
                                  aim-delta*lags(eye/7))
        assert min(weights)>0
        rho = delta*eye/7+sum(x*r for x,r in zip(weights,basis))
        p = polynomial(h,"single")
        U = rotate(H,h)
        varied,F = witness(H,q,h,p,[rho,U.conj().T @ rho @ U,rho])
        common,_,_ = check(H,q,h,p,rho)
        assert min(np.linalg.eigvalsh(rho))>.001 and abs(np.trace(rho)-1)<tol
        assert abs(varied)<tol and common>.01
        assert np.max(abs(F-aim[np.abs(np.subtract.outer(np.arange(3),np.arange(3)))]))<tol
        print(f"{j+1} {min(np.linalg.eigvalsh(rho)):.8f} {common:.8f}")


def midpoint(H,q,w,rho):
    t = pi/(2*sqrt(2))
    assert abs(delayed(H,q,0,2*t,rho)-1)<tol
    U = rotate(H,t)
    g = 0.
    for i,e in enumerate(read(q)):
        for f in read(w):
            for j,b in enumerate(read(q)):
                K = b @ U @ f @ U @ e
                g += (-1)**(i+j)*np.trace(K @ rho @ K.conj().T).real
    y = q @ observable(H,w,t)
    assert abs(g-(1+np.trace(rho @ y @ y).real)/2)<tol
    for sign,target in [(1,g),(-1,1-g)]:
        C = y+sign*y.conj().T
        assert abs(np.trace(rho @ C.conj().T @ C).real/4-target)<tol
    return g


def parity():
    r = faithful(8)
    fake = A+W+T+Q
    anti = midpoint(A+B,Q,W,faithful(4))
    same = midpoint(X+Z,Z,X,faithful(2))
    mixed = midpoint(block_diag(A+B,fake),block_diag(Q,Q),block_diag(W,W),r)
    assert abs(anti)<tol and abs(same-1)<tol
    assert abs(mixed-np.trace(r[4:,4:]).real)<tol
    print("Midpoint correlation for opposite parity, same parity, mixed coherent launch")
    print(f"{abs(anti):.8f} {same:.8f} {mixed:.8f}")


def triangle(H):
    # Two independent uniform times sorted before measurement.
    r = faithful(4)
    L = 1.17
    x,b = roots_legendre(24)
    grid = list(zip((1+x)/2,b/2))
    exact = 0.
    shortcut = 0.
    for u,wu in grid:
        s = u*L
        shortcut += 2*wu*(1-u)*delayed(H,Q,0,s,r)
        for v,wv in grid:
            exact += 2*wu*wv*(1-u)*delayed(H,Q,s,s+v*(L-s),r)
    levels,V = np.linalg.eigh(H)
    d = L*(levels[:,None]-levels[None,:])
    avg = V @ ((V.conj().T @ Q @ V)*np.exp(.5j*d)*np.sinc(d/(2*pi))) @ V.conj().T
    prediction = np.trace(r @ avg @ avg).real
    assert abs(exact-prediction)<tol and abs(shortcut-exact)>.001
    print("Sorted uniform times, spectral mean square, fixed-zero lag shortcut")
    print(f"{exact:.8f} {prediction:.8f} {shortcut:.8f}")


if __name__=="__main__":
    H = devices()
    varying()
    changing_full_table()
    parity()
    triangle(H)
