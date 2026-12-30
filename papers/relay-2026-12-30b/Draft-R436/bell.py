"""R436 fixed-time Bell test, synthetic small matrix calculations.
Python 3.11.9 and NumPy. No sibling files or external data required.
"""
from itertools import product
from functools import reduce
import os

for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np


I = np.eye(2)
X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])
Y = 1j*X@Z
TOL = 2e-10


def check(a, b):
    np.testing.assert_allclose(a, b, atol=TOL, rtol=TOL)


def tensor(*terms):
    return reduce(np.kron, terms)


def adj(A):
    return A.conj().T


def hs(A):
    return np.linalg.norm(A)/np.sqrt(len(A))


def comm(A, B):
    return A@B-B@A


def exp_i(H, t):
    w, C = np.linalg.eigh(H)
    return (C*np.exp(1j*t*w))@adj(C)


def hermitian(rng, dim):
    M = rng.normal(size=(dim,dim))+1j*rng.normal(size=(dim,dim))
    return (M+adj(M))/(2*np.sqrt(dim))


def paulis(n):
    return [tensor(*term) for term in product((I,X,Z,Y), repeat=n)]


def bases(n, rng):
    d = 2**n
    strings = paulis(n)
    # Columns on active x reference are normalized vectorizations.
    def basis(matrices):
        return np.column_stack([M.ravel() for M in matrices])/np.sqrt(d)
    yield basis(strings)
    phases = np.exp(2j*np.pi*np.arange(d)/d)
    weyl = [np.roll(np.diag(phases**b),a,axis=0)
            for a,b in product(range(d),repeat=2)]
    yield basis(weyl)
    left = exp_i(hermitian(rng,d), .74)
    right = exp_i(hermitian(rng,d), -.83)
    yield basis([left@M@right for M in weyl])


def bell_evolution(U, B, d, h):
    """Direct joint unitary. Data order active, hidden, untouched reference.
    Transform the endpoints to label, hidden order. No trace formula is used.
    """
    L = d*d
    check(adj(B)@B, np.eye(L))
    for vec in B.T:
        M = vec.reshape(d,d)
        check(M@adj(M), np.eye(d)/d)
    Q = tensor(B,np.eye(h)).reshape(d,d,h,L*h).transpose(0,2,1,3).reshape(L*h,L*h)
    joint = tensor(U,np.eye(d))
    V = adj(Q)@joint@Q
    # Each h-column block carries the density I_h/h inside one initial label.
    blocks = V.reshape(L,h,L,h)
    transition = (abs(blocks)**2).sum(axis=(1,3))/h
    check(transition.sum(axis=0), np.ones(L))
    check(transition.sum(axis=1), np.ones(L))
    # Also form a density matrix and measure all projectors directly.
    for x in {0,L-1}:
        Qx = Q[:, x*h:(x+1)*h]
        rho = Qx@adj(Qx)/h
        final = joint@rho@adj(joint)
        read = np.diag(adj(Q)@final@Q).reshape(L,h).sum(axis=1)
        check(read, transition[:,x])
    return V, transition


def model(name, H, K, t, rng, sharp=None):
    d, h = len(K), len(H)//len(K)
    n = d.bit_length()-1
    assert 2**n == d and len(H) == d*h
    E = np.eye(h)
    physical = exp_i(H,-t)
    correction = tensor(exp_i(K,t),E)
    U = correction@physical
    trace = np.trace(U.reshape(d,h,d,h), axis1=0, axis2=2)/d
    inert = tensor(np.eye(d), trace)
    p = 1-hs(trace)**2
    check(hs(U-inert)**2, p)
    assert -TOL <= p <= 1+TOL
    saved = []
    for B in bases(n,rng):
        V, law = bell_evolution(U,B,d,h)
        for j in range(d*d):
            check(V[j*h:(j+1)*h,j*h:(j+1)*h], trace)
        check(1-np.diag(law), np.full(d*d,p))
        saved.append(V)
    # The projection distance supplies the upper bound for every contraction.
    # The list samples the commutator and checks the free-evolution convention.
    probes = paulis(n)+[exp_i(hermitian(rng,d),.52)]
    M = np.triu(hermitian(rng,d))
    probes.append(M/np.linalg.norm(M,2))
    largest = 0.
    for probe in probes:
        B = tensor(probe,E)
        assert np.linalg.norm(B,2) <= 1+TOL
        predicted = correction@B@adj(correction)
        actual = adj(physical)@B@physical
        check(hs(actual-predicted), hs(comm(U,predicted)))
        for A in (B,predicted):
            check(comm(U,A),comm(U-inert,A))
            value = hs(comm(U,A))
            assert value <= 2*hs(U-inert)+TOL
            largest = max(largest,value)
    if sharp is not None:
        flip = tensor(X,np.eye(d//2),E)
        check(p, sharp)
        check(hs(comm(U,flip)), 2*np.sqrt(sharp))
        check(largest, 2*np.sqrt(sharp))
    print(f"{name:18s} {d:2d} {h:2d}    {abs(p):.7f}    {largest:.7f}    "
          f"{2*hs(U-inert):.7f}")
    return saved, p


def residue_counts(m, a, bits):
    """Exhaust the idle offset and one independent coefficient per column.
    Each row of bits describes an ordered pair of Bell labels. Count all
    allowed launches and returns in the common classical register blocks.
    """
    digits = np.array(list(product(range(m),repeat=1+bits.shape[1])), dtype=np.int64)
    inside = ((digits[:,:1]+digits[:,1:]@bits.T) % m < a).astype(np.int64)
    Gram = inside.T@inside
    total = len(digits)
    assert np.all(np.diag(Gram)*m == total*a)
    return Gram, total


def two_copy(V, h, p, m, a, mode="independent"):
    # For small systems the full two-copy unitary is represented explicitly.
    # The tag is idle. Contract its diagonal blocks by exact integer counts.
    L = len(V)//h
    assert L == 4 and 0 < a < m
    labels = np.array(list(product(range(L),repeat=2)), dtype=np.int64)
    bits = ((labels[:,:,None] >> np.arange(2)) & 1).reshape(L*L,4)
    q = a/m
    counts, total = residue_counts(m,a,bits)
    off = counts[~np.eye(L*L,dtype=bool)]
    assert np.all(off*m*m == total*a*a)
    # Rearrange both row and column indices to (label pair, hidden pair).
    order = np.arange((L*h)**2).reshape(L,h,L,h).transpose(0,2,1,3).ravel()
    joint = tensor(V,V)[np.ix_(order,order)]
    probs = abs(joint.reshape(L*L,h*h,L*L,h*h))**2
    hidden = np.full(h*h,1/(h*h))
    if mode == "shared":
        hidden = np.eye(h).ravel()/h
    matrix = (probs*hidden).sum(axis=(1,3))
    check(matrix.sum(axis=0),np.ones(L*L))
    def accept(G):
        return np.sum(G*matrix)/np.trace(G)
    measured = accept(counts)
    formula = q+(1-q)*(1-p)**2
    if mode == "shared":
        check(measured,q+(1-q)*(1-p))
        assert abs(measured-formula) > .1
    else:
        check(measured,formula)
        check(np.diag(matrix),np.full(L*L,(1-p)**2))
    if mode == "whole_label":
        wrong, _ = residue_counts(m,a,labels)
        check(accept(wrong),1/3)
        check(measured,1/6)
        print("Modulo 6, whole-label coefficients accept 1/3. Bit coefficients accept 1/6.")
    return measured


def flagged(n, h, count):
    # At t=1 the marked hidden levels apply balanced Z on the first spin.
    d = 2**n
    mark = np.diag([1.]*count+[0.]*(h-count))
    J = tensor(Z,np.eye(d//2))
    return tensor((np.eye(d)-J)*np.pi/2,mark),np.zeros((d,d))


def main():
    assert __debug__, "Run without -O"
    rng = np.random.default_rng(436)
    print("Fixed-time synthetic Bell tests, three complete bases per model")
    print("case                d  h    p change      max sampled   upper bound")
    K = .32*X-.18*Z+.4*Y
    H = tensor(K,I)+.37*tensor(I,Z)
    matched, pm = model("hidden only",H,K,.92,rng)
    check(pm,0.)
    H = H+.51*tensor(X,Y)-.23*tensor(Z,X)
    assert hs(comm(H,tensor(K,I))) > .01
    coupled, pc = model("hidden coupling",H,K,-1.12,rng)
    for n,h in ((2,3),(3,2)):
        d = 2**n
        model("complex residual",hermitian(rng,d*h),hermitian(rng,d),.84,rng)
    for count in (0,1,2,5):
        model(f"flag {count}/5",*flagged(2,5,count),1.,rng,count/5)
    half, ph = model("flag 1/2",*flagged(1,2,1),1.,rng,.5)
    full, pf = model("flag 1/1",*flagged(1,1,1),1.,rng,1.)
    checks = 0
    for runs, p in ((matched,pm),(coupled,pc),(half,ph)):
        for V in runs:
            for m,a in ((3,1),(5,2),(6,1),(6,4)):
                two_copy(V,2,p,m,a)
                checks += 1
    print(checks,"two-copy joint tests passed for moduli 3, 5 and 6.")
    two_copy(full[0],1,pf,6,1,"whole_label")
    wrong = two_copy(half[0],2,ph,6,1,"shared")
    check(wrong,7/12)
    check(1/6+5/6*(1-ph)**2,3/8)
    print("Shared hidden flag accepts 7/12 versus 3/8 for independent copies.")
    print("All Bell block, density, free prediction and sharpness checks passed.")


if __name__ == "__main__":
    main()
