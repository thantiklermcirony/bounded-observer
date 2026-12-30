"""R440. Numerical Weyl repair, unnormalized Frobenius norms.
Python 3.11.9 and NumPy. Synthetic fixtures only. Small tolerances for
roundoff in eigenvalue grouping and integer boundaries are not a verified
interval implementation. The tested noncommutative words include adjoints.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"
from math import pi,sin,sqrt
import numpy as np


def adj(A):
    return A.conj().T


def norm(A):
    return np.linalg.norm(A)


def check(x,y):
    np.testing.assert_allclose(x,y,atol=2e-9,rtol=2e-9)


def below(x,y):
    assert x <= y+2e-9*(1+y), (x,y)


def unitary(V):
    check(adj(V)@V,np.eye(len(V)))


def random_unitary(n,rng):
    M = rng.standard_normal((n,n))+1j*rng.standard_normal((n,n))
    Q,R = np.linalg.qr(M)
    return Q*(np.diag(R)/abs(np.diag(R)))


def spectral(V):
    """Diagonalize commuting Hermitian parts, resolving cosine collisions."""
    H = (V+adj(V))/2
    J = (V-adj(V))/(2j)
    u,Q = np.linalg.eigh(H)
    for idx in np.split(np.arange(len(V)),np.where(np.diff(u)>1e-9)[0]+1):
        if len(idx)>1:
            W = Q[:,idx]
            _,P = np.linalg.eigh(adj(W)@J@W)
            Q[:,idx] = W@P
    theta = np.angle(np.diag(adj(Q)@V@Q))
    theta[abs(theta+pi)<1e-10] = pi
    check((Q*np.exp(1j*theta))@adj(Q),V)
    return Q,theta


def correct(Z,U,d):
    N = len(Z)
    E = np.eye(N)
    power = np.linalg.matrix_power
    unitary(Z)
    unitary(U)
    w = np.exp(2j*pi/d)
    g = 2*sin(pi/d)
    p = norm(power(Z,d)-E)
    q = norm(power(U,d)-E)
    error = norm(Z@U-w*U@Z)
    z = pi*p/(2*d)
    t = ((error+2*z)/g)**2

    Q,theta = spectral(Z)
    labels = np.floor(theta*d/(2*pi)+.5+1e-12).astype(int)%d
    Z1 = np.diag(w**labels)
    Zr = adj(Q)@Z@Q
    Ur = adj(Q)@U@Q
    # The slightly sharper scalar rounding constant is attained at a tie.
    below(norm(Zr-Z1),sin(pi/(2*d))*p)
    below(norm(Zr-Z1),z)
    wrong = (labels[:,None]-labels[None,:]-1)%d != 0
    leakage = norm(Ur[wrong])**2
    below(leakage,t)
    lists = [np.flatnonzero(labels==j).tolist() for j in range(d)]
    keep = min(map(len,lists))
    a = N-d*keep
    assert a <= (d-1)*int(np.floor(t+1e-9))
    size,k = divmod(N,d)
    below(min(k,d-k),t)
    reserve = [index for group in lists for index in group[keep:]]
    assert len(reserve) == a
    groups = [group[:keep] for group in lists]
    new = labels.copy()
    for j,group in enumerate(groups):
        for _ in range(size-keep):
            index = reserve.pop()
            group.append(index)
            new[index] = j
    assert len(reserve) == k
    Z0 = np.diag(w**new)
    z_bound = z+2*sqrt(a)
    below(norm(Zr-Z0),z_bound)

    V = np.zeros((N,N),complex)
    forbidden = np.ones((N,N),bool)
    missing = 0.
    for inputs,outputs in (list(zip(groups,groups[1:]+groups[:1]))+[(reserve,reserve)]):
        if not inputs:
            continue
        block = np.ix_(outputs,inputs)
        L,s,R = np.linalg.svd(Ur[block])
        V[block] = L@R
        forbidden[block] = False
        missing += sum(1-s)
    unitary(V)
    off = norm(Ur[forbidden])**2
    below(off,leakage+2*a)
    check(norm(V-Ur)**2,2*missing)
    below(norm(V-Ur)**2,2*off)
    bound = sqrt(2*(t+2*a))
    below(norm(V-Ur),bound)

    Y = power(V,d)
    W,angles = spectral(Y)
    root = (W*np.exp(-1j*angles/d))@adj(W)
    U0 = V@root
    unitary(U0)
    check(power(U0,d),E)
    check(power(Z0,d),E)
    below(norm(U0-V),sin(pi/(2*d))*norm(Y-E))
    below(norm(Y-E),d*norm(V-Ur)+q)
    u_bound = (1+pi/2)*bound+pi*q/(2*d)
    below(norm(Ur-U0),u_bound)
    # Weyl relation only on complete groups. The leftover block is isolated.
    P = E.copy()
    P[reserve,reserve] = 0.
    check(P@U0,U0@P)
    check(P@Z0,Z0@P)
    check((Z0@U0-w*U0@Z0)@P,0.)
    back = lambda A: Q@A@adj(Q)
    return back(Z0),back(U0),back(P),z_bound,u_bound,a,t,norm(V-Ur),bound


def word_check(Z,U,repaired,code,rho):
    Z0,U0,P,z_bound,u_bound = repaired[:5]
    N = len(Z)
    F = np.eye(N)
    G = F.copy()
    budget = 0.
    for j in code:
        F = (Z,U,adj(Z),adj(U))[j]@F
        G = (Z0,U0,adj(Z0),adj(U0))[j]@G
        budget += z_bound if j%2==0 else u_bound
    below(norm(F-G),budget)
    check(np.trace(rho),1.)
    eig = np.linalg.eigvalsh(rho)
    assert min(eig) > -1e-10
    kappa = N*max(eig)
    # Bound on return and trace distance of evolved bounded-density states.
    bound = sqrt(kappa/N)*budget
    below(abs(np.trace(rho@(F-G))),min(2.,bound))
    dist = abs(np.linalg.eigvalsh(F@rho@adj(F)-G@rho@adj(G))).sum()/2
    below(dist,min(1.,bound))
    # Normalized trace on the complete sector after dropping its complement.
    if np.trace(P).real > .5:
        k = N-round(np.trace(P).real)
        below(abs(np.trace(F)/N-np.trace(P@G)/(N-k)),budget/sqrt(N)+2*k/N)
    return dist


def ideal(d):
    return np.diag(np.exp(2j*pi*np.arange(d)/d)),np.roll(np.eye(d),1,axis=0)


def fixtures():
    rng = np.random.default_rng(4402)
    tests = words = 0
    for d in (2,3,4,5,7):
        for N in (d-1,d,2*d,3*d+1,4*d-1):
            labs = rng.integers(d,size=N)
            Q = random_unitary(N,rng)
            Z = (Q*np.exp(2j*pi*labs/d+1j*rng.normal(size=N)*.012))@adj(Q)
            U = random_unitary(N,rng)
            repaired = correct(Z,U,d)
            R = random_unitary(N,rng)[:,:max(1,N//2)]
            state = R@adj(R)/R.shape[1]
            for n in (1,13,101):
                word_check(Z,U,repaired,rng.integers(4,size=n),state)
                words += 1
            tests += 1
        clock,shift = ideal(d)
        # Tiny dense perturbations in different bases. The bounds here
        # are nonvacuous even for a 101-letter noncommutative word.
        N = 2*d
        Q = random_unitary(N,rng)
        def perturb(A):
            R = random_unitary(N,rng)
            noise = (R*np.exp(1j*rng.uniform(-1e-5,1e-5,N)))@adj(R)
            return noise@Q@np.kron(A,np.eye(2))@adj(Q)
        Z,U = perturb(clock),perturb(shift)
        repaired = correct(Z,U,d)
        assert repaired[5] == 0 and 0 < repaired[6] < 1
        assert 101*max(repaired[3:5])/sqrt(d) < .1
        R = random_unitary(N,rng)[:,:d]
        word_check(Z,U,repaired,rng.integers(4,size=101),R@adj(R)/d)
        tests += 1
        words += 1
        # At this tie both period roundings attain the sine constant.
        phase = np.exp(1j*pi/d)
        repaired = correct(phase*clock,phase*shift,d)
        check(norm(repaired[0]-phase*clock),2*sqrt(d)*sin(pi/(2*d)))
        check(norm(repaired[1]-phase*shift),2*sqrt(d)*sin(pi/(2*d)))
        # Zero successor blocks attain the factor two in the squared polar cost.
        repaired = correct(clock,np.eye(d),d)
        check(repaired[-2],repaired[-1])
        # Missing one root. A single jump by two costs exactly g.
        repaired = correct(clock[:-1,:-1],np.roll(np.eye(d-1),1,axis=0),d)
        assert repaired[5] == d-1
        check(repaired[6],1.)
    print(tests,"dense pairs and",words,"bounded-state words passed.")
    print("Five near-ideal pairs had t < 1 and certified 101-letter distance < 0.1.")
    print("Five orders attained the count bound, squared polar factor two and sine rounding factor.")


def long_words():
    # Small opposite scalar biases in the two multiplicity blocks.
    d,L = 3,1024
    clock,shift = ideal(d)
    Z = np.kron(np.eye(2),clock)
    angle = pi/(2*L)
    U = np.kron(np.diag(np.exp(1j*np.array([angle,-angle]))),shift)
    rho = np.kron(np.ones((2,2))/2,np.eye(d)/d)
    repaired = correct(Z,U,d)
    check(repaired[1],np.kron(np.eye(2),shift))
    print("Long word on a state with N times largest eigenvalue equal to two")
    print("length    trace distance    perturbation bound")
    for n in (1,16,128,L):
        dist = word_check(Z,U,repaired,[1]*n,rho)
        check(dist,abs(sin(n*angle)))
        print(f"{n:5d}      {dist:.8f}        {n*repaired[4]/sqrt(d):.8f}")


def rare():
    # Good qubit blocks anticommute. One bad two-dimensional block commutes.
    Z,U = ideal(2)
    blocks = 16
    N = 2*blocks
    Z,U = np.kron(np.eye(blocks),Z),np.kron(np.eye(blocks),U)
    Z[-2:,-2:] = U[-2:,-2:] = np.eye(2)
    repaired = correct(Z,U,2)
    check(repaired[2],np.eye(N))
    check(norm(Z@U+U@Z)/sqrt(N),2/sqrt(blocks))
    # The commutator word has opposite signs across the two sectors.
    probe = (np.eye(N)[:,0]+np.eye(N)[:,-1])/sqrt(2)
    dist = word_check(Z,U,repaired,[3,2,1,0],np.outer(probe,probe))
    check(dist,1.)
    print("One exceptional block among M. Normalized defect 2/sqrt(M).")
    print("At M=16 a coherent superposition across blocks gives trace distance 1.")
    print("The same contrast persists for every M >= 2 while the normalized defect vanishes.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    fixtures()
    long_words()
    rare()
