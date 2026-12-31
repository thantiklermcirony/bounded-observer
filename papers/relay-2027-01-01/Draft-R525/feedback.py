"""Finite checks for Feedback.md. Python 3.11 with NumPy. No device data."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb, log, log2, sqrt
import numpy as np


def hb(x):
    return -sum(p*log2(p) for p in [x, 1-x] if p > 0)


def cost(u, delta):
    return hb(u) - (hb(u+2*delta)+hb(u-2*delta))/2


def feedback_price(g):
    r = sqrt(max(0., 1-16*g))
    lo, hi = (1-r)/2, (1+r)/2

    def value(d):
        return cost((1-d)/2, g/d)
    for _ in range(95):
        l, h = (2*lo+hi)/3, (lo+2*hi)/3
        if value(l) < value(h):
            hi = h
        else:
            lo = l
    d = (lo+hi)/2
    return d, value(d)


def binary():
    cases = 0
    top = Q(0)
    for x in product([Q(j, 32) for j in range(33)], repeat=2):
        d = abs(x[0]-x[1])
        # Joint mass of first hit and second command in each prefix cell.
        bounds = [Q(0), Q(0)]
        for y, a in product(range(2), repeat=2):
            u = x[a] if y == 0 else 1-x[a]
            p0, p1 = x if a == 0 else [1-j for j in x]
            opts = [z*p0+(u-z)*p1 for z in (max(Q(0), u-Q(1, 2)), min(u, Q(1, 2)))]
            bounds[0] += min(opts)/4
            bounds[1] += max(opts)/4
        g = d*sum(min(v, 1-v) for v in x)/4
        assert bounds == [Q(1, 4)-g, Q(1, 4)+g]
        assert bounds[1] <= Q(5, 16)
        cases += 1
        top = max(top, bounds[1])
    assert top == Q(5, 16)
    print("Binary endpoint policy checks", cases, "largest", top)
    print("Excess    optimum D    information bits")
    for g in [1/128, 1/64, 1/32, 3/64, 1/16]:
        d, price = feedback_price(g)
        print(f"{g:.6f}  {d:.6f}     {price:.6f}")
        # Construct a policy and measure information by its four cell masses.
        x = [(1+d)/2, (1-d)/2]
        success = 0.
        info = 0.
        for y, a in product(range(2), repeat=2):
            u = x[a] if y == 0 else 1-x[a]
            for hit, better in product(range(2), repeat=2):
                chance = u if hit else 1-u
                mass = chance/2 + (g/d if hit == better else -g/d)
                assert mass >= -1e-12
                if mass > 0:
                    info += mass*log2(2*mass/chance)/4
                    if hit:
                        success += mass*x[1-better]/4
        assert abs(info-price) < 1e-10 and abs(success-.25-g) < 1e-10


def qr(rng, n, m):
    return np.linalg.qr(rng.normal(size=(n,m))+1j*rng.normal(size=(n,m)))[0]


def norm2(x):
    return float(np.vdot(x,x).real)


def quantum(rng, n, k, T, r):
    # Bipartite vector coefficients are n x r, receiver first.
    psi = rng.normal(size=(n,r))+1j*rng.normal(size=(n,r))
    psi = psi/sqrt(norm2(psi))
    P = [np.diag((np.arange(n) % k == i).astype(float)) for i in range(k)]
    U = [qr(rng, n, n) for _ in range(k)]
    q, hit, counter, weight = (Counter() for _ in range(4))
    count = 0

    def visit(c, y, state, imagined, effect):
        nonlocal count
        if len(c) == T:
            key = (y[0], *c)
            q[key] += norm2(state)
            count += 1
            if y[1:] == c:
                hit[key] = norm2(state)
                counter[key] = norm2(imagined)
                weight[key] = norm2(effect)
            return
        # Fresh random source instrument for this prefix, including all earlier replies.
        V = qr(rng, k*r, r).reshape(k,r,r)
        for a, v in enumerate(V):
            z = U[a] @ state @ v.T
            for b in range(k):
                visit(c+(a,), y+(b,), P[b]@z, imagined@v.T, P[a]@U[a]@effect)

    for i, p in enumerate(P):
        visit((), (i,), p@psi, p@psi, p)
    assert abs(sum(q.values())-1)<1e-9 and abs(sum(counter.values())-1)<1e-9
    assert abs(sum(weight.values())-n)<1e-9
    assert all(hit[j] <= min(q[j], counter[j]*weight[j])+1e-9 for j in hit)
    assert sum(sqrt(x) for x in hit.values())**2 <= n+1e-9
    assert sum(hit.values())**2 <= n*max(q.values())+1e-9
    return count


def scheduled(k, T):
    # Choose Fourier/identity in pairs. The source factors are computed
    # even on failed histories, so uniformity is checked by summation.
    assert T % 2 == 0
    mass = Counter()
    success = 0
    for y in range(k):
        for c in product(range(k), repeat=T):
            for randoms in product(range(k), repeat=T//2):
                p = Q(1,k)
                won = True
                for j, b in enumerate(randoms):
                    a, d = c[2*j:2*j+2]
                    p *= Q(1,k*k)
                    p *= (int(d == a) if a == b else Q(int(d != a), k-1))
                    won &= (b == a == d)
                mass[(y,*c)] += p
                if won:
                    success += p
    assert set(mass.values()) == {Q(1,k**(T+1))}
    assert success**2 == Q(1,k**T)
    return len(mass)


def rates(k):
    l, h = 1/k, 1.
    for _ in range(70):
        t = (l+h)/2
        if hb(t)+(1-t)*log2(k-1) > .5*log2(k):
            l = t
        else:
            h = t
    t = (l+h)/2
    s = (1-t)/(k-1)
    assert abs(t*log(t)+(1-t)*log(s)+.5*log(k)) < 1e-10
    G = (t-s)*np.eye(k)+s*np.ones((k,k))
    for a in range(k):
        v = np.eye(k)[a]-np.sqrt(G[:,a])
        u = np.eye(k)-2*np.outer(v,v)/np.dot(v,v)
        assert np.max(abs(u.T@u-np.eye(k))) < 1e-10
        assert np.max(abs(u[a]**2-G[:,a])) < 1e-10
    return t, s, G


def lower(k,T,t,s):
    n = T-1
    j = int(t*n)
    return log((k-1)*s/k) + log(comb(n,j))-log(n)+(n-j)*log(k-1)+2*j*log(t)+2*(n-j)*log(s)


def stationary(k, T):
    t, s, G = rates(k)
    m = 0.
    checked = 0
    # Posterior conditional on just initial reading and command prefix.
    for y in range(k):
        for c in product(range(k), repeat=T):
            alive = 1.
            total = 1.
            i = y
            for a in c:
                z = alive/total
                target = G[i,a] if k*z*t <= 1 else 1/k
                miss = (1/k-z*target)/(1-z) if z < 1 else 1/k
                assert -1e-10 <= miss <= 1+1e-10
                total = alive*target+(total-alive)*miss
                alive = alive*target*G[i,a]
                i = a
            assert abs(total-k**(-T)) < 1e-10
            m += alive/k
            checked += 1
    assert lower(k,T,t,s) < log(m)+1e-10
    assert m <= k**(-T/2)+1e-10
    return checked


def delayed(k, T, m):
    t,s,G = rates(k)
    # Aggregate by prefixes, keeping joint survival and the exact
    # conditional information from the hit flag into the next command.
    prefixes=[(1., i, 1/k) for i in range(k)]
    info = 0.
    for j in range(T):
        children=[]
        for z,i,mass in prefixes:
            select = G[i] if j>=m and k*z*t<=1 else np.full(k,1/k)
            reject = (1/k-z*select)/(1-z) if z<1 else np.full(k,1/k)
            for a in range(k):
                signal = z*select[a]+(1-z)*reject[a]
                assert abs(signal-1/k)<1e-10
                for b,v in ((z,select[a]),(1-z,reject[a])):
                    if v>0:
                        info += mass*b*v*log2(v/signal)
                children.append((z*select[a]*G[i,a]/signal,a,mass*signal))
        prefixes=children
        p=sum(z*mass for z,_,mass in prefixes)
        b=k**(-j-1)
        kl=p*log2(p/b)+(1-p)*log2((1-p)/(1-b))
        assert kl<=info+1e-9
        assert info<=sum(hb(k**(-u/2)) for u in range(m,j+1))+1e-9
        if j+1<=m:
            assert abs(b-p)<1e-10
    assert p>b
    return p,info


def main():
    binary()
    rng = np.random.default_rng(525)
    n = sum(quantum(rng,*case) for case in ((2,2,3,3),(4,3,2,2),(5,3,3,3),(7,4,2,4)) for _ in range(10))
    print("Bipartite source tests 40, full histories", n)
    print("Saturating scheduled cells", sum(scheduled(*x) for x in ((2,2),(2,4),(2,6),(3,2),(3,4),(4,2))))
    print("Stationary policy cells", sum(stationary(k,T) for k in range(2,5) for T in range(2,7)))
    for k,T,m in [(2,10,3),(2,10,6),(3,7,3)]:
        p,info=delayed(k,T,m)
        print(f"k={k} T={T} delay={m} survival={p:.8f} information={info:.8f} bits")
    for k in (2,3,5,10):
        t,s,_ = rates(k)
        ratios = [-lower(k,T,t,s)/T/log(k) for T in (100,1000,10000)]
        print(f"k={k}, t={t:.7f}, upper bounds on exponent", *(f"{v:.6f}" for v in ratios))
    print("Synthetic checks passed. No device data.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    main()
