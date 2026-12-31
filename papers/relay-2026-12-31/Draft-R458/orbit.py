"""R458. Synthetic dense tests of filtered states and local Pauli orbits.
Python 3.11 and NumPy. Natural logarithms throughout. Port level 1 is high.
"""
import os
for key in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[key] = "1"

from functools import reduce
import numpy as np

rng = np.random.default_rng(458)
I = np.eye(2)
P = (I, np.array([[0.,1.],[1.,0.]]), np.array([[0.,-1j],[1j,0.]]), np.diag([1.,-1.]))
p = np.array([.25,.75])
ln2,ln3,ln4 = np.log([2.,3.,4.])
tol = 2e-10


def adj(A):
    return A.conj().T


def hs2(A):
    return np.vdot(A,A).real


def close(A,B):
    assert np.max(abs(A-B)) < tol


def sqrt_psd(A):
    close(A,adj(A))
    d,V = np.linalg.eigh(A)
    assert min(d) > -tol
    B = (V*np.sqrt(np.where(d>1e-13,d,0.))) @ adj(V)
    close(B @ B,A)
    return B


def entropy(A):
    close(A,adj(A))
    d = np.linalg.eigvalsh(A)
    assert min(d)>-tol and abs(sum(d)-1)<tol
    d = d[d>1e-13]
    return -d @ np.log(d)


def relative(A,ref):
    D = -entropy(A)-A.diagonal().real @ np.log(ref)
    assert D >= -tol
    return max(D,0.)


def embed(A,S,m):
    order = list(S)+[i for i in range(m) if i not in S]
    perm = list(np.argsort(order))
    X = np.kron(A,np.eye(2**(m-len(S))))
    return X.reshape((2,)*(2*m)).transpose(perm+[i+m for i in perm]).reshape(X.shape)


def marginal(A,S,m):
    order = list(S)+[i for i in range(m) if i not in S]
    X = A.reshape((2,)*(2*m)).transpose(order+[i+m for i in order])
    k,b = 2**len(S),2**(m-len(S))
    return X.reshape(k,b,k,b).trace(axis1=1,axis2=3)


def circuit(m,layers):
    gates = []
    U = np.eye(2**m)
    cones = [{i} for i in range(m)]
    for pairs in layers:
        assert len(set().union(*map(set,pairs))) == 2*len(pairs)
        for i,j in pairs:
            Z = rng.standard_normal((4,4))+1j*rng.standard_normal((4,4))
            gate = embed(np.linalg.qr(Z)[0],(i,j),m)
            gates.append(gate)
            U = gate @ U
            for S in cones:
                if i in S or j in S:
                    S.update((i,j))
    if len(layers)>1:
        assert max(np.linalg.norm(gates[0] @ g-g @ gates[0]) for g in gates)>1.
    close(adj(U) @ U,np.eye(2**m))
    return U,[sorted(c) for c in cones]


def refs(N,S,lam):
    # Diagonals of the reference, filter and tilted reference.
    beta = 1-lam
    product = lambda port,private: reduce(np.kron,[port if i<N else private for i in S])
    tau = product(p,np.ones(2)/2)
    F = product(p**(lam/2),np.ones(2))
    xi = product(p**beta/sum(p**beta),np.ones(2)/2)
    return tau,F,xi


def orbit_bound(e):
    assert -tol <= e <= 1+tol
    if e>=.75:
        return ln4
    if e<=0.:
        return 0.
    return -e*np.log(e)-(1-e)*np.log1p(-e)+e*ln3


def local(U,i,S,m,N,lam,omega):
    tau,F,xi = refs(N,S,lam)
    W = marginal(omega,S,m)
    D = relative(W,tau)
    G = []
    for pauli in P:
        H = U @ embed(pauli,[i],m) @ adj(U)
        g = marginal(H,S,m)/2**(m-len(S))
        close(embed(g,S,m),H)
        close(adj(g) @ g,np.eye(len(g)))
        G.append(g)

    def twirl(A):
        return sum(g @ A @ adj(g) for g in G)/4

    X = W/np.outer(F,F)
    Y = sqrt_psd(W)/F[:,None]
    close(Y @ adj(Y),X)
    for g in G:
        close(X @ g,g @ X)
    root = sqrt_psd(X)
    close(twirl(root),root)
    Z = np.diag(np.sqrt(tau)/F)
    a = np.linalg.norm(Z)
    v = np.diag(np.sqrt(xi))
    close(Z/a,v)
    epsilon = hs2(v-twirl(v))
    close(epsilon,1-hs2(twirl(v)))
    # Keep the exact filter normalization before relaxing it to the
    # worst-case spectral ratio over the entire cone.
    counts = sum(j<N for j in S)
    factor = (4**lam/sum(p**(1-lam)))**counts
    close(factor,1/(min(F)*a)**2)
    estimates = [epsilon,hs2(v-root/a),2*hs2(Y-Z)/a**2,
                 2*factor*D,2*np.exp(lam*len(S)*ln3)*D]
    assert min(np.diff(estimates)) >= -tol

    # A Gram matrix gives the nonzero spectrum of the four-state
    # purification ensemble without storing a squared-dimension density.
    orbit = [g @ v @ adj(g) for g in G]
    V = np.column_stack([A.ravel()/2 for A in orbit])
    gram = adj(V) @ V
    close(gram.sum().real/4,1-epsilon)
    xi0 = np.diag(xi)
    gain = entropy(twirl(xi0))-entropy(xi0)
    pure_gain = entropy(gram)
    cap = orbit_bound(epsilon)
    assert -tol <= gain <= pure_gain+tol and pure_gain <= cap+tol
    return D,epsilon,estimates[-1],gain,pure_gain,cap


def run(name,N,n,layers,private,lam):
    m = N+n
    U,cones = circuit(m,layers)
    base = np.kron(np.eye(2**N)/2**N,private)
    sigma = U @ base @ adj(U)
    tau,F,_ = refs(N,range(m),lam)
    # A is minus the output log-likelihood, omitting the private factor.
    A = -np.log(tau)-n*ln2
    close(F,np.exp(-lam*A/2))
    weighted = sigma*np.outer(F,F)
    z = weighted.trace().real
    assert 0<z<1
    omega = weighted/z
    D = relative(omega,tau)
    R = n*ln2/N
    upper = N*(R-ln2)-np.log(z)/lam
    assert omega.diagonal().real @ A <= -np.log(z)/lam+tol
    assert D <= upper+tol

    rows = [local(U,i,cones[i],m,N,lam,omega) for i in range(N)]
    loc,e,cap,gain,pure,bound = np.sum(rows,axis=0)
    overlap = max(sum(j in S for S in cones[:N]) for j in range(m))
    assert overlap <= 2**len(layers)
    assert loc <= overlap*D+tol
    print(f"{name:9s} {N} {n} {lam:.2f} {overlap:2d}  {D:7.4f} {upper:7.4f}"
          f"  {loc:7.4f} {overlap*D:7.4f}  {e:7.4f} {cap:9.4f}"
          f"  {gain:7.4f} {pure:7.4f} {bound:7.4f}")


if __name__ == "__main__":
    bell = np.array([1.,0.,0.,1j])/np.sqrt(2)
    pure = np.outer(bell,bell.conj())
    mixed = .8*pure+.2*np.eye(4)/4
    # Negative partial transpose checks that both launches are entangled.
    for rho in (pure,mixed):
        partial = rho.reshape(2,2,2,2).swapaxes(1,3).reshape(4,4)
        assert min(np.linalg.eigvalsh(partial)) < -.1
    print("Synthetic qubit checks. h = actual cone overlap. All entropies in nats.")
    print("Local D, epsilon, entropy gains and their bounds are summed over input ports.")
    print("case      N n  lam  h   globalD   upper   localD     hD     eps      bound"
          "    gain    pure     cap")
    run("bare",3,0,[],np.ones((1,1)),.2)
    run("Bell",3,2,[[(0,3),(1,2)],[(0,1),(2,4)]],pure,.35)
    run("mixed",4,2,[[(0,4),(1,5),(2,3)],[(0,1),(2,4),(3,5)]],mixed,.1)
    run("filtered",4,2,[[(0,4),(1,5)],[(1,2),(3,4)],[(0,1),(2,3)]],pure,.8)
    print("All support, commutation, square-root, overlap and orbit checks passed.")
