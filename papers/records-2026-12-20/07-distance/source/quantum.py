"""Three-qubit reversible example from echo costs alone.

tau = 0,...,m-1 dates the reference windows. The shifted windows use
tau = 1,...,m. Binary probabilities denote exact Born means simulated
in floating point, without shot noise. This is a synthetic test.
"""
from itertools import product
import csv
import numpy as np


P = np.array([[[1,0],[0,1]], [[0,1],[1,0]],
              [[0,-1j],[1j,0]], [[1,0],[0,-1]]], complex)
I, X, Y, Z = P
LABELS = np.array(list(product(range(4), repeat=3)))


def tensor(a,b,c):
    return np.kron(np.kron(a,b),c)


def basis():
    # Each of the four sign triples has product +1.
    signs = np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    single = (I + np.einsum("jk,kab->jab", signs/np.sqrt(3),P[1:]))/2
    rho = np.stack([tensor(*single[t]) for t in LABELS])
    pauli = np.stack([tensor(*P[t]) for t in LABELS])
    return rho, pauli


def read(X,Y):
    # Columns are observables, rows are preparations.
    values = np.einsum("iab,jba->ij",X,Y)
    assert np.max(abs(values.imag)) < 1.e-11
    return values.real


def make(seed=31):
    rng = np.random.default_rng(seed)
    def local():
        axis = rng.normal(size=3)
        axis /= np.linalg.norm(axis)
        angle = rng.uniform(.3,1.4)
        return np.cos(angle)*I - 1j*np.sin(angle)*np.einsum("k,kij->ij",axis,P[1:])
    # Independent local turns followed by two commuting ZZ phase gates.
    angles = [.31,.47]
    phase = angles[0]*tensor(Z,Z,I) + angles[1]*tensor(I,Z,Z)
    U = np.diag(np.exp(-1j*np.diag(phase))) @ tensor(local(),local(),local())
    assert np.max(abs(U.conj().T@U-np.eye(8))) < 1.e-13
    effects = []
    for _ in range(8):
        Q,_ = np.linalg.qr(rng.normal(size=(8,4))+1j*rng.normal(size=(8,4)))
        effects.append(Q@Q.conj().T)
    return U, np.stack(effects), angles


def windows(rho,U,effects,m=64):
    table = []
    for t in range(m+1):
        table.append(read(rho,effects))
        rho = U@rho@U.conj().T
    out = np.stack(table,axis=1)
    assert 0 <= out.min() and out.max() <= 1
    return out


def costs(table):
    initial = table[:,:-1,:].reshape(len(table),-1)
    shifted = table[:,1:,:].reshape(len(table),-1)
    def square(a,b):
        return np.array([np.sum((row-b)**2,axis=1) for row in a])
    return square(initial,initial), square(shifted,initial)


def dimension(D):
    # -J D J/2 is the Gram matrix of centered records.
    J = np.eye(len(D))-1/len(D)
    gram = -J@D@J/2
    vals = np.linalg.eigvalsh((gram+gram.T)/2)
    return int(np.sum(vals > 1.e-11*vals[-1])),vals


def recover(D,E):
    # No state, labels, gate, amplitudes or probability table passed here.
    rank,_ = dimension(D)
    if rank != len(D)-1:
        return None
    def rows(A):
        return np.column_stack((np.ones(len(D)),A[:,1:]-A[:,0:1]))
    return np.linalg.solve(rows(D).T, rows(E).T).T


def influence(T,coords):
    # coords[i,b]=Tr(rho_i sigma_b). Column b of M is the Pauli expansion
    # of the back-propagated output observable sigma_b in the input basis.
    M = np.linalg.solve(coords,T@coords)
    degree = np.sum(LABELS!=0,axis=1)
    strength = np.zeros((3,3))
    for source,target in product(range(3),repeat=2):
        rows = LABELS[:,source]!=0
        cols = (degree==1)&(LABELS[:,target]!=0)
        strength[source,target] = np.linalg.norm(M[np.ix_(rows,cols)])/np.sqrt(3)
    return strength



def intertwiner(D,E,coords,pauli):
    J = np.eye(64)-np.ones((64,64))/64
    Bplus = np.linalg.pinv(coords[:,1:])
    A = Bplus@J
    C = -A@D@A.T/2
    H = -A@E@A.T/2
    # Restrict to independent input columns by a common orthonormal
    # linear combination. Identity shifts are removed by J.
    C = (C+C.T)/2
    vals,Q = np.linalg.eigh(C)
    Q = Q[:,vals>1.e-11*vals[-1]]
    X = np.einsum("ak,aij->kij",C@Q,pauli[1:])
    Y = np.einsum("ak,aij->kij",H@Q,pauli[1:])
    eye = np.eye(8)
    # C-order vectorization gives XU−UY = (X⊗I−I⊗Yᵀ) vec(U).
    system = np.vstack([np.kron(x,eye)-np.kron(eye,y.T) for x,y in zip(X,Y)])
    _,s,Vh = np.linalg.svd(system,full_matrices=False)
    nullity = int(np.sum(s < s[0]*1.e-10))
    if nullity != 1:
        return nullity, s[-nullity-1]/s[0], None
    return nullity,s[-2]/s[0],Vh[-1].conj().reshape(8,8)*np.sqrt(8)



def action_coefficients(U,rho,pauli,coords):
    return np.linalg.solve(coords.T,read(U@rho@U.conj().T,pauli).T).T


def single_effect(table,rho,pauli,coords,U,effects,reference):
    # Each observer is processed separately. Observer 1 uses a distinct
    # projector and an asymmetric bit channel: false positive probability
    # .17, true positive probability .74. These are mean probabilities.
    receivers = [effects[0:1],.17*np.eye(8)+.57*effects[1:2]]
    target = action_coefficients(U,rho,pauli,coords)
    with open("oneport.csv","w",newline="") as output:
        writer = csv.writer(output)
        writer.writerow(["observer","source","comparison","within","shifted","recovered",
                         "coefficient_error","row_signal_error"])
        for i,F in enumerate(receivers):
            data = table[:,:4,:1] if i==0 else windows(rho,U,F,m=3)
            recovered = None
            for m in (1,2,3):
                D,E = costs(data[:,:m+1,:])
                n,gap,V = intertwiner(D,E,coords,pauli)
                print("one effect",i,"window",m,"affine rank",dimension(D)[0],
                      "complex nullity",n,"relative gap",format(gap,".8g"))
                assert n=={1:32,2:4,3:1}[m]
                assert dimension(D)[0]==m and recover(D,E) is None
                if V is None:
                    continue
                assert recovered is None
                recovered = m
                c = np.vdot(U,V)
                error = np.max(abs(V-U*c/abs(c)))
                assert error<1.e-10
                assert np.max(abs(V.conj().T@V-np.eye(8)))<1.e-10
                weights = action_coefficients(V,rho,pauli,coords)
                assert np.max(abs(weights-target))<1.e-10
                row_err = np.max(abs(weights@data[:,:m,0]-data[:,1:m+1,0]),axis=1)
                assert row_err.max()<1.e-10
                strengths = influence(weights,coords)
                assert np.max(abs(strengths-reference))<1.e-10
                print("phase-adjusted max gate error",format(error,".8g"),
                      "signal error",format(row_err.max(),".8g"))
                print("recovered one-tick influence",strengths,sep="\n")
                for a,b in product(range(64),repeat=2):
                    writer.writerow([i,a,b,D[a,b],E[a,b],weights[a,b],
                                     weights[a,b]-target[a,b],row_err[a]])
            assert recovered==3
            # At m=2, build a different update with identical probabilities
            # for every preparation at ticks 0,1,2. The squared difference
            # of two projections commutes with both. The common bit channel
            # only rescales that squared difference.
            diff = F[0] - U.conj().T@F[0]@U
            vals,W = np.linalg.eigh(diff@diff)
            twist = (W*np.exp(2j*vals))@W.conj().T
            rival = twist@U
            alternative = windows(rho,rival,F,m=3)
            early = np.max(abs(data[:,:3]-alternative[:,:3]))
            late = np.max(abs(data[:,3]-alternative[:,3]))
            assert early<1.e-12 and late>.001
            alt_weights = action_coefficients(rival,rho,pauli,coords)
            shortcut = influence(alt_weights,coords)[0,2]
            assert shortcut>.01
            print("rival 0->2",format(shortcut,".8g"),
                  "max gap through tick 2",format(early,".8g"),
                  "gap at tick 3",format(late,".8g"))


def run():
    rho,pauli = basis()
    coords = read(rho,pauli)
    U,effects,angles = make()
    table = windows(rho,U,effects)
    print("64 product preparations, 8 binary effects, 64 times per window")
    for n in (1,6,7,8):
        D,E = costs(table[:,:,:n])
        rank,ev = dimension(D)
        print("effects",n,"affine rank",rank,"minimum active Gram eigenvalue",ev[-rank])
        assert rank==min(56+n,63)
        if n<7: assert recover(D,E) is None
    T = recover(D,E)
    assert T is not None
    action = np.einsum("ij,jab->iab",T,rho)
    truth = U@rho@U.conj().T
    error = np.max(abs(action-truth))
    print("max density entry error",error,"min/max signed weight",T.min(),T.max())
    print("max row sum error",np.max(abs(T.sum(axis=1)-1)))
    print("relative smallest active Gram eigenvalue",ev[-rank]/ev[-1])
    s1,s2 = influence(T,coords), influence(T@T,coords)
    print("influence rows=input sites, columns=output sites")
    print("one tick",s1,sep="\n")
    print("two ticks",s2,sep="\n")
    assert error<1.e-10 and np.max(abs(T.sum(axis=1)-1))<1.e-10
    assert T.min()<0
    expected = np.eye(3)
    for i,angle in enumerate(angles):
        expected[i,i+1]=expected[i+1,i]=np.sqrt(2/3)*abs(np.sin(2*angle))
    assert np.max(abs(s1-expected))<1.e-10
    assert min(s2[0,2],s2[2,0])>.2
    # Independent preparations, including entangled states, never used in D,E.
    rng = np.random.default_rng(313)
    psi = rng.normal(size=(32,8))+1j*rng.normal(size=(32,8))
    psi /= np.linalg.norm(psi,axis=1)[:,None]
    tests = psi[:,:,None]*psi[:,None,:].conj()
    W = np.linalg.solve(coords.T,read(tests,pauli).T).T
    prediction = np.einsum("ij,jab->iab",W@T,rho)
    check = np.max(abs(prediction-U@tests@U.conj().T))
    assert check<1.e-10
    print("32 held-out states: max density entry error",check)
    # The full transfer on Pauli coordinates is orthogonal here because
    # the target dynamics is a unitary conjugation.
    M = np.linalg.solve(coords,T@coords)
    assert np.max(abs(M.T@M-np.eye(64)))<1.e-10
    with open("quantum.csv","w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["source","comparison","within","shifted","recovered"])
        for i,j in product(range(64),repeat=2):
            writer.writerow([i,j,D[i,j],E[i,j],T[i,j]])
    single_effect(table,rho,pauli,coords,U,effects,s1)
    print("PASS  Affine and unitary inversion, Pauli support, held-out states and two-tick rivals.")


if __name__=="__main__":
    if not __debug__: raise RuntimeError("Enable assertions")
    run()
