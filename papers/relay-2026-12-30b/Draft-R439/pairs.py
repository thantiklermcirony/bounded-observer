"""R439. One path qubit, one port qubit, retained finite hidden dynamics.
Python 3.11.9 and NumPy. Synthetic exact-probability simulations up to
numerical tolerance. No finite-shot accuracy or hardware claim.

A port intervention precedes each application of the same unitary U.
For path words a,b define C[a,b](E)=Tr[(E tensor I) L_a rho L_b^dagger].
Put b on path 0 and a on path 1. With standard Y, the measured complex
number is <X tensor E> + i <Y tensor E>. Each real moment is the difference
of the two joint probabilities with E, without postselection normalization.
Only the prescribed port controls are conditioned on the path. U acts
identically on the paths. Every new experiment starts with the same rho.
"""
from itertools import product
import numpy as np


I = np.eye(2)
X = np.array([[0.,1.],[1.,0.]])
Y = np.array([[0.,-1j],[1j,0.]])
Z = np.diag([1.,-1.])
PAULI = (I,X,Y,Z)
EFFECTS = (I,(I+X)/2,(I+Y)/2,(I+Z)/2)


def adj(A):
    return A.conj().T


def check(a,b):
    np.testing.assert_allclose(a,b,rtol=1e-10,atol=1e-11)


def random_matrix(rng,n,m):
    return rng.normal(size=(n,m))+1j*rng.normal(size=(n,m))


def unitary(rng,n):
    A,R = np.linalg.qr(random_matrix(rng,n,n))
    return A*(np.diag(R)/abs(np.diag(R)))


def path_gate(a,b,h):
    """Port a on path 1, b on path 0, no action on the hidden register."""
    control = np.kron((I+Z)/2,b)+np.kron((I-Z)/2,a)
    return np.kron(control,np.eye(h))


def observables(h):
    # Outcome projectors in path, port, hidden order.
    return np.array([np.kron(np.kron((I+sign*axis)/2,E),np.eye(h))
                     for E in EFFECTS for axis in (X,Y) for sign in (1,-1)])


def measure(U,rho,gates,obs):
    state = np.kron((I+X)/2,rho)
    step = np.kron(I,U)
    for control in gates:
        state = control@state@adj(control)
        state = step@state@adj(step)
    joint = np.einsum("kab,ba->k",obs,state).reshape(4,2,2)
    assert np.max(abs(joint.imag)) < 1e-11 and np.min(joint.real) > -1e-11
    signals = joint.real[:,:,0]-joint.real[:,:,1]
    return signals[:,0]+1j*signals[:,1]


def decode(values):
    # Linear inversion works also for the non-Hermitian cross blocks.
    t = values[0]
    return (t*I+sum((2*p-t)*A for p,A in zip(values[1:],PAULI[1:])))/2


def tomography(U,rho,n):
    h = len(U)//2
    words = list(product(range(4),repeat=n))
    ops = []
    for word in words:
        L = np.eye(2*h)
        for i in word:
            L = U@np.kron(PAULI[i],np.eye(h))@L
        ops.append(L)
    gates = {(i,j):path_gate(PAULI[i],PAULI[j],h)
             for i,j in product(range(4),repeat=2)}
    obs = observables(h)
    count = len(words)
    signals = np.empty((count,count,4),complex)
    blocks = np.empty((count,count,2,2),complex)
    for a,b in product(range(count),repeat=2):
        signals[a,b] = measure(U,rho,(gates[pair] for pair in zip(words[a],words[b])),obs)
        blocks[a,b] = decode(signals[a,b])
    # Independent block calculation with no path qubit.
    L = np.array(ops).reshape(count,2,h,2*h)
    direct = np.einsum("aihk,kl,bjhl->abij",L,rho,L.conj(),optimize=True)
    check(blocks,direct)
    check(signals,np.einsum("eij,abji->abe",EFFECTS,direct))
    for E in signals.transpose(2,0,1):
        check(E,adj(E))
        assert min(np.linalg.eigvalsh(E)) > -1e-10
    return blocks


def intervention(rng,d,rank):
    # One trace-decreasing instrument outcome. The last d rows are discarded.
    A,_ = np.linalg.qr(random_matrix(rng,d*(rank+1),d))
    return A[:d*rank].reshape(rank,d,d)


def reconstruct(U,rho,n,blocks,rng):
    """Test arbitrary complex filters and a many-Kraus operation at each turn."""
    h = len(U)//2
    for ranks in ([1]*n,[2]*n):
        state = rho
        table = np.ones((1,1))
        for rank in ranks:
            kraus = intervention(rng,2,rank)
            coeff = np.array([[np.trace(P@A)/2 for P in PAULI] for A in kraus])
            # The same Kraus branch is summed on both sides of each pair.
            table = np.kron(table,coeff.T@coeff.conj())
            ops = [np.kron(A,np.eye(h)) for A in kraus]
            state = U@sum(A@state@adj(A) for A in ops)@adj(U)
        decoded = np.einsum("ab,abij->ij",table,blocks)
        check(decoded,np.trace(state.reshape(2,h,2,h),axis1=1,axis2=3))
        assert 0 < np.trace(decoded).real < 1


def retained_reference(U,rho,n,blocks,rng):
    """A nonunitary test with coherent memory. The reference is external,
    initially independent. The direct simulation orders port, hidden, memory.
    """
    h = len(U)//2
    ref = (I+.4*Y+.6*Z)/2
    state = np.kron(rho,ref)
    step = np.kron(U,I)
    coeffs = [I]
    for _ in range(n):
        A = intervention(rng,4,1)[0]
        # Matrix-valued Pauli coefficients act on the external memory.
        R = [np.trace((np.kron(P,I)@A).reshape(2,2,2,2),axis1=0,axis2=2)/2
             for P in PAULI]
        check(sum(np.kron(P,C) for P,C in zip(PAULI,R)),A)
        coeffs = [C@old for old in coeffs for C in R]
        lifted = np.einsum("iajb,kl->ikajlb",A.reshape(2,2,2,2),np.eye(h))
        op = step@lifted.reshape(4*h,4*h)
        state = op@state@adj(op)
    memory = np.einsum("aik,kl,bjl->abij",coeffs,ref,np.conj(coeffs),optimize=True)
    decoded = np.einsum("abij,abkl->ikjl",blocks,memory).reshape(4,4)
    direct = np.trace(state.reshape(2,h,2,2,h,2),axis1=1,axis2=4).reshape(4,4)
    check(decoded,direct)


def phases():
    """Two initially uniform hidden bits, no resets. A first controlled
    phase is followed by either no hidden change or a swap of hidden bits.
    The latter supplies fresh signs only for the two visits used here.
    """
    env = np.eye(4)
    swap = env[[0,2,1,3]]
    shared = np.kron((I+Z)/2,env)+np.kron((I-Z)/2,np.kron(Z,I))
    fresh = np.kron(I,swap)@shared
    rho = np.eye(8)/8
    obs = observables(4)
    def reduce(U,B):
        out = U@np.kron(B,env/4)@adj(U)
        return np.trace(out.reshape(2,4,2,4),axis1=1,axis2=3)
    for U in (shared,fresh):
        for P in PAULI:
            check(reduce(U,P),(P+Z@P@Z)/2)
        # Even arbitrary same-path unitary words leave this launch fixed.
        for A,B in product(PAULI,repeat=2):
            L = U@np.kron(B,env)@U@np.kron(A,env)
            check(L@rho@adj(L),rho)
    # Only the first port pulse differs. Read X_path times |+><+|_port.
    def overlap(U,A):
        return measure(U,rho,[path_gate(A,I,4),path_gate(I,I,4)],obs)[1]
    check(overlap(shared,X),.5)
    check(overlap(fresh,X),0.)
    check(overlap(shared,1j*X),.5j)  # Check the sign convention.
    check(overlap(fresh,1j*X),0.)
    print("Both one-visit channels dephase. Same-path unitaries keep the mixed launch fixed.")
    print("Two visits, path X and port + effect. Shared sign 1/2, fresh signs 0.")
    print("A relative phase i moves the shared contrast to path Y with sign +1/2.")


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    rng = np.random.default_rng(439)
    print("Synthetic path tomography with a single persistent hidden system")
    print("visits  hidden dim  words  ordered pairs  largest |imaginary overlap|")
    for n,h in ((1,2),(2,3),(3,2)):
        U = unitary(rng,2*h)
        rho = np.kron((I+.5*X+.25*Y)/2,np.eye(h)/h)
        blocks = tomography(U,rho,n)
        reconstruct(U,rho,n,blocks,rng)
        retained_reference(U,rho,n,blocks,rng)
        signals = np.einsum("eij,abji->abe",EFFECTS,blocks)
        print(f"{n:4d}      {h:4d}      {4**n:3d}        {16**n:4d}             "
              f"{np.max(abs(signals.imag)):.7f}")
    print("All four port effects, complex cross blocks and positivity checks passed.")
    print("Single-Kraus, multi-Kraus and retained-reference reconstructions passed.")
    phases()


if __name__ == "__main__":
    main()
