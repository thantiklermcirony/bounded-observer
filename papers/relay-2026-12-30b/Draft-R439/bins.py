"""R439. Finite reversible binning of Pauli error histories.
Python 3.11.9 and NumPy. All histories are enumerated with integer masses.
The small menu checks also exhaust the random permutation law. The larger
fixtures test preselected witnesses only, not every possible permutation.
"""
from itertools import permutations, product
from math import factorial, sqrt
import numpy as np

P = np.array([4,3,2,1],dtype=np.int64)  # I, X, Z, Y in tenths.
I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Z = np.diag([1.,-1.])
Y = 1j*X@Z
PAULI = (I,X,Z,Y)


def check(a,b):
    np.testing.assert_allclose(a,b,atol=1e-11,rtol=1e-10)


def words(n,cut):
    W = np.array(list(product(range(4),repeat=n)),dtype=np.int64)
    mass = np.prod(P[W],axis=1)
    assert sum(mass) == 10**n
    return W,mass,np.where(mass <= cut,mass,0)


def exhaustive(d,n,cut):
    W,mass,light = words(n,cut)
    if (d,n) == (4,3):
        # All 24^3 independent schedules, including schedules with repeats.
        perms = np.array(list(permutations(range(d))))
        choices = np.array(list(product(range(len(perms)),repeat=n)))
        labels = np.zeros((len(choices),len(W)),dtype=np.int64)
        for j in range(n):
            labels = perms[choices[:,j,None],labels]^W[:,j]
        multiplicity = 1
    else:
        assert (d,n) == (8,2)
        # A full first permutation has seven unconstrained images after
        # fixing pi_1(0). The second has four after fixing the four images
        # of pi_1(0) XOR i in the order i=0,1,2,3. Equal multiplicities.
        images = np.array(list(permutations(range(d),4)))
        labels = np.vstack([images[:,W[:,0]]^W[:,1] for _ in range(d)])
        multiplicity = factorial(d-1)*factorial(d-4)
    count = len(labels)
    assert count*multiplicity == factorial(d)**n
    collisions = np.zeros((len(W),len(W)),dtype=np.int64)
    for j in range(0,count,128):
        A = labels[j:j+128]
        collisions += (A[:,:,None] == A[:,None,:]).sum(axis=0)
    assert np.all(np.diag(collisions) == count)
    np.fill_diagonal(collisions,0)
    assert (d-1)*collisions.max() == count and collisions.min() == 0
    # Check the collision expectation in two ways, including diagonal terms.
    exact = count*(light@light)+light@collisions@light
    bins = np.zeros((count,d),dtype=np.int64)
    for j,val in enumerate(light):
        bins[np.arange(count),labels[:,j]] += val
    assert (bins*bins).sum() == exact
    total = int(light.sum())
    assert (d-1)*exact <= count*((d-2)*(light@light)+total**2)
    assert (d-1)*exact <= count*10**n*((d-1)*cut+10**n)
    print(f"d={d} n={n}   {count} classes x {multiplicity} schedules   max pair collision 1/{d-1}"
          f"   mean light collision {exact/(count*10**(2*n)):.8f}")


def classify(perms,W,mass,light):
    d = len(perms[0])
    labels = np.zeros(len(W),dtype=np.int64)
    for pi,x in zip(perms,W.T):
        labels = pi[labels]^x
    counts,tail = np.zeros((2,d),dtype=np.int64)
    np.add.at(counts,labels,mass)
    np.add.at(tail,labels,light)
    return labels,counts,tail


def circuit(perms,W,mass,light,expected):
    """Clock x extra label x port x retained reference, in that order.
    At every tick the same clock-controlled unitary precedes the noise.
    Directly apply the complex Pauli matrices and keep the phase coherence
    of each history until forming the density matrix.
    """
    n,d = perms.shape
    extra = np.eye(d//4)
    bell = np.column_stack([A.ravel() for A in PAULI])/sqrt(2)
    basis = np.kron(extra,bell)
    errors = [np.kron(extra,np.kron(A,I)) for A in PAULI]
    for i,E in enumerate(errors):
        transformed = basis.conj().T@E@basis
        check(abs(transformed)**2,np.eye(d)[:,np.arange(d)^i])
    tick = np.zeros((n*d,n*d),complex)
    for j,pi in enumerate(perms):
        t = (j+1)%n
        tick[t*d:(t+1)*d,j*d:(j+1)*d] = basis[:,pi]@basis.conj().T
    check(tick.conj().T@tick,np.eye(n*d))
    branches = [np.kron(np.eye(n),E)@tick for E in errors]
    launch = np.kron(np.eye(n)[:,0],basis[:,0])
    # Independently propagate the full noisy channel and each pure branch.
    rho = np.outer(launch,launch.conj())
    paths = launch[:,None]
    for _ in range(n):
        rho = sum(p*(B@rho@B.conj().T) for p,B in zip(P/10,branches))
        paths = np.stack([B@paths for B in branches],axis=-1).reshape(n*d,-1)
    check(paths[d:],0.)
    labels,counts,tail = expected
    check(abs(basis.conj().T@paths[:d])**2,np.eye(d)[:,labels])
    for weights,bins in ((mass,counts),(light,tail)):
        actual = (paths*(weights/10**n))@paths.conj().T
        if weights is mass:
            check(actual,rho)
        expected_spectrum = np.sort(np.r_[bins/10**n,np.zeros((n-1)*d)])
        check(np.linalg.eigvalsh(actual),expected_spectrum)
        check(np.trace(actual@actual),sum((bins/10**n)**2))
    print(f"Clock matrix {n*d} by {n*d}. All {len(W)} complex paths and both spectra passed.")


def witness(d,n,cut,r,rng,dense):
    W,mass,light = words(n,cut)
    total = 10**n
    L = int(light.sum())
    assert 0 < L < total and d%4 == 0
    # Choose a single fixed list before simulation of the physical circuit.
    # These are offline design calculations using the stipulated probabilities.
    for _ in range(100):
        perms = np.array([rng.permutation(d) for _ in range(n)])
        out = classify(perms,W,mass,light)
        _,bins,tail = out
        c = int(tail@tail)
        if (d-1)*c <= (d-2)*int(light@light)+L*L:
            break
    else:
        raise RuntimeError("No witness in deterministic design search")
    top = int(sum(sorted(bins,reverse=True)[:r]))
    omitted = total-top
    # For any r-dimensional subspace, captured light mass is at most
    # sqrt(r c) in integer units. The heavy part has mass total-L.
    assert max(0,L-omitted)**2 <= r*c
    assert (d-1)*c <= total*((d-1)*cut+total)
    floor = L/total-sqrt(r*(cut/total+1/(d-1)))
    tight = L/total-sqrt(r*c)/total
    assert 0 < floor <= tight+1e-12 <= omitted/total+2e-12
    print(f"d={d} n={n} r={r}   light {L/total:.6f}   collision {c/total**2:.8f}")
    print(f"  top-r mass {top/total:.6f}   omitted {omitted/total:.6f}"
          f"   lower bounds {floor:.6f} (menu), {tight:.6f} (actual collision)")
    if dense:
        circuit(perms,W,mass,light,out)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Synthetic independent Pauli errors I,X,Z,Y with weights 4,3,2,1 in tenths.")
    exhaustive(4,3,48)
    exhaustive(8,2,12)
    rng = np.random.default_rng(439)
    for args in ((8,2,12,2),(16,4,144,4),(128,6,576,16)):
        witness(*args,rng,dense=args[0] <= 16)
    print("All history counts, collisions and top-r bounds passed.")
