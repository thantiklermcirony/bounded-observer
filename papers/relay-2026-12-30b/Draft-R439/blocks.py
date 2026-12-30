"""R439. Reusing a maximally mixed label for two independent scripts.
Python 3.11.9 and NumPy. Synthetic coherent circuits, no sibling imports.

A label controls I or Z on the tested qubit. Between complete scripts the
front register receives the cyclic Fourier transform and rotates to the back.
No hidden label is measured, reset or discarded. For two uses of a label the
initial mixture fixes its first value x on both sides of a density matrix.
The final trace fixes its second value y. Every pair weighs |F[y,x]|^2/m
= 1/m^2. Script bits inside one draw need not be independent.

For complete binary scripts in natural MSB-first order an extra partial
boundary is possible. At N=2*b*ell and start offset a>0 one label appears
in a suffix of length ell-a, a full middle word, then a prefix of length a.
In a cross term between middle labels y,y', averaging initial x with fixed
low ell-a bits forces 2^a to divide y-y'. Summing over final z with fixed
high a bits then kills every surviving nonzero difference, since z ranges
over a consecutive block of 2^(ell-a) integers. The others have at most
two visits. Hence all paths agree with fair independent bits through N.

At N+1 and offset zero, compare the all-zero word against the word flipping
only the last bit of the middle script of the first label (tick b*ell+ell).
For that label the cross term is proportional to the sum of exp(-2*pi*i*z/m)
over z=0,...,m/2-1, which is nonzero. Every positive offset ends its middle
script earlier and kills this cross term. It survives a uniform clock mixture.
This extra tick of exactness at N in the two-bit example depends on encoding.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"
from itertools import product
import numpy as np


I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
TOL = 2e-11


def adj(M):
    return M.conj().swapaxes(-2,-1)


def check(x,y):
    np.testing.assert_allclose(x,y,atol=TOL,rtol=TOL)


def fourier(m):
    j = np.arange(m)
    return np.exp(2j*np.pi*np.outer(j,j)/m)/np.sqrt(m)


def script_step(table,j,b=1):
    """Hidden blocks for one bit position. Last bit applies F then rotation."""
    m,ell = table.shape
    d = m**b
    nxt = np.eye(d)
    if j == ell-1:
        u = np.arange(d)
        rot = np.eye(d)[:,(u % (d//m))*m+u//(d//m)]
        nxt = rot@np.kron(fourier(m),np.eye(d//m))
    bit = np.repeat(table[:,j],d//m)
    return np.stack((nxt*(1-bit),nxt*bit))


def stationary(table,b):
    """A single unitary on port and (clock, labels), repeated unchanged."""
    m,ell = table.shape
    d = m**b
    out = np.zeros((2,d*ell,d*ell),complex)
    for j in range(ell):
        k = (j+1)%ell
        out[:,k*d:(k+1)*d,j*d:(j+1)*d] = script_step(table,j,b)
    return out


def physical(step):
    U = np.kron(I,step[0])+np.kron(Z,step[1])
    check(adj(U)@U,np.eye(len(U)))
    return U


def gram_series(steps,start):
    """Expand every I/Z word, retaining both bra and ket histories.
    start @ start* is the hidden launch. The Gram is also the output
    density in the I/Z Bell-string basis if fresh Bell pairs are stored.
    """
    paths = start[None,:,:]
    for blocks in steps:
        paths = np.stack([op@paths for op in blocks],axis=1).reshape(-1,*start.shape)
        rows = paths.reshape(len(paths),-1)
        G = rows@adj(rows)
        check(np.trace(G),1.)
        yield G


def histories(table,offset,n):
    """Exact classical word weights from fresh script draws, including cuts."""
    m,ell = table.shape
    draws = (offset+n+ell-1)//ell
    weights = np.zeros(2**n)
    for labels in product(range(m),repeat=draws):
        word = table[list(labels)].ravel()[offset:offset+n]
        key = int(word@(1 << np.arange(n-1,-1,-1)))
        weights[key] += 1
    return weights/m**draws


def reactive_test(steps,start,weights):
    """Adaptive qubit tester, full joint evolution versus a fresh script law.
    The external observer selects a pulse and a two-outcome instrument using
    its entire recorded branch. Compare unnormalized reduced states at every
    node, including the states before the next measurement.
    """
    rng = np.random.default_rng(4391)
    env = start@adj(start)
    h = len(env)
    port = (I+.6*X+.4*Y+.1*Z)/2
    tree = [(np.kron(port,env),weights[:,None,None]*port)]
    count = 0
    for j,blocks in enumerate(steps):
        U = physical(blocks)
        bits = (np.arange(len(weights)) >> (len(steps)-1-j)) & 1
        errors = np.stack((I,Z))[bits]
        nxt = []
        for joint,ref in tree:
            def matrix(r,c):
                return rng.normal(size=(r,c))+1j*rng.normal(size=(r,c))
            pulse = np.linalg.qr(matrix(2,2))[0]
            V = U@np.kron(pulse,np.eye(h))
            joint = V@joint@adj(V)
            local = errors@pulse
            ref = local@ref@adj(local)
            check(np.trace(joint.reshape(2,h,2,h),axis1=1,axis2=3),ref.sum(axis=0))
            outcomes = np.linalg.qr(matrix(4,2))[0].reshape(2,2,2)
            for A in outcomes:
                instrument = np.kron(A,np.eye(h))
                state = instrument@joint@adj(instrument)
                goal = A@ref@adj(A)
                check(np.trace(state.reshape(2,h,2,h),axis1=1,axis2=3),goal.sum(axis=0))
                nxt.append((state,goal))
                count += 1
        tree = nxt
        check(sum(np.trace(state) for state,_ in tree),1.)
    return count


def two_draws():
    # One label duplicated. Two-bit probabilities (.4,.2,.2,.2).
    table = np.array([[0,0],[0,0],[0,1],[1,0],[1,1]])
    m,ell = table.shape
    start = np.eye(m)/np.sqrt(m)
    nodes = 0
    for offset,n in ((0,4),(1,3)):
        steps = [script_step(table,(j+offset)%ell) for j in range(n)]
        for length,G in enumerate(gram_series(steps,start),1):
            check(G,np.diag(histories(table,offset,length)))
        target = histories(table,offset,n)
        nodes += reactive_test(steps,start,target)
        if offset == 0:
            law = np.array([.4,.2,.2,.2])
            check(target,np.kron(law,law))
            check(target[0],.16)
    print("Two scripts, m=5. P(00)=0.4 and P(00,00)=0.16.")
    print("The bits within a script are correlated. Both full and cut scripts passed.")
    return nodes


def clock_case(gray):
    b,m,ell = 2,4,2
    table = np.array([[0,0],[0,1],[1,1],[1,0]] if gray else list(product((0,1),repeat=2)))
    d = m**b
    step = stationary(table,b)
    physical(step)
    n = 8 if gray else 9
    mixed = np.zeros((2**n,2**n),complex)
    nodes = 0
    for offset in range(ell):
        start = np.eye(d*ell)[:,offset*d:(offset+1)*d]/np.sqrt(d)
        for length,G in enumerate(gram_series([step]*n,start),1):
            if length < n:
                check(G,np.eye(2**length)/2**length)
            else:
                check(np.diag(G),np.full(2**length,2**(-length)))
        mixed += G/ell
        if gray:
            # Offset 1, visits of the first label occur at ticks 1,4,5,8.
            check(G[0,16],offset/512)
            if offset == 0:
                check(G,np.eye(256)/256)
            target = histories(table,offset,7)
            nodes += reactive_test([step]*7,start,target)
        else:
            check(G[0,8],(1-offset)*(1-1j)/1024)
    # Start the clock itself in normalized identity, no revealed offset.
    initial = np.eye(d*ell)/np.sqrt(d*ell)
    for length,G in enumerate(gram_series([step]*n,initial),1):
        if length < n:
            check(G,np.eye(2**length)/2**length)
    check(G,mixed)
    if gray:
        check(G[0,16],1/1024)
        print("Gray order, every offset exact through 7 ticks. Offset 0 also passes at 8.")
        print("Tick 8, word pair 0 and 16. Cross term 1/512 at offset 1, 1/1024 mixed.")
    else:
        check(G[0,8],(1-1j)/2048)
        print("Natural order, every offset exact through 8 ticks.")
        print("Tick 9, word pair 0 and 8. Mixed cross term (1-i)/2048.")
    assert np.max(abs(G-np.eye(2**n)/2**n)) > 1e-5
    return nodes


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions.")
    print("Synthetic Pauli-Z scripts. Full complex word matrices checked at every prefix.")
    count = two_draws()
    print("Stationary mixed clock, two four-level labels, two positions, 64 joint dimensions.")
    count += clock_case(True)
    count += clock_case(False)
    print("All diagonal word probabilities still agree at each first failure.")
    print(count,"adaptive output branches passed including all partial boundaries.")
