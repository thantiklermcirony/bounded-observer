"""R437. Synthetic finite unitary comparisons. Python 3.11.9 and NumPy.
The independent kernel recursion uses only A-B and the good branch Ag.
Probabilities are calculated by iterating the actual quiet Kraus map.
"""
from fractions import Fraction as F
import numpy as np


TOL = 3e-11


def check(x, y):
    np.testing.assert_allclose(x, y, atol=TOL, rtol=TOL)


def adj(A):
    return A.conj().T


def blocks(C, D):
    out = np.zeros((len(C)+len(D),)*2, dtype=complex)
    out[:len(C),:len(C)] = C
    out[len(C):,len(C):] = D
    return out


def conjugate(U, X):
    return U @ X @ adj(U)


def rng_unitary(rng, n):
    M = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    Q,R = np.linalg.qr(M)
    return Q*(np.diag(R)/abs(np.diag(R)))


def newton(power_sums):
    # Coefficients of product_i (1 + z lambda_i) via Newton's identities.
    e = [1]
    for k in range(1,len(power_sums)+1):
        e.append(sum((-1)**(j-1)*e[k-j]*power_sums[j-1] for j in range(1,k+1))/k)
    return e


def check_moments(D, positive):
    """Rank r supplied independently. In exact arithmetic e_r is the
    product of r positive eigenvalues in (0,1], hence at most the smallest.
    This uses traces of matrix powers, not just scalar survival frequencies.
    """
    n, r = len(D), len(positive)
    powers = []
    term = np.eye(n)
    for _ in range(n):
        term = term @ D
        powers.append(np.trace(term).real)
    coeff = newton(powers)
    check(coeff[r], np.prod(positive))
    if r < n:
        check(coeff[r+1:], np.zeros(n-r))
    if r:
        assert coeff[r] <= positive[0]+TOL


def verify(name, A, B, controls, target, depths=None):
    n = len(A)
    E = np.eye(n)
    check(controls[0], E)
    for C in (A,B,*controls):
        check(adj(C)@C,E)
    count = len(controls)
    K = [(A+B)@g/2 for g in controls]
    noisy = [(A-B)@g/2 for g in controls]

    def forward(X):
        return sum(conjugate(k,X) for k in K)/count

    def dual(X):
        return sum(conjugate(adj(k),X) for k in K)/count

    loss = sum(adj(k)@k for k in noisy)/count
    check(loss+dual(E), E)
    direct = E
    D = np.zeros_like(A)
    spaces, defects, sizes = [E], [D], [n]
    for j in range(1,n+2):
        # Null space from good trajectories, not from small eigenvalues of D.
        C = np.vstack([(A-B)@g for g in controls]+[(E-spaces[-1])@A@g for g in controls])
        _,sv,Vh = np.linalg.svd(C, full_matrices=False)
        V = adj(Vh[sv < 1e-10])
        P = V @ adj(V)
        check(spaces[-1]@P, P)
        spaces.append(P)
        sizes.append(V.shape[1])
        # Two independent evaluations of I - (T*)^j(I).
        direct = dual(direct)
        old = D
        D = loss+dual(D)
        check(E-direct,D)
        check(D,adj(D))
        assert np.linalg.eigvalsh(D-old)[0] >= -TOL
        lam, Q = np.linalg.eigh(D)
        assert lam[-1] <= 1+TOL and lam[0] >= -TOL
        Z = Q[:,lam < 1e-13]
        check(Z @ adj(Z), P)
        defects.append(D)
    first = next(j for j in range(n+1) if sizes[j] == sizes[j+1])
    assert all(r == sizes[first] for r in sizes[first:])
    P = spaces[first]
    check(P,target)
    check(A@P,B@P)
    for C in (A,B,*controls):
        check(P@C,C@P)
    check(forward(P),P)
    check(dual(P),P)
    plateau = sizes[first]/n
    # Test all stable block lengths from the first positive one through n.
    bounds = []
    if first == 0:
        assert sizes[first] == n
    for b in range(max(1,first),n+1):
        positive = np.linalg.eigvalsh(defects[b])[sizes[first]:]
        check_moments(defects[b],positive)
        if len(positive):
            delta = min(1.,positive[0])
            assert delta > 0
            bounds.append((b,delta))
            assert np.linalg.eigvalsh(defects[b]-delta*(E-P))[0] >= -TOL
    state = E/n
    quiet = []
    for visit in range(6*n+1):
        check(P@state@P,P/n)
        val = np.trace(state).real
        assert plateau-TOL <= val <= 1+TOL
        if visit <= n+1:
            check(val,1-np.trace(defects[visit]).real/n)
        for b,delta in bounds:
            upper = (1-plateau)*(1-delta)**(visit//b)
            assert val-plateau <= upper+TOL
        quiet.append(val)
        state = forward(state)
    if depths is not None:
        check(quiet, [depths(j) for j in range(len(quiet))])
    report = f"{bounds[0][1]:.6e}" if bounds else "none"
    print(f"{name:20s} {n:2d}     {first:2d}    {plateau:.6f}    {report}")
    return first, np.array(quiet), (bounds[0][1] if bounds else None)


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = np.random.default_rng(437)
    two, three = np.eye(2), np.eye(3)
    zero = np.zeros((2,2))
    flip = np.array([[0.,1.],[1.,0.]])
    phase = np.diag([1.,-1.])
    dark = np.diag([1.,0.])
    print("Uniform launch. First stabilization depth and first stable positive gap.")
    print("model                 N   depth    plateau     gap")
    A, B, g = (rng_unitary(rng,3) for _ in range(3))
    assert np.linalg.norm(A@g-g@A) > .1
    verify("all dark",A,A,[three,g],three,lambda j:1.)
    verify("complex controls",A,B,[three,g,rng_unitary(rng,3)],0*three)

    # Embed an exact dark summand in a basis mixing all five coordinates.
    # The other summand needs two tests to remove its last dark vector.
    shift = np.roll(three,1,axis=0)
    mark = np.diag([-1.,1.,1.])
    perm = three[[1,0,2]]
    rot = rng_unitary(rng,5)
    active = rng_unitary(rng,2)
    a = conjugate(rot,blocks(active,shift))
    b = conjugate(rot,blocks(active,shift@mark))
    ctrl = conjugate(rot,blocks(rng_unitary(rng,2),perm))
    expected = conjugate(rot,blocks(two,0*three))
    # In the three-state sector the surviving populations evolve by
    # (x,y,z) -> (z,0,(x+y)/2). Every two trials halve the surviving sum.
    def rotated(j):
        return (2+(2 if j%2 else 3)*.5**(j//2))/5
    depth, vals, _ = verify("rotated dark block",a,b,[np.eye(5),ctrl],expected,rotated)
    assert depth == 2
    assert vals[-1] > 2/5

    verify("identity control",two,phase,[two],dark,lambda j: .5 if j else 1.)
    verify("add a flip",two,phase,[two,flip],zero,lambda j: .5**j)

    # Cayley rotation. The extra control couples the previously hidden label
    # very weakly, yet destroys its infinite-time plateau altogether.
    L = 100000
    rot = np.array([[L*L-1,-2*L],[2*L,L*L-1]],float)/(L*L+1)
    gap = F(1,L*L+1)
    stay = 1-F(2*L*L,(L*L+1)**2)
    # Exact moment alternative for the two eigenvalues gap, 1-gap.
    e = newton([F(1),gap**2+(1-gap)**2])
    assert e[2] == gap*(1-gap) < gap
    _, values, numerical = verify("weak activation",two,phase,[two,rot],zero,
                                   lambda j: float(stay**(j-1)/2) if j else 1.)
    assert abs(numerical/float(gap)-1) < 1e-7
    assert values[-1] > .49999999
    for n in (2,3,5,8):
        # The shift visits one fresh sign mark on each step up to n.
        E = np.eye(n)
        shift = np.roll(E,1,axis=0)
        Z = E.copy()
        Z[0,0] = -1
        depth, _, gap_shift = verify("cycle and mark",shift,shift@Z,[E],0*E,
                                      lambda j: max(0.,1-j/n))
        assert depth == n
        check(gap_shift,1.)
    print("Weak activation, exact gap",gap,"and plateau zero.")
    print("Quiet after twelve visits",f"{values[-1]:.10f}","versus 0.5000000000 without activation.")
    print("All kernel, central projection, Newton product and block-tail checks passed.")


if __name__ == "__main__":
    main()
