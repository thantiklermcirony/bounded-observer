"""Direct two-time histories at T=1. Synthetic tests, no measurement data."""
from itertools import combinations
from math import pi, sin, cos, sqrt
import numpy as np
from scipy.linalg import block_diag

X = np.array([[0,1],[1,0]],complex)
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1.,-1.])
rng = np.random.default_rng(39603)
eps = 2.e-10


def bit(op, j, m):
    return np.kron(np.kron(np.eye(2**j),op),np.eye(2**(m-j-1)))


def comm(a,b):
    return a@b-b@a


def sample(d):
    return rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))


def faithful(d):
    w = sample(d)
    r = w @ w.conj().T
    return .93*r/np.trace(r)+.07*np.eye(d)/d


def unknown_basis(A,Q,D,rho):
    u = np.linalg.qr(sample(len(D)))[0]
    def move(a):
        return u @ a @ u.conj().T
    return list(map(move,A)),list(map(move,Q)),move(D),move(rho)


def unitary(H):
    assert np.max(abs(H-H.conj().T))<eps
    vals, vecs = np.linalg.eigh(H)
    return (vecs*np.exp(-1j*vals)) @ vecs.conj().T


def instrument(q):
    # Effects (I +/- q)/2, with positive square roots. Snap only roundoff
    # at exact projection eigenvalues to avoid a fictitious square-root tail.
    vals, vecs = np.linalg.eigh(q)
    assert np.max(abs(q-q.conj().T))<eps and np.max(abs(vals))<=1+eps
    e = (1+vals)/2
    e[abs(e)<1.e-13] = 0.
    e[abs(1-e)<1.e-13] = 1.
    return [(vecs*np.sqrt(x))@vecs.conj().T for x in (e,1-e)]


def history(M,U,rho):
    # Both outcomes at both times, including the first measurement back-action.
    table = np.zeros((2,2))
    for a in [0,1]:
        for b in [0,1]:
            K = M[b] @ U @ M[a]
            table[a,b] = (K @ rho @ K.conj().T).trace().real
    assert abs(table.sum()-1)<eps and np.min(table)>=-eps
    return table


def pair_prediction(a,b,rho,strength):
    C = (a@b+b@a)/2
    c, u = np.linalg.eigh(C)
    assert np.max(abs(c))<1+eps
    c = np.clip(c,-1,1)
    weights = (u.conj().T @ rho @ u).diagonal().real
    factors = np.cos(strength*np.sqrt(2+2*c))*np.cos(strength*np.sqrt(2-2*c))
    return (1.+weights@factors)/2


def protocol(A,Q,D,rho, compare_pairs=False):
    # Columns are the largest error among the settings in each group.
    m = len(A)
    assert len(Q)==m and m%2==0
    assert abs(np.trace(rho)-1)<eps and np.min(np.linalg.eigvalsh(rho))>=-eps
    M = list(map(instrument,Q))
    errors = [[] for _ in range(5)]
    U = unitary(D)
    for b in range(m):
        errors[0].append(1.-np.trace(history(M[b],U,rho)))
    for a in range(m):
        U = unitary(D+(pi/2)*A[a])
        for b in range(m):
            same = np.trace(history(M[b],U,rho))
            errors[1 if a==b else 2].append(same if a==b else 1.-same)
    for a,b in combinations(range(m),2):
        linked = a//2 == b//2
        strength = pi/sqrt(2.) if linked else pi/2
        U = unitary(D+strength*(A[a]+A[b]))
        same = np.trace(history(M[a],U,rho))
        errors[3 if linked else 4].append(1.-same if linked else same)
        if compare_pairs:
            assert abs(same-pair_prediction(A[a],A[b],rho,strength))<eps
    return np.array([max(group) for group in errors])


def row(name, errors, expected):
    assert np.max(abs(errors-np.array(expected)))<eps
    print(f"{name:24s} "+" ".join(f"{max(0.,x):.9f}" for x in errors))


def trials():
    print("T=1. Max failure probabilities over 26 settings per four-control experiment.")
    print("Columns: name, baseline repeat, own flip, other repeat, paired repeat, unpaired flip")
    A = [bit(P,i,2) for i in [0,1] for P in [X,Z]]
    Q = [bit(P,i,2) for i in [0,1] for P in [Z,X]]
    zero = np.zeros((4,4))
    rho = faithful(4)
    row("Pauli in random basis",protocol(*unknown_basis(A,Q,zero,rho),True),0.)
    # A hidden qubit changes which questions commute without changing the controls.
    AH = [np.kron(a,np.eye(2)) for a in A]
    QH = [np.kron(q,s) for q,s in zip(Q,[Z,X,X,Y])]
    assert np.linalg.norm(comm(QH[0],QH[1]))<eps
    assert np.linalg.norm(comm(QH[0],QH[2]))>1.
    DH = np.kron(np.eye(4),.31*np.eye(2)+pi*(np.eye(2)+X))
    rh = faithful(8)
    rr = rh.reshape(4,2,4,2)
    corr = np.linalg.norm(rh-np.kron(np.trace(rr,axis1=1,axis2=3),np.trace(rr,axis1=0,axis2=2)))
    assert corr>.05 and np.min(np.linalg.eigvalsh(rh))>0
    assert np.linalg.norm(comm(DH,QH[0]))>1 and np.linalg.norm(comm(DH,rh))>.01
    row("hidden revival",protocol(*unknown_basis(AH,QH,DH,rh),True),0.)
    # Direct Lueders histories with all question contrasts reduced by v.
    for v in [.75,.995]:
        row(f"Lueders v={v}",protocol(*unknown_basis(AH,[v*q for q in QH],DH,rh)),
            (1-v*v)/2)
    # The no-kick wait alone can miss a drift not commuting with the controls.
    Dbad = pi*(np.eye(4)+bit(Z,0,2))
    rms = protocol(A,Q,Dbad,rho)
    assert abs(rms[0])<eps and rms[1]>.5
    print(f"{'bad drift revival':24s} "+" ".join(f"{max(0.,x):.9f}" for x in rms))
    # Four independent commuting flips and four mutually anticommuting flips.
    axes = [bit(Z,i,4) for i in range(4)]
    flips = [bit(X,i,4) for i in range(4)]
    cliff = [a.copy() for a in flips]
    for i in range(4):
        for j in range(i):
            cliff[i] = axes[j] @ cliff[i]
    rc = faithful(16)
    row("independent flips",protocol(flips,axes,np.zeros((16,16)),rc,True),
        [0,0,0,sin(pi/sqrt(2))**2,0])
    row("all anticommuting",protocol(cliff,axes,np.zeros((16,16)),rc,True),
        [0,0,0,0,(1+cos(pi/sqrt(2))**2)/2])
    # Out-of-model controls: without the norm bound the rotations can wrap.
    row("norm 3 (excluded)",protocol([3*a for a in A],Q,zero,rho),0.)
    # A direct sum with a one-dimensional inert sector violates divisibility.
    a5 = [block_diag(a,0.) for a in A]
    q5 = [block_diag(q,1.) for q in Q]
    D5 = block_diag(zero,1.37)
    for w in [0.,1.e-6,.15]:
        state = block_diag((1.-w)*rho,w)
        row(f"inert sector w={w}",protocol(*unknown_basis(a5,q5,D5,state)),[0,w,0,0,w])
    print(f"Hidden example: min state eigenvalue {np.linalg.eigvalsh(rh)[0]:.7f}, "
          f"Frobenius distance from product of marginals {corr:.7f}")
    print("Its first conjugate questions commute while questions 1 and 3 anticommute.")
    print("The w=0 test drops faithfulness. The norm-3 test drops the control bound.")


def scan():
    # Controls flip distinct sign bits, with an extra two-dimensional factor.
    # C=(AB+BA)/2 equals cos(alpha) X1 X2, so C^2 is scalar.
    A = np.kron(np.kron(X,np.eye(2)),Z)
    q = bit(Z,0,3)
    r = bit(Z,1,3)
    rho = faithful(8)
    M = instrument(q)
    print("Angle in degrees, C squared, failure of paired repeat, failure of unpaired flip")
    for deg in [0,.1,1,15,30,45,60,75,89,89.9,90]:
        a = pi*deg/180.
        B = np.kron(np.kron(np.eye(2),X),cos(a)*Z+sin(a)*X)
        C = (A@B+B@A)/2
        t = cos(a)**2
        assert np.linalg.norm(C@C-t*np.eye(8))<eps
        for control,flip,keep in [(A,q,r),(B,r,q)]:
            U = unitary((pi/2)*control)
            assert np.trace(history(instrument(flip),U,rho))<eps
            assert abs(1.-np.trace(history(instrument(keep),U,rho)))<eps
        errors = []
        for strength,repeat in [(pi/sqrt(2.),True),(pi/2,False)]:
            same = np.trace(history(M,unitary(strength*(A+B)),rho))
            assert abs(same-pair_prediction(A,B,rho,strength))<eps
            errors.append(1.-same if repeat else same)
        e1,e2 = errors
        assert t/2-eps<=e1<=pi**2*t/4+eps
        assert (1-t)/2-eps<=e2<=pi**2*(1-t)/4+eps
        print(f"{deg:4.1f} {t:.9f} {max(0.,e1):.9f} {max(0.,e2):.9f}")
    # Non-scalar C squared, including coherent states across the sectors.
    a16 = block_diag(A,A)
    b16 = block_diag(np.kron(np.kron(np.eye(2),X),X),bit(X,1,3))
    q16 = block_diag(q,q)
    rho16 = faithful(16)
    C = (a16@b16+b16@a16)/2
    assert np.linalg.norm(C@C-.5*np.eye(16))>1.
    weight = np.trace(rho16[:8,:8]).real
    for strength,expected in [(pi/sqrt(2.),weight+(1-weight)*cos(pi/sqrt(2.))**2),
                              (pi/2,weight*(1+cos(pi/sqrt(2.))**2)/2)]:
        same = np.trace(history(instrument(q16),unitary(strength*(a16+b16)),rho16))
        assert abs(same-pair_prediction(a16,b16,rho16,strength))<eps
        assert abs(same-expected)<eps
    print("Two-time history and spectral calculations agree, including a mixed-angle direct sum.")


if __name__=="__main__":
    trials()
    scan()
