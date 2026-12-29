"""R394 Pairs. Exhaustive settings and full states at small n, no experimental data."""
from itertools import combinations
from math import atanh, comb, cosh, log, pi, sin, tan, tanh
import numpy as np
from scipy.linalg import expm, eigvalsh
from scipy.special import logsumexp, xlogy
from scipy.optimize import brentq

star = brentq(lambda x: tan(x)-2*x, pi/4, 1.56)


def rate(q):
    return (xlogy(1+q,1+q)+xlogy(1-q,1-q))/2


def envelope(x):
    return np.where(x < star, x*sin(star)**2/star, np.sin(np.minimum(x,pi/2))**2)


def allocations():
    grid = np.linspace(0,2,401)
    assert np.max(np.diff(envelope(grid),2)) < 2.e-14
    # Exhaustive grid search via dynamic programming. Unspent time allowed.
    vals = np.sin(np.minimum(grid,pi/2))**2
    dp = vals.copy()
    for n in range(2,13):
        dp = np.array([max(dp[:i+1]+vals[:i+1][::-1]) for i in range(len(vals))])
        assert np.max(dp/n-envelope(grid/n)) < 1.e-12
    print(f"Angle {star:.10f}, efficiency {sin(star)**2/star:.10f}")
    print("Exposure   equal   optimal   active   reachable q   price/n (G=1, p=tanh G)")
    r = tanh(1.)
    for x in [.1,.3,.5,1.,star,1.3,pi/2,2.]:
        q = float(r*envelope(x))
        print(f"{x:8.5f} {sin(min(x,pi/2))**2:8.5f} {envelope(x):9.5f} "
              f"{min(1,x/star):9.5f} {q:12.7f} {q-rate(q):12.7f}")


def tensor(seq):
    v = np.ones((1,1),complex)
    for mat in seq:
        v = np.kron(v, mat)
    return v


def at(n,i,op):
    return tensor([op if j==i else np.eye(2) for j in range(n)])


def entropy(state):
    eig = eigvalsh(state)
    assert eig.min() > -1.e-12
    eig = np.maximum(eig,0)
    return -sum(xlogy(eig,eig))


def mean(op,state):
    return np.einsum("ij,ji->",op,state).real


def check(n,k,theta,r,G,rng):
    d = 2**n
    h = atanh(r)
    q = r*sin(theta)**2*k/n
    X = np.array([[0.,1.],[1.,0.]])
    Y = np.array([[0.,-1j],[1j,0.]])
    Z = np.diag([1.,-1.])
    SR = [at(2*n,i+n,Z) for i in range(n)]
    SS = [at(2*n,i,Z) for i in range(n)]
    ops = [(at(2*n,i,X)@at(2*n,i+n,X)+at(2*n,i,Y)@at(2*n,i+n,Y))/2 for i in range(n)]
    A0 = -G*sum(at(n,i,Z) for i in range(n))
    B = -G*sum(SR)
    eta = .9
    t = k*theta/eta
    M = h+G+atanh(q)+eta
    start = np.kron(np.eye(d)/d,tensor([(np.eye(2)+r*Z)/2]*n))
    target = tensor([(np.eye(2)+q*Z)/2]*n)
    settings = list(combinations(range(n),k))
    f = k/n
    ell = -log(comb(n,k)*f**k*(1-f)**(n-k))
    alt = [A0,np.zeros((d,d)),A0+np.diag(np.maximum(0,abs(A0.diagonal())-.2*n*G))]
    for _ in range(6):
        R = rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        alt.append(A0+.17*(R+R.conj().T))
    scen = []
    ideal = np.zeros((d,d),complex)
    for subset in settings:
        K = (theta/t)*sum(ops[i] for i in subset)
        U = expm(-1j*t*(np.kron(A0,np.eye(d))+B+K))
        sigma = U@start@U.conj().T
        W = h*U@sum(SR)@U.conj().T+B-atanh(q)*sum(SS)+K
        # Construct actual individual pair observables separately.
        parts = []
        for i in range(n):
            Ki = theta/t*ops[i] if i in subset else 0*ops[i]
            Ui = expm(-1j*t*Ki)
            Wi = h*Ui@SR[i]@Ui.conj().T-G*SR[i]-atanh(q)*SS[i]+Ki
            assert max(abs(eigvalsh(Wi))) <= M+1.e-11
            parts.append(Wi)
        assert np.allclose(W,sum(parts),atol=1.e-11)
        assert abs(mean(W,sigma)/n-(h*r-G*(r-q)-atanh(q)*q)) < 1.e-10
        ideal += np.trace(sigma.reshape(d,d,d,d),axis1=1,axis2=3)/len(settings)
        scen.append((K, sigma, W))
    assert eigvalsh(np.exp(ell)*target-ideal).min() > -1.e-11
    penalty = log(max((ideal.diagonal()/target.diagonal()).real))
    assert penalty <= ell+1.e-11
    smallest = float("inf")
    for A in alt:
        C = np.trace(A).real/d+logsumexp(-eigvalsh(A))-log(d)
        out = np.zeros_like(ideal)
        delta = 0.
        for K,sigma,W in scen:
            U = expm(-1j*t*(np.kron(A,np.eye(d))+B+K))
            rho = U@start@U.conj().T
            delta += mean(W,rho-sigma)/len(settings)
            out += np.trace(rho.reshape(d,d,d,d),axis1=1,axis2=3)/len(settings)
        lower = n*(G*q-rate(q))+delta-penalty
        intermediate = np.trace(A).real/d-mean(A,out)-log(d)+entropy(out)
        assert lower <= intermediate+2.e-10 and intermediate <= C+2.e-10
        smallest = min(smallest,C-lower)
    print(f"{n} {k} {theta:.5f} {q:.7f} {ell:.7f} {penalty:.7f} {smallest:.7f} {len(alt)*len(scen)}")



def trial():
    # Exact finite design, no full-size dynamics: analytic pair observables,
    # fixed-size binomial conditioning, exact tested cut prices, tail bounds.
    n, k, G, T = 64, 27, 1., 32.
    f, j, r = k/n, star/T, tanh(G)
    assert k*j < 1.
    s, b = sin(star)**2, sin(2*star)
    q = f*r*s
    hq = atanh(q)
    ell = -log(comb(n,k)*f**k*(1-f)**(n-k))
    # Ratio of the ideal mixture and iid sign probabilities on a word
    # with a plus signs. Sum over plus signs among the selected k.
    u = r*s
    ratios = []
    for a in range(n+1):
        avg = sum(comb(a,x)*comb(n-a,k-x)*(1+u)**x*(1-u)**(k-x)
                  for x in range(k+1))/comb(n,k)
        ratios.append(avg/((1+q)**a*(1-q)**(n-a)))
    assert log(max(ratios)) <= ell
    print(f"Exact log dominance {log(max(ratios)):.9f}, maximum at {np.argmax(ratios)} plus signs")
    ell = log(max(ratios))
    # Full Pauli coefficient normalization, including idle pairs.
    active = G*s+abs(G*s-hq)+G*abs(b)+j
    M = f*active+(1-f)*hq
    X = np.array([[0.,1.],[1.,0.]])
    Y = np.array([[0.,-1j],[1j,0.]])
    Z = np.diag([1.,-1.])
    S, R = np.kron(Z,np.eye(2)), np.kron(np.eye(2),Z)
    O = (np.kron(X,X)+np.kron(Y,Y))/2
    U = expm(-1j*star*O)
    L = (1-s)*R+s*S+b*(np.kron(Y,X)-np.kron(X,Y))/2
    assert np.max(np.abs(U@R@U.conj().T-L)) < 1.e-13
    p0 = .5+q*(G-hq)/(2*M)
    price = G*q-rate(q)-ell/n
    cap = .10
    pa = p0-(price-cap)/(2*M)
    eps = .005
    N = 8192
    midpoint = round((p0+pa)*N/2)
    cutoff = midpoint/N
    assert pa+eps < cutoff < p0-eps
    err = np.exp(-2*N*np.array([p0-eps-cutoff,cutoff-pa-eps])**2)
    print(f"Trial n={n} k={k} T={T} j={j:.10f} q={q:.9f} log factor={ell:.8f}")
    print(f"normalizer={M:.8f} price/n>={price:.8f} for perfect agreement")
    print(f"P0={p0:.9f} Pcheap<={pa:.9f} errors at most {eps} threshold {midpoint}/{N}")
    print(f"Hoeffding miss {err[0]:.9g} false positive {err[1]:.9g}")
    signs = np.arange(-n,n+1,2)
    lp = np.array([log(comb(n,i))-n*log(2) for i in range(n+1)])
    for cut in [0,2,4,8]:
        levels = -G*signs+G*np.maximum(abs(signs)-cut,0)
        c = (np.dot(np.exp(lp),levels)+logsumexp(lp-levels))/n
        print(f"cut {cut} C/n={c:.8f} included={bool(c<=cap)}")


if __name__=="__main__":
    allocations()
    rng = np.random.default_rng(394)
    print("n k theta q count_log exact_log smallest_slack setups")
    for n in [2,3,4]:
        for k in range(1,n+1):
            check(n,k,star if k<n else 1.4,.77,1.15,rng)
    print("PASS: pair effects, operator dominance, entropy and energy certificates")
    trial()
