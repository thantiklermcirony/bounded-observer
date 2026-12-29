"""Checks for Spread.md. Synthetic, finite spin systems in thermal units."""
from math import cosh, exp, log, pi, sqrt, tanh
from itertools import product

import numpy as np
from scipy.linalg import expm
from scipy.special import gammaln, logsumexp, xlogy


def imbalance(q):
    return (xlogy(1+q, 1+q) + xlogy(1-q, 1-q)) / 2


def edge(n, J):
    j = np.arange(1, 2*n)
    return J/n * np.sqrt(j*(2*n-j))


def spectrum(n, J):
    return J/n * np.arange(1-2*n, 2*n, 2)


def pressure(n, J, G):
    energies = G+spectrum(n, J)/2
    return (np.log(np.cosh(energies)).sum()-2*n*log(cosh(G)))/n


def trace_norm(H):
    return np.abs(np.linalg.eigvalsh(H)).sum()


def partial(state, keep, m):
    rest = [i for i in range(m) if i not in keep]
    axes = list(keep)+rest
    sigma = state.reshape((2,)*(2*m)).transpose(axes + [i+m for i in axes])
    d = 2**len(keep)
    return np.trace(sigma.reshape(d, 2**m//d, d, 2**m//d), axis1=1, axis2=3)


def spin_words(n):
    # First n sites are the reader. Last n sites are the source.
    return np.array(list(product([1, -1], repeat=2*n)))


def mirror(n, J, G, q, a):
    words = spin_words(n)
    r, s = words[:, :n].sum(axis=1), words[:, n:].sum(axis=1)
    p = np.prod((1+q*words[:, :n])/2, axis=1)/2**n
    before = -G*(r+s)
    after = before+G*np.maximum(abs(s)-a, 0)
    K = np.zeros((4**n, 4**n))
    ids = np.arange(4**n)
    bonds = edge(n, J)
    for j, k in enumerate(bonds):
        left = ids[words[:, j] != words[:, j+1]]
        K[left, left ^ (3 << (2*n-j-2))] = k
    t = pi*n/(2*J)
    U0 = expm(-1j*t*(np.diag(before)+K))
    U1 = expm(-1j*t*(np.diag(after)+K))
    rho0 = (U0*p) @ U0.conj().T
    rho1 = (U1*p) @ U1.conj().T
    expected = np.prod((1+q*words[:, n:])/2, axis=1)/2**n
    assert np.linalg.norm(rho0-np.diag(expected)) < 2.e-11
    assert abs((logsumexp(-np.linalg.eigvalsh(np.diag(before)+K))
                -logsumexp(-before))/n-pressure(n,J,G)) < 1.e-10
    contrast = max(trace_norm(partial(rho0-rho1, [j], 2*n))/2 for j in range(n))
    contrast = max(contrast, max(trace_norm(partial(rho0-rho1, [j,j+1], 2*n))/2
                                 for j in range(2*n-1)))
    L = n*G+bonds.sum()
    score = ((rho1 @ K).trace().real - G*(rho1.diagonal().real @ r))/L
    source = after+G*r
    cost = source.mean()+logsumexp(-source)-2*n*log(2)
    assert abs(score) <= 2*contrast + 1.e-10
    assert cost >= n*(G*q-imbalance(q))+L*score-1.e-10
    direct = G*(a-n*q)+source.mean()
    assert L*score <= direct + 1.e-9
    Q = K+np.diag(after-before)
    vals, basis = np.linalg.eigh(Q)
    def measurement(rho):
        return (basis.conj().T @ rho @ basis).diagonal().real
    observed, rival = measurement(rho0), measurement(rho1)
    # Group equal eigenvalues for the spectral distribution.
    groups = np.flatnonzero(np.r_[True, np.diff(vals)>1.e-9])
    group = lambda x: np.add.reduceat(x,groups)
    assert np.max(abs(group(rival-measurement(np.diag(p))))) < 1.e-9
    tv = np.sum(abs(group(observed-rival)))/2
    assert tv+1.e-9 >= ((observed-rival) @ vals)**2/(2*((observed+rival) @ (vals*vals)))
    print(f"{n:2} {a:2} {score: .7f} {contrast:.7f} {cost/n:.7f} {pressure(n,J,G):.7f}")


def check_cuts():
    rng = np.random.default_rng(394)
    X = np.array([[0,1],[1,0]])
    Y = np.array([[0,-1j],[1j,0]])
    Z = np.diag([1,-1])
    pauli = [X,Y,Z]
    d = 4
    words = spin_words(2)
    p = [1, .65]
    init = np.prod((1+words[:, :2]*p)/2, axis=1)/4
    s = words[:, 2:].sum(axis=1)
    G = .52
    A = np.diag(-G*words.sum(axis=1))
    J = np.zeros((d,d))
    K = np.zeros((2**d,2**d), dtype=complex)
    for i in range(d):
        for j in range(i+1,d):
            C = .08*rng.normal(size=(3,3))
            h = np.zeros((4,4), dtype=complex)
            for a, u in enumerate(pauli):
                for b, v in enumerate(pauli):
                    h += C[a,b]*np.kron(u,v)
                    t = np.array([[1.]])
                    for l in range(d):
                        t = np.kron(t, u if l==i else v if l==j else np.eye(2))
                    K += C[a,b]*t
            J[i,j]=np.linalg.norm(h,2)
            assert abs(np.linalg.svd(C,compute_uv=False).sum()-J[i,j]) < 1.e-10
    mu = (1/(1+exp(2*G)))**2
    Xi = logsumexp(-np.linalg.eigvalsh(A+K))-logsumexp(-np.diag(A))
    Xi += K.diagonal().real @ np.exp(-np.diag(A)-logsumexp(-np.diag(A)))
    assert Xi >= mu/(4*(1+J.max())*5)*np.sum(J*J)
    assert J.sum()<=1.5*5*np.linalg.norm(K,2)
    count = 0
    J = J + J.T
    for t in [0,.01,.05,.2,1.]:
        U = expm(-1j*t*(A+K))
        rho = (U*init)@U.conj().T
        for mask in product([False,True],repeat=d):
            keep=[i for i,x in enumerate(mask) if x]
            other=[i for i,x in enumerate(mask) if not x]
            cut=J[np.ix_(keep,other)].sum()
            lam0=np.linalg.eigvalsh(partial(np.diag(init),keep,d))[-1]
            lam=np.linalg.eigvalsh(partial(rho,keep,d))[-1]
            assert lam<=lam0*exp(2*t*cut)+1.e-11
            prob=rho.diagonal().real @ (abs(s)>1)
            rank=sum(abs(s)>1)/4
            supply=sum(log(1+p[i]) for i in keep if i<2)
            demand=sum(log(2) for i in other if i>=2)
            assert prob<=(rank/4)*exp(2*t*cut+supply+demand)+1.e-11
            count+=1
    print(f"{count} noncommuting cut checks, pressure and bond bounds passed")


def slab_cut(m,L,J,T,b):
    # m parallel columns, with transverse edges on each level.
    def site(i,j): return i*(2*L)+j
    edges=[(site(i,j),site(i,j+1)) for i in range(m) for j in range(2*L-1)]
    edges += [(site(i,j),site(i+1,j)) for i in range(m-1) for j in range(2*L)]
    best=1.e50
    for mask in product([0,1],repeat=2*m*L):
        loss=sum(2*J*T for i,j in edges if mask[i]!=mask[j])
        loss+=sum(b*mask[site(i,j)]+log(2)*(1-mask[site(i,j+L)])
                  for i in range(m) for j in range(L))
        best=min(best,loss)
    assert abs(best-m*min(L*b,2*J*T))<1.e-9
    return best


def geometry():
    G=1.
    q=tanh(G)
    b=imbalance(q)
    assert abs(G*q-b-log(cosh(G))) < 1.e-12
    print("Two columns of depth 3, cut capacities in nats")
    for t in [.5,1.,2.,4.]:
        print(f"{t:.1f} {slab_cut(2,3,.15,t,b):.7f}")
    print("Source blocks: length, one-particle mirror error, premium per source, quadratic cap")
    for n in [8,32,128,256]:
        J=.15
        bonds=edge(n,J)
        t=pi*n/(2*J)
        H=np.diag(bonds,1)+np.diag(bonds,-1)
        assert np.allclose(np.linalg.eigvalsh(H),spectrum(n,J))
        U=expm(-1j*t*H)
        err=np.linalg.norm(abs(U)-np.eye(2*n)[::-1])
        assert err<1.e-8
        c=J*J*(4*n*n-1)/(12*n*n)
        value=pressure(n,J,G)
        assert c/cosh(G+J)**2<=value<=c
        print(f"{n:3} {err<1.e-8} {value:.9f} {c:.9f}")
    print("Global cap eta=1: length, time, total premium times length")
    for n in [8,32,128,256]:
        J=1/(2*n)
        assert edge(n,J).sum()<1
        print(f"{n:3} {pi*n/(2*J):.4f} {pressure(n,J,G)*n*n:.8f}")


def threshold():
    print("At a=np, p=.5: size, scaled mean correction, TV lower bound")
    p,J=.5,.15
    for n in [32,128,512,2048,8192]:
        j=np.arange(n+1)
        def moments(q):
            logw=gammaln(n+1)-gammaln(j+1)-gammaln(n-j+1)
            logw+=j*log((1+q)/2)+(n-j)*log((1-q)/2)
            w=np.exp(logw-logsumexp(logw))
            v=np.maximum(abs(2*j-n)-n*p,0.)/sqrt(n)
            return w@v,w@(v*v)+2*J*J
        m0,t0=moments(0.)
        m,t=moments(p)
        bound=(m-m0)**2/(2*(t+t0))
        assert bound > .1
        print(f"{n:4} {m:.7f} {bound:.7f}")
    assert abs(m-sqrt((1-p*p)/(2*pi)))<.0001


def trial():
    n,J,G,theta=32,.15,1.,.02
    price=log(cosh(G))
    L=G*n+edge(n,J).sum()
    ref=.5-.5*pi*G*n*theta/L-.01
    alt=.5-.5*n*(price-.1)/L+.01
    N=2048
    cut=860/N
    assert alt<cut<ref
    a=exp(-2*N*(cut-alt)**2)
    b=exp(-2*N*(cut-ref)**2)
    assert a<.000247 and b<.000285
    print(f"32+32 spin design: L={L:.9f} t={pi*n/(2*J):.7f} reference>={ref:.7f} low<={alt:.7f}")
    print(f"860/2048 rejection: false<={a:.9f} miss<={b:.9f}")


if __name__=="__main__":
    check_cuts()
    print("n  a  modified score  local contrast  price/n  premium/n")
    for n in [2,3,4]:
        mirror(n,.3,1.,tanh(1.),n%2)
    geometry()
    threshold()
    trial()
