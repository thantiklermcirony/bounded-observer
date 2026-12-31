"""R459 synthetic coherent probes. Python 3.11 and NumPy, no sampling.

Two visible and two hidden qubits. Pauli strings have unit norm under
normalized trace. Words are in chronological order, newest factor on the
left. Identity padding denotes a real interaction slot, not a skipped gate.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"

from itertools import product
import numpy as np

I,X,Y,Z = (np.eye(2), np.array([[0,1],[1,0]]),
           np.array([[0,-1j],[1j,0]]), np.diag([1.,-1.]))
single = dict(zip("IXYZ",(I,X,Y,Z)))
P = {a+b:np.kron(A,B) for a,A in single.items() for b,B in single.items()}
d = 4
one = np.eye(d)
labels = tuple(P)
basis = np.stack(list(P.values()))
bell = basis/np.sqrt(d)
rng = np.random.default_rng(459)


def adj(A):
    return A.conj().T


def close(A,B,tol=1e-11):
    assert np.max(abs(A-B)) < tol


def model():
    # Visible field, visible-visible bond, and four visible-hidden bonds.
    # The hidden drift is an otherwise unstructured two-qubit Hamiltonian.
    B = {"IY":.37*one, "XZ":-.46*one,
         "XI":.70*P["XI"], "ZI":.54*P["YI"],
         "IX":.61*P["IX"], "IZ":.58*P["IY"]}
    def random_matrix():
        return rng.standard_normal((d,d))+1j*rng.standard_normal((d,d))
    A = random_matrix()
    drift = (A+adj(A))/6
    H = np.kron(one,drift)+sum(np.kron(P[s],b) for s,b in B.items())
    C = random_matrix()
    rho = C @ adj(C)+.7*one
    rho /= rho.trace().real
    assert min(np.linalg.eigvalsh(rho)) > .001
    assert np.linalg.norm(B["XI"] @ B["ZI"]-B["ZI"] @ B["XI"]) > .1
    assert np.linalg.norm(drift @ rho-rho @ drift) > .01
    return H,rho,B


def evolution(H,t):
    E,V = np.linalg.eigh(H)
    return (V*np.exp(-1j*t*E)) @ adj(V)


def operators(U):
    # tr_vis[(P_s tensor I) U] / d, retaining the hidden indices.
    K = np.einsum("sij,jaih->sah",basis,U.reshape(d,d,d,d))/d
    close(sum(np.kron(p,k) for p,k in zip(basis,K)),U)
    close(sum(adj(k) @ k for k in K),one)
    return dict(zip(labels,K))


def literal(U,rho,slots):
    # Purify once. Append a fresh physical Bell pair, evolve its visible
    # half jointly with the SAME hidden system, and rotate both visible
    # halves to the Pauli-Bell basis coherently. Keep every earlier record.
    e,V = np.linalg.eigh(rho)
    state = (V*np.sqrt(np.maximum(e,0.)))[None,:,:]  # record, hidden, purifier
    close(state[0] @ adj(state[0]),rho)
    for _ in range(slots):
        incoming = np.einsum("xr,ahp->axrhp",bell[0],state)
        outgoing = np.einsum("oyxh,axrhp->aoryp",U.reshape(d,d,d,d),incoming)
        state = np.einsum("sor,aoryp->asyp",bell.conj(),outgoing).reshape(-1,d,d)
    A = state.reshape(len(state),-1)
    return A @ adj(A)


def products(words,K):
    out = []
    for word in words:
        M = one
        for s in word:
            M = K[s] @ M
        out.append(M)
    return np.stack(out)


def readout(paths,K,rho):
    # Matrix element R[v,w] = tr(K_v rho K_w^dagger).
    M = products(paths,K)
    return np.einsum("vab,bc,wac->vw",M,rho,M.conj())


def literal_check(H,rho):
    U = evolution(H,.31)
    all_paths = list(product(labels,repeat=2))
    R = literal(U,rho,2)
    close(R,readout(all_paths,operators(U),rho))
    close(R.trace(),1.)
    # A reset between the two slots would produce a product readout.
    single_slot = literal(U,rho,1)
    reset_gap = np.linalg.norm(R-np.kron(single_slot,single_slot))
    assert reset_gap > .01
    print(f"Two slots, all {len(all_paths)} Bell records agree. Reset control gap"
          f" (Frobenius) {reset_gap:.6f}.")


def short_time(H,rho,B):
    # Four noncommuting generators give a basis for the hidden matrix algebra.
    pairs = [("XI","ZI"),("IX","IZ")]
    local = [[(),(x,),(y,),(x,y)] for x,y in pairs]
    words = [a+b for a,b in product(*local)]
    words += [("IY",),("XZ",),("ZI","XI"),("XI","XZ","IZ")]
    L = max(map(len,words))
    paths = [w+("II",)*(L-len(w)) for w in words]
    assert len(set(paths)) == len(paths)
    k = np.array(list(map(len,words)))
    # Compute the target independently, in G[w,v] order.
    M = products(words,B)
    G = np.array([[(rho @ adj(A) @ C).trace() for C in M] for A in M])
    assert np.linalg.matrix_rank(G,tol=1e-10) == d*d
    close(G[0,-4],.37)
    close(G[0,-3],-.46)
    a,b = words.index(("XI",)),words.index(("ZI",))
    assert abs(G[a,b].imag) > 1e-4
    print(f"{len(paths)} paths, {L} slots. Gram rank {d*d}. Field {G[0,-4].real:.2f},"
          f" pair {G[0,-3].real:.2f}, Im G[XI,ZI] {G[a,b].imag:.7f}.")

    def estimate(t):
        R = readout(paths,operators(evolution(H,t)),rho)
        # Transpose the recorded density. The conjugated amplitude belongs
        # to w. Omitting this transpose reverses the complex off-diagonals.
        factor = (-1j*t)**k
        return R.T/np.outer(factor.conj(),factor)

    # For h = ||H||, the rth derivative of K_II has norm <= h^r.
    # K_s/(-it) for s != II is the partial trace of the averaged
    # P_s H exp(-iutH), 0 <= u <= 1. Its bound is h^(r+1)/(r+1).
    # Leibniz on 2L factors bounds the second derivative entrywise.
    # Two successive differences of length t/2 cost t^2 sup|G''| / 4.
    h = max(abs(np.linalg.eigvalsh(H)))
    total = k[:,None]+k[None,:]
    print("       t     max entry error    extrapolated    Im extrapolated")
    errors = []
    for t in (.08,.04,.02,.01,.005):
        raw = estimate(t)
        refined = 2*estimate(t/2)-raw
        assert np.all(abs(raw-G) <= t*2*L*h**(total+1)+1e-10)
        assert np.all(abs(refined-G) <= t*t*L**2*h**(total+2)+1e-10)
        err = np.max(abs(raw-G)),np.max(abs(refined-G))
        errors.append(err)
        print(f"{t:8.5f}    {err[0]:14.7e}  {err[1]:14.7e}  {refined[a,b].imag:15.7f}")
    assert errors[-1][0] < errors[0][0]/12
    assert errors[-1][1] < errors[0][1]/150


def dark():
    # Exact invariant dark sector. A nonzero conditional visible field
    # disappears from every word on this launch, even at finite time.
    Q = np.kron(np.diag([0.,1.]),I)
    rho = (one-Q)/2
    drift = .23*P["IX"]+.13*P["ZZ"]
    H0 = np.kron(one,drift)
    H1 = H0+np.kron(P["XI"],Q)
    assert np.linalg.matrix_rank(Q)==2
    close(Q @ rho,0.)
    close(Q @ drift,drift @ Q)
    R0 = literal(evolution(H0,.4),rho,2)
    R1 = literal(evolution(H1,.4),rho,2)
    close(R0,R1)
    close((one/d @ adj(Q) @ Q).trace(),.5)
    print("Dark control. Coefficient rank 2, squared Gram norm 0 versus 0.5 for I/4.")
    print("Two-slot records with and without the dark term coincide.")


if __name__ == "__main__":
    H,rho,B = model()
    print("Synthetic closed evolution. One hidden preparation per word, no sampling.")
    literal_check(H,rho)
    short_time(H,rho,B)
    dark()
