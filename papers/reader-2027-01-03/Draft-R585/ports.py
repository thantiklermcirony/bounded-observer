"""Finite controls for Ports.md. Requires NumPy. No hardware or online resources."""
from math import pi, sin, sqrt
import numpy as np

dag = lambda a: a.conj().T
comm = lambda a, b: a @ b - b @ a
rg = np.random.default_rng(585827)


def near(a, b=0, tol=4e-10):
    v = np.max(np.abs(a - b))
    assert v < tol, v


class Model:
    def __init__(self, n, q):
        self.n = n
        self.q = q
        self.x = np.arange(1 << n)
        self.I = np.eye(1 << n)
        self.bits = (self.x[None, :] >> np.arange(n)[:, None]) & 1
        self.N = self.bits.sum(axis=0)
        self.rho = q**self.N * (1-q)**(n-self.N)
        self.R = []
        for i in range(n):
            v = self.x[self.bits[i] == 0]
            r = np.zeros_like(self.I)
            r[v + (1 << i), v] = 1.
            self.R.append(r)

    def hop(self, i, j):
        t = self.R[i] @ self.R[j].T
        return t + t.T

    def swap(self, i, j):
        return np.diag(1 - (self.bits[i] ^ self.bits[j])) + self.hop(i, j)

    def cost(self, H):
        return (self.bits-self.q) @ (np.diag(H)*self.rho) / (self.q*(1-self.q))

    def outcomes(self, H):
        eig, vec = np.linalg.eigh(H)
        U = (vec*np.exp(-1j*eig)) @ dag(vec)
        close = abs(U)**2
        return np.sum(((1-self.bits) @ close)*self.bits*self.rho, axis=1)/self.q

    def layers(self, root, edges):
        adj = [set() for _ in range(self.n)]
        for i,j in edges:
            adj[i].add(j)
            adj[j].add(i)
        sets = [[root]]
        seen = {root}
        while len(seen)<self.n:
            others = set().union(*(adj[i] for i in sets[-1])) - seen
            assert others
            sets.append(sorted(others))
            seen |= others
        return sets

    def induction(self, H, root, edges):
        levels = self.layers(root, edges)
        ix = {v:k for k,row in enumerate(levels) for v in row}
        S = sum(c for (u,v),c in edges.items() if ix[u]!=ix[v])
        P = self.I
        Y = self.R[root]
        for a, current in enumerate(levels):
            near(Y, P @ sum(self.R[i] for i in current))
            B = .5*(comm(Y,Y.T)+len(current)*P)
            near(B, P @ np.diag(self.bits[current].sum(axis=0)))
            Pnew = P.copy()
            for j in range(1,len(current)+1):
                Pnew = Pnew @ (self.I-B/j)
            if a+1<len(levels):
                A = P @ comm(H,B) @ P
                V = (A + comm(A,B))/2
                X = Pnew @ comm(V,Y) @ Pnew
                ws = {v:sum(edges.get(tuple(sorted((u,v))),0.) for u in current)
                      for v in levels[a+1]}
                near(X, Pnew @ sum(w*self.R[v] for v,w in ws.items()))
                Z = comm(X,X.T)
                Y = np.zeros_like(X)
                for w in set(ws.values()):
                    term = X/w
                    for b in set(ws.values())-{w}:
                        term = (comm(Z,term)-2*b*b*term)/(2*(w*w-b*b))
                    Y += term
            P = Pnew
        near(P, np.diag((self.N==0).astype(float)))
        sign = (-1)**(np.array([ix[i] for i in range(self.n)]) @ self.bits)
        n = self.n
        A = H[-1,-1]/n
        onsite = H.diagonal()[self.N == 1].sum()
        U = H[-1,-1]-onsite
        B = 2*sum(edges.values())-U
        energies = []
        for j in range(n+1):
            d = (self.N == j).astype(float)
            d /= np.linalg.norm(d)
            e = d*sign
            energies.append(d @ H @ d)
            near(energies[-1] - e @ H @ e, 4*j*(n-j)*S/(n*(n-1)))
            near(energies[-1], j*A + B*j*(n-j)/(n*(n-1)))
        j,k = (n-1)//2, n//2
        b = (j*(n-j)+k*(n-k))/(n*(n-1))
        near((energies[j]+energies[k]-H[-1,-1]), b*B-A)
        near((energies[n-j]+energies[n-k]-H[-1,-1]), b*B+A)
        assert b >= .5
        j = n//2
        co = self.x[self.N == j]
        width = np.ptp(np.linalg.eigvalsh(H[np.ix_(co,co)]))
        assert width + 1e-10 >= 4*j*(n-j)*S/(n*(n-1))


def check_layers():
    total = roots = 0
    for n in range(2,8):
        d = Model(n,1/3)
        for style in range(6):
            edges = {}
            for i in range(n):
                for j in range(i+1,n):
                    include = (j == i+1, i == 0, (i+j)%2, True,
                               j == i+1 or rg.random()<.4,
                               (j-1)//2 == i)[style]
                    if include:
                        c = 1. if style<4 else float(rg.integers(1,4))
                        edges[i,j] = c
            h = rg.normal(size=n)
            u = np.triu(rg.normal(size=(n,n)),k=1)
            diag = h @ d.bits + ((u @ d.bits)*d.bits).sum(axis=0)
            H = np.diag(diag)+sum(c*d.hop(i,j) for (i,j),c in edges.items())
            near(d.cost(H), h+d.q*(u+u.T).sum(axis=0))
            probs = d.outcomes(H)
            for i in range(n):
                lim = (1-d.q)*sum(c*c for k,c in edges.items() if i in k)
                assert probs[i] <= lim+1e-10
                d.induction(H,i,edges)
                roots += 1
            total += 1
    print("Layer induction, Dicke and work identities",total,"graphs",roots,"roots")


def check_paths():
    g = .8
    m = 2
    q = 1/3
    for n in range(2,9):
        d = Model(n,q)
        H = np.diag((2*m*g)*d.N)
        H += (g/(n-1))*sum(d.hop(i,i+1) for i in range(n-1))
        probs = d.outcomes(H)
        assert min(probs) >= (1-q)*sin(g)**2/(n-1)**2-1e-11
        assert max(probs) <= 2*(1-q)*(g/(n-1))**2+1e-11
        assert sqrt(1-q)*2*g+1e-11 >= sum(np.sqrt(probs))
    print("Uniform paths, upper and lower transfer bounds",7)


q = 1/3
m = 2
J = pi/3
kappa = .001
L = 8
h = 2*m*(J+kappa)
C = h+(2*q-1)*J
eta = (1-2*q)*(q*(1-q))**m*((1-2*q)*J-2*m*kappa)


def dimers(num, eps):
    d = Model(2*num,q)
    T = [d.swap(2*i,2*i+1) for i in range(num)]
    links = [(2*i+a,2*i+2+b) for i in range(num-1) for a in range(2) for b in range(2)]
    values = np.arange(1,len(links)+1,dtype=float)
    values *= eps/values.sum()
    K = np.zeros_like(d.I)
    V = np.zeros_like(K)
    for (i,j),v in zip(links,values):
        X = d.hop(i,j)
        K += kappa/len(links)*X
        V += v*X
    H = np.diag(h*d.N)+J*sum(T)+K
    return d,T,H,V


def check_hidden():
    eps = .0001
    print("Pairs   lower score   observed minimum   global gain per group")
    for D in range(2,5):
        d,T,H,V = dimers(D,eps)
        H1 = H+V
        for A in T:
            near(comm(H,A))
        for b in range(D):
            spectator = sum(T)-T[b]
            active = H-J*spectator
            eig = np.linalg.eigvalsh(active-np.diag(h*d.N))
            assert abs(eig).max() <= J+kappa+1e-10
            assert m*np.ptp(eig) <= h+1e-10
            assert np.max(abs(np.linalg.eigvalsh(1j*comm(V,spectator)))) <= 4*eps+1e-10
        near(d.cost(H),C)
        near(d.cost(H1),C)
        p = d.outcomes(H)
        p1 = d.outcomes(H1)
        p0 = (1-q)*sin(J)**2
        assert np.min(p) >= p0-kappa-1e-10
        assert max(abs(p-p1)) <= eps+1e-10
        assert L*(p0-kappa)-C>.14
        work = None
        if D>=m+1:
            # Exchange the two specified states on m pairs and one adjacent site.
            plus = np.array([0.,1.,1.,0.])/sqrt(2)
            minus = np.array([0.,1.,-1.,0.])/sqrt(2)
            u,v = np.array([1.,0.]),np.array([0.,1.])
            for _ in range(m):
                u = np.kron(u,plus)
                v = np.kron(v,minus)
            W = np.kron(np.eye(2**(2*D-2*m-1)), np.eye(len(u))-np.outer(u-v,u-v))
            near(W @ W,d.I)
            for B in (H,H1):
                work = d.rho @ np.diag(B-W @ B @ W)
                near(work,eta)
            assert eta>0
        print(f"{D:3d}      {L*(p0-kappa)-C:.8f}       {L*min(p)-C:.8f}           "+
              (f"{work:.9f}" if work is not None else "too few pairs"))


def check_perturbed_cycles():
    # Compare work under joint pulses to the spectator change bound.
    eps=.0004
    d,T,H,V = dimers(2,eps)
    L0 = np.kron(H,d.I)+np.kron(d.I,H)
    W = np.kron(V,d.I)+np.kron(d.I,V)
    A = L0+W
    S = np.kron(T[1],d.I)+np.kron(d.I,T[1])
    rho = np.kron(d.rho,d.rho)
    n = d.n
    states = np.arange(len(rho))
    roots = (states&1)+2*((states>>n)&1)
    tags = states & ~(1 + (1<<n))
    eig,Q = np.linalg.eigh(A)
    cost0 = rho @ np.diag(A)
    base = rho @ np.diag(L0-J*S)
    spin = rho @ np.diag(S)
    state = np.diag(rho)
    t = 0.
    cnt = 0
    for _ in range(10):
        dt = rg.uniform(.15,2)
        t += dt
        mat = rg.normal(size=(4,4))+1j*rg.normal(size=(4,4))
        pulse = np.linalg.qr(mat)[0]
        applied = pulse[roots[:,None],roots[None,:]]*(tags[:,None]==tags[None,:])
        U = applied @ ((Q*np.exp(-1j*eig*dt)) @ dag(Q))
        state = U @ state @ dag(U)
        mean = lambda X: np.einsum('ij,ji',state,X).real
        assert mean(L0-J*S) >= base-1e-9
        assert abs(mean(S)-spin) <= 4*m*eps*t+1e-10
        assert cost0-mean(A) <= m*eps*(2+4*J*t)+1e-10
        cnt += 1
    print("Two-copy joint port controls checked after each pulse",cnt)
    print("D=3000 illustrative time lower bounds at half the explicit gain")
    for e in [1e-4,1e-6,1e-8]:
        budget = (eta*(3000//(m+1))/(2*e)-2)/(4*J)
        print(f"  perturbation budget {e:.0e}   duration >= {budget:.3f}")


def check_consumption():
    # Single specimen with a consumable qubit. The initial free energy
    # comparison tensorizes to m copies even when final copies correlate.
    d,T,H,V = dimers(2,.0004)
    eps=.0004
    active=H-J*T[1]
    beta=np.log((1-q)/q)/h
    entropy=lambda w: -sum(a*np.log(a) for a in w if a>1e-13)
    F0=d.rho @ np.diag(active)-entropy(d.rho)/beta
    Fmin=-np.log(np.exp(-beta*np.linalg.eigvalsh(active)).sum())/beta
    cap=beta*(J+kappa)**2/2
    assert 0<F0-Fmin<cap
    eig,Q=np.linalg.eigh(H+V)
    original=d.rho @ np.diag(H+V)
    total=0
    t=0
    for init in ([1,0],[.8,.2],[.5,.5]):
        state=np.diag(np.kron(d.rho,init))
        s0=entropy(init)
        t=0.
        for _ in range(12):
            dt=rg.uniform(.1,2)
            t+=dt
            M=rg.normal(size=(4,4))+1j*rg.normal(size=(4,4))
            P=np.linalg.qr(M)[0]
            U=np.kron(np.eye(len(d.I)//2),P) @ np.kron((Q*np.exp(-1j*eig*dt)) @ dag(Q),np.eye(2))
            state=U @ state @ dag(U)
            pair=state.reshape(len(d.I),2,len(d.I),2)
            machine=pair.trace(axis1=1,axis2=3)
            control=pair.trace(axis1=0,axis2=2)
            sm=entropy(np.linalg.eigvalsh(machine))
            sc=entropy(np.linalg.eigvalsh(control))
            info=sm+sc-entropy(d.rho)-s0
            assert info>=-1e-10
            drop=original-np.trace((H+V) @ machine).real
            upper=eps*(2+4*J*t)+cap+(sc-s0-info)/beta
            assert drop<=upper+1e-10
            total+=1
    print("Controller checks, free energy excess and cap",total,f"{F0-Fmin:.8f} {cap:.8f}")


if __name__ == "__main__":
    check_layers()
    check_paths()
    check_hidden()
    check_perturbed_cycles()
    check_consumption()
    print("PASS")
