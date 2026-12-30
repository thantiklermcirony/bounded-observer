"""Checks for R444. Model calculations only. No external inputs."""
from math import comb, fsum, log, log2, sqrt
from itertools import product
from fractions import Fraction as F
import numpy as np


def rate(d, b, eps, a):
    top = min(b, 1, -log2(eps)/d if d else 1)
    assert 2*a >= top
    if a >= top:
        return 0.
    if not d:
        return (1-eps)*(top-a)
    return (2**(-d*a)-2**(-d*top))/(d*log(2))-eps*(top-a)


def curves():
    print("equal cost: d b eps a    entropy rate    last finite flat-rank average")
    for d, b, eps, a in [(1, 1, .5, .5), (1, 1, .01, .5), (8, 1, 1/16, .25),
                         (1, .6, .25, .3), (0, .75, .05, .375), (2, 1, .4, .7)]:
        expected = rate(d, b, eps, a)
        for N in [32, 256, 4096]:
            # Exact ordered threshold cuts for identical survival weights.
            q = [2**(-d*j/N) for j in range(N+1)] + [0.]
            masses = [max(0., hi-max(eps, lo)) for hi, lo in zip(q, q[1:])]
            assert abs(fsum(masses)+eps-1) < 1.e-13
            # Rounded DOWN visit count only. No selector entropy in this column.
            avg = fsum(w*max(0., min(b, j/N)-a) for j, w in enumerate(masses))
            assert -1.e-12 <= expected-avg <= 1/N+1.e-12
        print(f"{d} {b} {eps} {a}    {expected:.9f}    {avg:.9f}")


def certificates():
    # All comparisons except logarithms in exact rationals. p_i here are
    # single-step survival probabilities at each example's chosen horizon.
    feasible = impossible = 0
    for N, (p0, p1), m, e in product(range(1, 9),
            [(F(1), F(1)), (F(9,10), F(3,4)), (F(1), F(1,2))],
            [1, 2, 3, 4, 6, 8, 12, 16], [F(1,8), F(1,2)]):
        rows = [(p0**(j-k)*p1**k, comb(j,k)) for j in range(1,N+1)
                for k in range(j+1)]
        def tail(j):
            return max(F(0), max(q*(1-F(m*j,L))-e for q,L in rows))
        f = [F(1)]+[tail(j) for j in range(1,m+1)]
        if f[m] > 0:
            impossible += 1
            continue
        feasible += 1
        nu = [x-y for x,y in zip(f,f[1:])]
        assert sum(nu) == 1 and min(nu) >= 0 and nu == sorted(nu,reverse=True)
        lam = [(x+F(1,m))/2 for x in nu]
        assert all(sum(lam[j:]) >= f[j] for j in range(m+1))
        H = lambda v: -fsum(float(x)*log2(float(x)) for x in v if x)
        assert H(lam)+1.e-12 >= H(nu)
    print(f"finite spectra: {feasible} admissible envelopes, {impossible} excluded dimensions")


def coherent():
    # Track full matrices of the surviving lab and the combined warning state
    # at each time. Frozen slices of separate times are compared separately.
    rng = np.random.default_rng(444)
    count = 0
    for N, (d0,d1) in product(range(1,8), [(0,0), (0,3), (2,1), (2,2)]):
        p = [2**(-d/N) for d in [d0,d1]]
        q = lambda j,k: p[0]**(j-k)*p[1]**k
        cuts = sorted({0.} | {q(j,k) for j in range(N+1) for k in range(j+1)})
        for _ in range(4):
            G = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
            U = np.linalg.qr(G)[0]
            rho = np.outer(U[:,0],U[:,0].conj())
            def run(u):
                live = {0:rho}
                result = []
                for j in range(1,N+1):
                    new = {k:np.zeros_like(rho) for k in range(j+1)}
                    red = np.zeros_like(rho)
                    for k,H in live.items():
                        R = U@H@U.conj().T
                        for i in (0,1):
                            r = p[i] if u is None else int(u <= q(j,k+i))
                            block = R[i::2,i::2]
                            new[k+i][i::2,i::2] += r*block
                            red[::2,::2] += (1-r)*block
                    live = new
                    result.extend((sum(new.values()), red))
                return np.array(result)
            true = run(None)
            avg = sum((hi-lo)*run((hi+lo)/2) for lo,hi in zip(cuts,cuts[1:]))
            assert np.max(abs(avg-true)) < 3.e-13
            count += N
    print(f"coherent feedback: {count} quiet and first-warning matrix pairs")


def echo():
    count = 0
    X = np.array([[0.,1.],[1.,0.]])
    minus = np.array([1.,-1.])/sqrt(2)
    for a,b,c,d in product([.25,.75,1.],repeat=4):
        for i,j in product([-1,1],repeat=2):
            K1 = np.diag([sqrt(a),i*sqrt(b)])
            K2 = np.diag([sqrt(c),j*sqrt(d)])
            psi = K2@X@K1@X@np.array([1.,1.])/sqrt(2)
            target = (sqrt(a*d)-sqrt(b*c))**2/4+sqrt(a*d*b*c)*(1-i*j)/2
            assert abs((minus@psi)**2-target)<1.e-14
            count += 1
    print(f"two visits: {count} imbalanced sign cases")


if __name__ == "__main__":
    curves()
    certificates()
    coherent()
    echo()
