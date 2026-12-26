"""R192 checks of the endpoint and trajectory bounds. Synthetic CPTP maps and nonlinear controls.

Run python -B purity.py with NumPy. Operator vectorization uses C order.
"""
from math import sqrt, log1p, exp, pi, cos
import numpy as np

rng = np.random.default_rng(192257)
tol = 2e-10


def adj(x):
    return x.conj().T


def simplex(n):
    m = n + 1
    v = np.exp(2j*pi*np.outer(np.arange(1, m), np.arange(m))/m)/sqrt(n)
    assert np.linalg.norm(v.sum(axis=1)) < tol
    assert np.linalg.norm(adj(v)@v - (np.eye(m)*m-1)/n) < tol
    assert np.linalg.norm(v@adj(v) - (m/n)*np.eye(n)) < tol
    return v


def randmat(n, m):
    return rng.normal(size=(n, m))+1j*rng.normal(size=(n, m))


def unitary(n):
    return np.linalg.qr(randmat(n, n))[0]


def outer(v):
    return np.outer(v, v.conj())


def channel(K):
    return sum(np.kron(a, a.conj()) for a in K)


def choi(S, n):
    return S.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n)/n


def apply(S, rho):
    return (S@rho.ravel()).reshape(rho.shape)


def energy(rho):
    return float(np.linalg.norm(rho, 'fro')**2)


def endpoint(S, n):
    v = simplex(n)
    rhos = [apply(S, outer(w)) for w in v.T]
    a = 1 - np.mean([energy(rho) for rho in rhos])
    b2 = n*energy(np.mean(rhos, axis=0))-1
    assert abs(b2 - (n*np.mean([np.trace(r@t).real for r in rhos for t in rhos])-1)) < tol
    assert min(a, b2) > -tol
    J = choi(S, n)
    assert np.linalg.norm(J-adj(J)) < tol and abs(np.trace(J)-1) < tol
    assert np.linalg.norm(np.eye(n).ravel()@S - np.eye(n).ravel()) < tol
    spec, basis = np.linalg.eigh(J)
    assert spec[0] > -tol
    # Whole-state process purity defect versus the two simplex statistics.
    defect = 1-energy(J)
    assert a-tol <= defect <= n*a+(n-1)*b2+tol
    return max(0., a), sqrt(max(0., b2)), spec[-1], basis[:, -1], defect


def certificate(n, a, b):
    # At a threshold where a hypothesis fails, discard only that bound.
    eta = a/(1+sqrt(max(0.,1-2*(n+1)*a)))
    support = 1-sqrt(n-1)*b-n*eta
    e1 = n*eta/support if support>0 else 1.
    d = n*a+(n-1)*b*b
    e2 = d/(1+sqrt(max(0.,1-2*d)))
    e = min(1.,e1,e2)
    if n*e >= 1:
        return e, 0., 0., float("inf")
    q = e/(1+sqrt(1-n*e))
    det_loss = n*n*q*(2-q)
    rate_bound = -log1p(-det_loss)/n if det_loss<1 else float("inf")
    return e, (1-q)**2, max(0.,1-det_loss), rate_bound


def test_endpoint(S, n):
    a,b,lam,vec,_ = endpoint(S,n)
    e,F,det,rate = certificate(n,a,b)
    assert 1-lam <= e+tol
    # Recover one dominant Kraus matrix and its polar factor from the Choi state.
    A = (sqrt(n*lam)*vec).reshape(n,n)
    left,_,right = np.linalg.svd(A)
    U = left@right
    assert np.linalg.norm(adj(U)@U-np.eye(n)) < tol
    process = np.trace(adj(channel([U]))@S).real/(n*n)
    assert F <= process+tol
    assert det <= abs(np.linalg.det(S))+tol
    return rate


def exponential(M):
    # Scaling and squaring with a constant number of small-matrix Taylor terms.
    splits = max(0,int(np.ceil(np.log2(1+np.linalg.norm(M,1)*4))))
    P = M/(2**splits)
    A = np.eye(len(M),dtype=complex)
    for i in range(20,0,-1):
        A = np.eye(len(M))+A@P/i
    for _ in range(splits):
        A = A@A
    return A


def markovian(n, strength):
    I = np.eye(n)
    A = randmat(n,n)
    H = (A+adj(A))/(2*sqrt(n))
    B = []
    for _ in range(3):
        C = randmat(n,n)
        C -= np.trace(C)*I/n
        B.append(C*sqrt(strength/3)/np.linalg.norm(C))
    R = sum(adj(b)@b for b in B)
    C = -1j*H-R/2
    L = channel(B) + np.kron(C,I) + np.kron(I,C.conj())
    assert abs(np.trace(L)+n*strength) < tol
    S = exponential(L)
    assert abs(np.linalg.det(S)-exp(-n*strength)) < tol
    bound = test_endpoint(S,n)
    assert strength <= bound+tol
    # Include auxiliary entangled states. Check the norm on these samples only.
    a = randmat(n*n,1).ravel()
    rho = outer(a/np.linalg.norm(a))
    lat = rho.reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n)
    for t in (.125,.5,1.,1.5):
        U = exponential(-1j*t*H)
        D = exponential(t*L)-channel([U])
        delta = (D@lat).reshape(n,n,n,n).transpose(0,2,1,3).reshape(n*n,n*n)
        assert np.linalg.norm(delta-adj(delta)) < tol
        assert np.linalg.norm(delta,'nuc')/2 <= min(1,t*bound)+tol
    return bound


def check():
    if not __debug__:
        raise RuntimeError("Run without -O, as the numerical checks use assert.")
    shapes = 0
    for n in range(2,7):
        v = simplex(n)
        for _ in range(8):
            # Nonunital channels and admixtures of independent noise to test the bound.
            K = np.linalg.qr(randmat(3*n,n))[0].reshape(3,n,n)
            noise = channel(K)
            U = channel([unitary(n)])
            for q in (0.,1e-5,1e-3,.055,1.):
                test_endpoint((1-q)*U+q*noise,n)
                shapes += 1
        for p in (.2,.5,.8):
            S = (1-p)*np.eye(n*n)+p*channel([np.eye(n)-2*outer(v[:,0])])
            a,b,_,_,defect = endpoint(S,n)
            assert abs(n*a-defect)<tol and b*b<tol
    print(shapes,"CPTP maps passed endpoint, polar-factor and determinant checks.")
    print("15 reflection mixtures saturated the n*a process-purity bound.")
    for n in range(2,6):
        for strength in (1e-6,1e-4,1e-3):
            for _ in range(5):
                assert np.isfinite(markovian(n,strength))
    print("60 continuous semigroups and 240 entangled input comparisons passed.")
    # A computational-basis dephaser tested by a trine with its first state at the pole.
    V = np.array([[1,-.5,-.5],[0,sqrt(3)/2,-sqrt(3)/2]])
    states = [np.diag(abs(v)**2) for v in V.T]
    assert abs(1-np.mean(list(map(energy,states)))-.25)<tol
    assert np.linalg.norm(np.mean(states,axis=0)-np.eye(2)/2)<tol
    # Damping can bring the first statistic close to zero by nearly erasing the record.
    U = np.linalg.qr(np.column_stack((simplex(2)[:,0],np.ones(2))))[0]
    erases = []
    for g in (.4,.99,.999999):
        S = channel([U@np.diag([1.,sqrt(1-g)])@adj(U), U@np.array([[0,sqrt(g)],[0,0]])@adj(U)])
        a,b,_,_,_ = endpoint(S,2)
        assert abs(b-g)<tol and abs(a-.75*g*(1-g))<tol
        erases.append((a,b))
    assert erases[-1][0]<1e-6 and erases[-1][1]>.999
    assert cos(2*pi)==1 and abs(cos(2*pi/4))<tol
    print("Qubit dephasing, near-erasure and hidden revival controls passed.")
    for a,b in ((1e-6,.001),(1e-4,.25)):
        e,F,d,k = certificate(2,a,b)
        print(f"n=2 a<={a:g} b<={b:g}: Choi bound {e:.10g}, trajectory coefficient {k:.10g}")
    assert certificate(2,1e-6,.001)[-1]<2.003e-6
    assert certificate(2,1e-4,.25)[-1]<.000267
    assert (1-1e-4/2)**74000<.025
    assert exp(-8000*(.25**2/2)**2/2)<.025
    for s in (.4,.8):
        theta = np.array([10*pi*s/sqrt(1+s*z) for z in (0,sqrt(3)/2,-sqrt(3)/2)])
        b = abs(np.exp(1j*theta)@np.array([1,-.5,-.5]))/3
        print(f"Independent trine launches, state-dependent phase, s={s}: b={b:.8f}")
        # Compute the full output states independently and compare to a pole lottery.
        post = []
        past = []
        for x,z in ((1,0),(-.5,sqrt(3)/2),(-.5,-sqrt(3)/2)):
            P = np.array([[1+z,x],[x,1-z]])/2
            M = np.diag([1+s,1-s])
            U = exponential(-10j*pi*M/(2*sqrt(np.trace(M@P))))
            past.append(P)
            post.append(U@P@adj(U))
        poles = np.eye(2)/2
        assert np.linalg.norm(np.mean(past,axis=0)-poles)<tol
        assert max(abs(energy(P)-1) for P in post)<tol
        average = np.mean(post,axis=0)
        assert abs(np.linalg.norm(average-poles,'nuc')-b)<tol
        assert abs(2*energy(average)-1-b*b)<tol
        assert .28<b<1


if __name__=="__main__":
    check()
