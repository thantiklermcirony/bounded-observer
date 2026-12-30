"""R439. Synthetic all-pairs checks for a cyclic sequence of reflections.
Python 3.11.9 and NumPy. The entire private dimension is n*m including
the clock. For a definite offset and fixed stop the clock state is known,
so the history vectors live in m*r dimensions. The controlled reflections
leave the corrected port at zero. A general device can retain a qubit there.
"""
import os
for variable in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[variable] = "1"
import numpy as np


TOL = 1e-10


def check(a,b):
    np.testing.assert_allclose(a,b,atol=TOL,rtol=TOL)


def adj(A):
    return A.conj().swapaxes(-2,-1)


def entropy(p):
    assert np.min(p) >= -TOL
    check(np.sum(p),1.)
    positive = p[p > 0]
    return -np.sum(positive*np.log2(positive))


def reflections(n,m):
    assert m % 2 == 0
    rng = np.random.default_rng(439000+100*n+m)
    signs = np.repeat([1.,-1.],m//2)
    seq = []
    for _ in range(n):
        A = rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
        Q,R = np.linalg.qr(A)
        Q = Q*(np.diag(R)/abs(np.diag(R)))
        V = (Q*signs)@adj(Q)
        check(V@V,np.eye(m))
        check(V,adj(V))
        check(np.trace(V),0.)
        seq.append(V)
    return seq


def histories(seq,start,offset):
    # Each row of the final array is a purified private history.
    paths = start[None,:,:]
    for j in range(len(seq)):
        V = seq[(offset+j)%len(seq)]
        paths = np.stack((paths,V@paths),axis=1).reshape(-1,*start.shape)
    return paths


def mean_check(rows,ceiling):
    """Directly check every overlap, the purity identity and entropy bounds."""
    L,D = rows.shape
    G = rows@adj(rows)
    check(np.diag(G),np.ones(L))
    off = G-np.eye(L)
    c = np.max(abs(off))
    upper = 1/L+(1-1/L)*c*c
    # Form the average state on the smaller cut. When D>L the normalized
    # Gram matrix has the same nonzero eigenvalues by Schmidt decomposition.
    avg = rows.T@rows.conj()/L if D <= L else G/L
    probs = np.linalg.eigvalsh(avg)
    purity = np.trace(avg@avg).real
    check(purity,np.sum(abs(G)**2)/L**2)
    check(purity,1/L+np.sum(abs(off)**2)/L**2)
    assert 1/min(D,L)-TOL <= purity <= upper+TOL
    S = entropy(probs)
    assert -np.log2(purity)-TOL <= S <= ceiling+TOL
    assert 1/upper <= D+TOL
    return G,c,purity,S


def direct_tick(seq,start,paths):
    """All words on the small fixture. Port, cyclic clock, private, purifier.
    Each tick uses the same unitary. Only the external port flips vary.
    """
    n,m,r = len(seq),*start.shape
    step = np.zeros((2,n,m,2,n,m),complex)
    for j,V in enumerate(seq):
        step[0,(j+1)%n,:,0,j,:] = np.eye(m)
        step[1,(j+1)%n,:,1,j,:] = V
    U = step.reshape(2*n*m,-1)
    check(adj(U)@U,np.eye(2*n*m))
    for offset in range(n):
        for word in range(2**n):
            A = np.zeros((2,n,m,r),complex)
            A[0,offset] = start
            previous = 0
            for j in range(n):
                bit = (word >> (n-1-j)) & 1
                if bit != previous:
                    A = A[::-1]
                A = (U@A.reshape(2*n*m,r)).reshape(2,n,m,r)
                previous = bit
            if previous:
                A = A[::-1]
            goal = np.zeros_like(A)
            goal[0,offset] = paths[offset,word]
            check(A,goal)


def fixture(n,m,weights,kind):
    seq = reflections(n,m)
    r = len(weights)
    weights = np.array(weights,dtype=float)
    weights /= weights.sum()
    S0 = entropy(weights)
    start = np.eye(m,r)*np.sqrt(weights)
    paths = np.array([histories(seq,start,offset) for offset in range(n)])
    # All offsets use the very same list of n random reflections.
    if n == 4 and m == 4:
        direct_tick(seq,start,paths)
    grams = []
    stats = []
    for branches in paths:
        rows = branches.reshape(2**n,m*r)
        check(np.mean(adj(branches)@branches,axis=0),np.diag(weights))
        G,c,purity,S = mean_check(rows,np.log2(m)+S0)
        grams.append(G)
        stats.append((c,purity,S))
        if r == m and kind == "flat":
            # Balanced reflections force every single-bit contrast to zero.
            words = np.arange(2**n)
            for j in range(n):
                check(G[words,words ^ (1<<j)],0.)
    # One uniform offset for the entire run, shared by the two paths.
    # Purify the clock mixture. Equal clock and purifier labels occupy an
    # n-dimensional subspace. Equivalently, use a coherent clock launch.
    rows = paths.transpose(1,0,2,3).reshape(2**n,n*m*r)/np.sqrt(n)
    Gmix,cmix,_,_ = mean_check(rows,np.log2(n*m)+S0)
    check(Gmix,np.mean(grams,axis=0))
    worst = max(s[0] for s in stats)
    assert cmix <= worst+TOL
    c,purity,S = stats[0]
    print(f"{n:2d} {m:2d} {r:2d} {kind:5s} {m*r:4d}   {c:.6f}   {purity:.6f}   "
          f"{S:.5f}   {np.log2(m)+S0:.5f}   {worst:.6f}   {cmix:.6f}")
    return n*(2**n)*(2**n-1)//2


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("Synthetic fixed reflection tables. c, purity and entropy use offset zero.")
    print("worst is the largest c over offsets. mixed uses a shared uniform clock.")
    print(" n  m  r law     mr       c       purity     S bits    ceiling    worst      mixed")
    cases = [(4,4,[1,1,1,1],"flat"),(6,8,[1,1],"flat"),(8,4,[1],"flat"),
             (8,8,[1],"flat"),(8,8,[1]*4,"flat"),(8,8,[7,1,1,1],"skew"),
             (8,8,[1]*8,"flat"),(8,16,[1]*8,"flat"),(8,16,[1]*16,"flat")]
    total = sum(fixture(*case) for case in cases)
    print(total,"unordered distinct pairs across all definite offsets and fixtures.")
    print("Purity identities, entropy bounds, clock averages and explicit four-tick circuit passed.")
    print("Finite fixtures illustrate scaling. No monotonicity or high-probability claim.")


if __name__ == "__main__":
    main()
