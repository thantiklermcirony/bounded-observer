"""Synthetic checks of the selection theorem. Uses only Python and NumPy."""
from itertools import product, combinations
from math import acos, cos, degrees, sin, sqrt
import numpy as np

TOL = 2e-10
I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]], complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.]).astype(complex)
pauli = np.array([X,Y,Z])
xyz = np.eye(3)
x,y,z = xyz
rng = np.random.default_rng(125031)


def units(a):
    a = np.asarray(a)
    return a/np.linalg.norm(a, axis=-1, keepdims=True)


def sigma(n):
    return np.tensordot(n, pauli, axes=1)


def marginal(V, dims, index):
    """tau and three derivative matrices of one output of a joint isometry."""
    A = V.reshape(*dims,2)
    # Stack Kraus operators indexed by all spectators.
    kraus = np.moveaxis(A,index,-2).reshape(-1,dims[index],2)
    def channel(r):
        return (kraus @ r @ kraus.conj().transpose(0,2,1)).sum(axis=0)
    return channel(I/2), np.array([channel(M/2) for M in pauli])


def response(channel):
    """Construct Q from the real Hilbert projection using the anticommutator."""
    tau, D = channel
    val, U = np.linalg.eigh(tau)
    assert val.min() > -TOL and abs(val.sum()-1)<TOL
    denom = val[:,None]+val[None,:]
    T = U.conj().T @ D @ U
    L = U @ np.divide(2*T,denom,out=np.zeros_like(T),where=denom>1e-12) @ U.conj().T
    assert np.max(abs((tau@L+L@tau)/2-D)) < TOL
    Q = np.einsum('ijk,lkj->il',D,L).real
    assert np.max(abs(Q-Q.T)) < TOL
    e = np.linalg.eigvalsh(Q)
    assert e[0] > -TOL and e[-1]<1+TOL
    return Q


def scores(channel, N):
    """Optimal local binary contrast for each input axis."""
    D = np.tensordot(N, channel[1], axes=1)
    return abs(np.linalg.eigvalsh(D)).sum(axis=-1)


def pair_check(V,dims,N):
    assert np.linalg.norm(V.conj().T@V-I)<TOL
    C, Q = [], []
    for i in range(len(dims)):
        ch = marginal(V,dims,i)
        q = response(ch)
        c = scores(ch,N)
        quadratic = np.einsum('ij,ij->i',N@q,N)
        assert np.all(c*c <= quadratic+TOL)
        assert np.all(quadratic <= c+TOL)
        Q.append(q)
        C.append(c)
    for i,j in combinations(range(len(dims)),2):
        val,U = np.linalg.eigh((Q[i]+Q[j])/2)
        assert val[-2]+val[-1] <= 1+TOL
        both = np.minimum(C[i],C[j])
        use = both > 1/sqrt(2)+TOL
        if use.any():
            assert np.all(abs(N[use]@U[:,-1]) >= both[use]-TOL)
    return np.array(C),np.array(Q)


def fit(axes,contrasts):
    """Nearest hull point by enumerating vertices, edges and triangles."""
    orient = np.sign(axes@axes[0])
    assert np.all(orient!=0)
    P = axes*(orient/contrasts)[:,None]
    assert np.min(P@P.T)>0
    best = np.inf
    u = None
    for k in range(1,4):
        for face in combinations(range(len(P)),k):
            B = P[list(face)]
            # KKT equations of the projection onto this affine span.
            H = np.block([[B@B.T,np.ones((k,1))],[np.ones((1,k)),np.zeros((1,1))]])
            v = np.linalg.lstsq(H,np.r_[np.zeros(k),1.],rcond=None)[0][:k]
            if v.min() < -1e-9:
                continue
            candidate = v@B
            if candidate@candidate < best:
                best = candidate@candidate
                u = candidate
    margin = sqrt(best)
    u = u/margin
    assert abs((P@u).min()-margin)<TOL
    return u,margin


def calibrated_example():
    # A channel measuring a hidden axis and copying that bit to many terminals.
    axis = units(np.array([2.,-3.,7.]))
    b = units(np.cross(axis,x))
    c = np.cross(axis,b)
    A = []
    for t in [0,.35,.96,2.7,3.91,4.73]:
        v = .91*axis+sqrt(1-.91**2)*(cos(t)*b+sin(t)*c)
        A.append(v*(-1 if t>2 else 1))
    A = np.array(A)
    u,margin = fit(A,np.abs(A@axis))
    assert abs(abs(u@axis)-1)<TOL
    assert abs(margin-1)<TOL
    print("Hidden unit axis recovered up to sign from six constraints")
    print("  positive-third-component fit",*(f"{v:.8f}" for v in u*np.sign(u[2])))
    # A demand beyond what the channel attained is infeasible for any channel.
    _,new = fit(A,np.full(len(A),.92))
    assert abs(new-.91/.92)<TOL
    print("  common contrast 0.91, margin %.9f; demand 0.92, margin %.9f"%(margin,new))


def isometries():
    V = np.zeros((4,2),complex)
    V[0,0]=1
    V[1:3,1]=1/sqrt(2)
    N = np.array([cos(a)*x+sin(a)*y for a in np.arange(36)*np.pi/36])
    c,Q = pair_check(V,(2,2),N)
    assert np.max(abs(c-1/sqrt(2)))<TOL
    assert np.max(abs(Q-np.diag([.5,.5,1/3])))<TOL
    print("Two-output equatorial copier, 36 axes, success %.9f"%((1+c.min())/2))
    count = high = 0
    for dims in [(2,2),(2,3),(2,2,2),(3,2,2,2)]:
        d = np.prod(dims)
        for i in range(20):
            N = units(rng.normal(size=(200,3)))
            G = rng.normal(size=(d,2))+1j*rng.normal(size=(d,2))
            if i%2==0:
                G *= .05/sqrt(d)
                G[0,0]+=1
                G[-1,1]+=1
            V = np.linalg.qr(G)[0]
            C,Q = pair_check(V,dims,N)
            redundant = np.sort(C,axis=0)[-2]
            good = np.where(redundant>1/sqrt(2)+1e-6)[0]
            if len(good):
                high+=len(good)
                use = good[:min(len(good),7)]
                u,margin = fit(N[use],redundant[use])
                assert margin>=1-TOL
            count+=1
    print(count,"seeded isometries,",count*len(N),"direction trials,",high,
          "above the redundant threshold")


def joint_check():
    # For a fair pair of predictions saturating the two-record boundary.
    for k in range(51):
        t = k/25-1
        a = ((1+t)*z+(1-t)*x)/2
        b = ((1+t)*z-(1-t)*x)/2
        E = {(s,r): ((1+s*r*t)*I+sigma(s*a+r*b))/4
             for s,r in product([1,-1],repeat=2)}
        assert np.max(abs(sum(E.values())-I))<TOL
        assert min(np.linalg.eigvalsh(g)[0] for g in E.values())>-TOL
        assert np.linalg.norm(sum(s*e for (s,r),e in E.items())-sigma(a))<TOL
        assert np.linalg.norm(sum(r*e for (s,r),e in E.items())-sigma(b))<TOL
        assert abs(1+(a@b)**2-a@a-b@b)<TOL
    print("51 sharp two-reader boundaries checked as explicit qubit POVMs")
    # Full many-observer support and the fixed-output geometric median witness.
    for n in range(2,8):
        S = np.array(list(product([-1.,1.],repeat=n)))
        for _ in range(15):
            H = rng.normal(size=(n,3))
            G = S@H
            h = np.max(np.linalg.norm(G,axis=1))
            pi = rng.random(len(S))
            pi /= pi.sum()
            R = units(rng.normal(size=(len(S),3)))
            R = (R - pi@R)/2
            assert np.linalg.norm(pi@R)<TOL
            A = S.T@(pi[:,None]*R)
            origin = rng.normal(size=3)
            assert np.sum(H*A) <= pi@np.linalg.norm(G-origin,axis=1)+TOL
            assert np.sum(H*A)<=h+TOL
            best = np.argmax(np.linalg.norm(G,axis=1))
            copied = S[best,:,None]*G[best]/h
            assert abs(np.sum(H*copied)-h)<TOL
    print("90 seeded support-plane and copied-axis equality checks")


def correlated_records():
    # A is the first qubit, followed by m readers with one common error.
    # Test the reduced channel on a Bell input, measuring the full trace norm.
    for m in range(1,8):
        dims = (2,)*(m+1)
        d = 2**m
        for e in (0., .001, .01, .1, .25, .5):
            V = np.zeros((2*d,2),complex)
            V[0,0],V[d-1,0] = sqrt(1-e),sqrt(e)
            V[d,1],V[-1,1] = sqrt(e),sqrt(1-e)
            for i in range(1,m+1):
                value = scores(marginal(V,dims,i),z)
                assert abs(value-(1-2*e))<TOL
            pair = V.reshape(2,d,2)
            image = pair[:,:,0] @ pair[:,:,1].conj().T
            zero = np.zeros_like(image)
            difference = np.block([[zero,image],[image.conj().T,zero]])/2
            assert abs(abs(np.linalg.eigvalsh(difference)).sum()-2*sqrt(e*(1-e)))<TOL
    print("42 correlated-record channels saturate the complementary bound")


def known_frequencies():
    # Fixed fair-input output law. One atom has mass >1/2, so its score
    # vector is the weighted geometric median, even for asymmetric laws.
    for m in range(2,7):
        S = np.array(list(product([-1.,1.],repeat=m)))
        pi = np.r_[.56,np.full(len(S)-1,.44/(len(S)-1))]
        H = rng.normal(size=(m,3))
        G = S@H
        offset = G-G[0]
        v = np.zeros_like(G)
        v[1:] = pi[1:,None]*units(offset[1:])
        v[0] = -v[1:].sum(axis=0)
        assert np.all(np.linalg.norm(v,axis=1)<=pi+TOL)
        E = np.array([p*I+sigma(a) for p,a in zip(pi,v)])
        assert np.min(np.linalg.eigvalsh(E))>-TOL
        assert np.linalg.norm(E.sum(axis=0)-I)<TOL
        assert abs(np.sum(H*(S.T@v))-pi@np.linalg.norm(offset,axis=1))<TOL
    print("5 asymmetric fixed-frequency designs achieve their geometric-median bound")


def reported_numbers():
    c = .98
    t = sqrt(2*c*c-1)
    print("At 99% success per test")
    print("  largest requested-axis separation %.6f degrees"%(2*degrees(acos(c))))
    print("  largest calibrated-axis separation %.6f degrees"%degrees(acos(t/(c*c))))
    print("  complementary channel distance bound %.9f"%sqrt(1-c*c))
    N = np.array([cos(a)*x+sin(a)*y for a in (0.,np.pi/3,2*np.pi/3)])
    S = np.array(list(product([-1.,1.],repeat=3)))
    assert abs(np.max(np.linalg.norm(S@N,axis=1))-2)<TOL
    print("Three planar lines, pair ceiling %.9f, joint ceiling %.9f"%
          ((1+cos(np.pi/6))/2,5/6))
    print("All assertions passed")


if __name__ == "__main__":
    calibrated_example()
    isometries()
    joint_check()
    correlated_records()
    known_frequencies()
    reported_numbers()
