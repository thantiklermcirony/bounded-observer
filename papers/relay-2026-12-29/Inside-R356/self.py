"""Self.md. Rebuild calibrated generators, allocations and long-time means."""
from itertools import product
from math import sqrt
import numpy as np

if not __debug__:
    raise RuntimeError("Assertions required.")


def constants(n):
    p = 1/sqrt(n)
    q = (1-p)/(n-1)
    alpha = 1/sqrt(2*n*q)
    beta = sqrt(n-1)*alpha
    return p, q, q/p, alpha, beta


def calibration(n, z, full):
    """Trace over full local sites or the one-particle-per-copy sector."""
    p, q, d, a, b = constants(n)
    m = n-1

    def ca(u, v):
        return a*(u+v-p-q)

    def cb(u, v):
        return b*(-(u-p)/m+(v-q))

    if full:
        states = list(product(range(2), repeat=2))
        coeff = d/4
    else:
        states = [(int(j == 0), int(j == 1)) for j in range(n)]
        coeff = d/n
    A = np.array([ca(*s) for s in states])
    B = np.array([cb(*s) for s in states])
    mass = np.exp(z*A).mean()*np.exp(z*B).mean()
    hop = coeff*(np.exp(z*(ca(.5, .5)+B)).mean()
                 + np.exp(z*(cb(.5, .5)+A)).mean())
    assert 0 <= hop < 1
    s = sqrt(.5*mass/(1-hop))  # |h|=1
    return s, hop, mass


def check_bond(n, z):
    """Trace of a dressed edge. The extra leaf sign is an identity here."""
    s, hop, mass = calibration(n, z, True)
    p, q, d, a, b = constants(n)
    m = n-1
    # Entry order at each endpoint is (matter, field 1, field 2).
    states = list(product(range(2), repeat=6))
    bond = np.zeros((64, 64))
    rates = []
    for i, (t, x, y, u, v, w) in enumerate(states):
        rates.append(a*(x+v-p-q)+b*(-(y-p)/m+w-q))
        bond[i, i] = (-1)**(t+u)
        for j, other in enumerate(states):
            if ((x != v and other == (t, v, y, u, x, w)) or
                    (y != w and other == (t, x, w, u, v, y))):
                bond[i,j] = -s*sqrt(d)
    factor = np.exp(.25*z*np.array(rates))
    bond *= np.outer(factor, factor)
    shaped = bond.reshape(8, 8, 8, 8)
    for left, right in ((0, 2), (1, 3)):
        assert np.linalg.norm(np.trace(shaped, axis1=left, axis2=right)) < 1e-12
    assert abs(np.sum(np.diag(bond)**2)/64-mass) < 1e-12
    assert abs(np.sum(bond**2)/128-s*s) < 1e-12
    assert abs(s*s*(1-hop)-mass/2) < 1e-12


def prepare(n, z, full):
    """Build all terms on the actual n^2-dimensional field space.

    All leaf bond signs are positive. The hub and leaf on-site signs
    are set jointly to +1 or -1 after allocation in the original algebra.
    """
    s, hop, mass = calibration(n, z, full)
    p, q, d, a, b = constants(n)
    m = n-1
    indices = np.arange(n*n)
    sites_a, sites_b = indices//n, indices%n
    psi = np.sqrt([p]+[q]*m)
    psi = np.kron(psi, psi)
    bits = np.array(list(product(range(2), repeat=2)))
    center = np.eye(4)-np.ones((4,4))/4
    readings = []
    free = np.zeros((n*n, n*n))
    matter = np.zeros_like(free)
    # The matter arrays give the + block. All their entries have the
    # opposite sign in the other block of this same Hamiltonian.
    # Store only the hub-minus-first-leaf comparison of the share operators.
    share = np.zeros_like(free)
    source = np.zeros_like(free)
    delta = np.array([1.,-1.]+[0.]*(n-2))
    for i in range(n):
        prob, coef, degree = (p,-1/m,m) if i == 0 else (q,1.,1)
        x = a*(bits[:,0]-prob)+b*coef*(bits[:,1]-prob)
        code = 2*(sites_a == i)+(sites_b == i)
        readings.append(x[code])
        bare = s*(m*d if i == 0 else 1)*(bits.sum(axis=1)-1)
        if full:
            e, U = np.linalg.eigh(center@np.diag(x)@center)
            local = U@(np.exp(z*e)*(U.T@bare))
            assert abs(local.sum()) < 1e-12
            share[indices,indices] += delta[i]*local[code]
        else:
            local = bare  # fixed invisible term
        free[indices,indices] += local[code]
        site = -.5*degree*np.exp(z*x[code])
        matter[indices,indices] += site
        source[indices,indices] += delta[i]*site
    for i in range(1,n):
        R = readings[0]+readings[i]
        edge = np.exp(.5*z*R)
        matter[indices,indices] += edge
        weight = .5*(delta[0]+delta[i])
        source[indices,indices] += weight*edge
        for row, col in ((indices[sites_a == 0], indices[sites_a == i]),
                         (indices[sites_b == 0], indices[sites_b == i])):
            bond = -s*sqrt(d)*np.exp(.25*z*(R[row]+R[col]))
            for left, right in ((row,col),(col,row)):
                free[left,right] += bond
                share[left,right] += weight*bond
    if z == 0:
        assert np.linalg.norm(matter)+np.linalg.norm(source) < 1e-11
        E = psi@free@psi
        assert np.linalg.norm(free@psi-E*psi) < 1e-11
        assert abs(psi@share@psi/s-prediction(n,full)[1]) < 1e-11
        if not full:
            # Check the complete sector trace coefficient at baseline.
            assert abs(hop-2*d/n) < 1e-12 and mass == 1
    return s, psi, readings[0]-readings[1], free, matter, share, source


def measure(n, z, full):
    s, psi, X, free, matter, share, source = prepare(n,z,full)
    assert abs(psi@(X*psi)) < 1e-13
    # The launch and dynamics are invariant under simultaneous permutations
    # of the leaves. Compress to the five permutation orbits to remove
    # all invisible degeneracies before taking the time mean.
    orbits = np.array([(i==0, j==0, i==j) for i in range(n) for j in range(n)])
    labels = np.unique(orbits, axis=0)
    B = np.all(orbits[:,None,:] == labels[None,:,:], axis=2).astype(float)
    B /= np.linalg.norm(B, axis=0)
    assert B.shape == (n*n,5)
    assert np.linalg.norm(psi-B@(B.T@psi)) < 1e-12
    x = B.T@(X[:,None]*B)
    results = []
    for sign in (1, -1):
        H = free+sign*matter
        E = share+sign*source
        values, basis = np.linalg.eigh(B.T@H@B)
        assert np.linalg.norm(H@B@basis-(B@basis)*values) < 1e-11
        # On these examples the five relevant eigenvalues are distinct.
        assert values[1]-values[0] > s/2
        assert np.min(np.diff(values)) > 1e-12
        amp = basis.T@(B.T@psi)
        avg = (basis*(amp**2))@basis.T
        assert abs(np.trace(avg)-1) < 1e-10
        observed = -n*s*np.trace(avg@x)/z
        assigned = np.trace(avg@(B.T@E@B))
        t = np.pi/(s*sqrt(n))
        packet = basis@(amp*np.exp(-1j*t*(values-values[0])))
        peak = -n*s*np.vdot(packet,x@packet).real/z
        results.append((observed, assigned, peak))
    return s, np.array(results)


def prediction(n, full):
    r = sqrt(n)
    _, _, d, alpha, _ = constants(n)
    observed = -(n-2)/(2*(r+1))
    assigned = 2-r if full else -2*(n-2)/(r*(r+1))
    slope = -alpha*(n-2-2*n*d)/4
    return np.array([observed, assigned, slope])


if __name__ == "__main__":
    for n in (3,4,5,8,9,16,25,32,64,100):
        for z in (0.,.001,.03,.1):
            check_bond(n,z)
    print("40 full-space dressed spokes verified by direct partial traces and norms.")
    print("Mean observed and assigned contrasts normalized by s, averaged over signs.")
    print("Slope = positive minus negative residual divided by z, |h|=1.")
    for n in (3,4,5,9,16):
        for full in (True, False):
            prepare(n,0.,full)
            target = prediction(n,full)
            model = "full" if full else "sector"
            print(f"n={n:2d} {model:6s} limits: {target[0]: .6f} {target[1]: .6f} {target[2]: .6f}")
            for z in (.001, .0001):
                s, data = measure(n,z,full)
                means = data.mean(axis=0)/s
                slope = ((data[0,0]-data[0,1])-(data[1,0]-data[1,1]))/z
                assert np.max(abs(means[:2]-target[:2])) < 100*z
                assert abs(means[2]-2*target[0]) < 180*z
                assert abs(slope-target[2]) < 300*z
                print(f"    z={z:.4f} mean: {means[0]: .6f} {means[1]: .6f} {slope: .6f}")
