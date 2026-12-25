"""Synthetic checks for Bath.md. Python 3.12 and NumPy. No input or network."""

import itertools
import math
from bisect import bisect_left
from fractions import Fraction

import numpy as np


I = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1.0, -1.0])
TOL = 2e-11


def tn(a):
    return np.abs(np.linalg.eigvalsh(a)).sum()


def tensor(factors):
    out = np.array([[1.0]], complex)
    for factor in factors:
        out = np.kron(out, factor)
    return out


def half_difference(p, bath, signal, tags=None):
    """Half the difference of the two output states. Miss branch cancels."""
    m = len(p)
    if tags is None:
        tags = [np.ones((1, 1)) for _ in p]
    return sum(
        weight * tensor([signal if i == j else bath for i in range(m)] + [tags[j]])
        for j, weight in enumerate(p)
    )


def axis(p, lam):
    total = 0.0
    for bits in itertools.product([0, 1], repeat=len(p)):
        k = sum(bits)
        prob = lam**k * (1-lam)**(len(p)-k)
        total += prob * abs(sum(w * (b-lam) for w, b in zip(p, bits)))
    return total / (2*lam*(1-lam))


def check_readout():
    checks = 0
    for m in range(1, 6):
        for base in ([1]*m, list(range(1, m+1)), [2**i for i in range(m)]):
            p = np.array(base, float) / (sum(base)+1)
            for lam in (0.025, 0.125, 0.25, 1/3, 0.5):
                bath = np.diag([lam, 1-lam])
                score = axis(p, lam)
                a = half_difference(p, bath, Z/2)
                b = half_difference(p, bath, X/2)
                assert abs(tn(a)-score) < TOL
                rms = np.linalg.norm(p)
                assert score + TOL >= max(max(p), rms / math.sqrt(3))
                if max(base) == min(base):
                    k = math.floor(m*lam)
                    exact = sum(p)*math.comb(m-1, k)*lam**k*(1-lam)**(m-1-k)
                    assert abs(score-exact) < TOL
                grid = []
                for t in np.linspace(0, math.pi/2, 17):
                    c, s = math.cos(t), math.sin(t)
                    d = tn(c*a+s*b)
                    assert d <= min(sum(p), c*score+s*rms, 2*score)+TOL
                    if lam == 0.5:
                        assert abs(d-score) < TOL
                    grid.append(d)
                    checks += 1
                # Independent nonreal azimuth and the bracket in Bath.md.
                off = half_difference(p, bath, (X*0.6+Y*0.8)/2)
                for t in np.linspace(0, math.pi/2, 33)[1::2]:
                    d = tn(math.cos(t)*a+math.sin(t)*off)
                    assert d <= max(grid)/math.cos(math.pi/64)+TOL

    p = np.array([0.75, 0.25])
    bath = np.diag([0.25, 0.75])
    d_z, d_x = (tn(half_difference(p, bath, op/2)) for op in [Z, X])
    assert abs(d_z-0.75) < TOL and abs(d_x-math.sqrt(37)/8) < TOL
    print(f"Mixed bath: {checks} polar angles and 1200 off-grid azimuth checks passed")
    print(f"Two-slot bias: longitudinal {d_z:.9f}, transverse {d_x:.9f}")

    for m in (1, 2, 3, 4, 9, 100, 1000):
        l = m//2
        a = Fraction(math.comb(2*l, l), 4**l)
        b = sum(math.comb(m, i)*abs(2*i-m) for i in range(m+1))
        assert Fraction(b, 2**m*m) == a
        if m in (4, 100, 1000):
            print(f"Certain arrival, {m:4d} equal slots: P_success = {float((1+a)/2):.9f}")


def check_tags():
    rng = np.random.default_rng(167168)
    checks = 0
    for m in (2, 3, 4):
        for dim in (1, 2, 3, 5):
            for mode in ("pure", "flat", "mixed"):
                source = rng.random(dim)
                if mode == "pure":
                    source[1:] = 0
                if mode == "flat":
                    source[:] = 1
                source /= sum(source)
                p = rng.random(m)
                p /= sum(p)
                tags = []
                for _ in range(m):
                    a = rng.normal(size=(dim, dim)) + 1j*rng.normal(size=(dim, dim))
                    u = np.linalg.qr(a)[0]
                    tags.append(u @ np.diag(source) @ u.conj().T)
                coeff = np.zeros((m, dim, dim), complex)
                bias = 0.0
                for signs in itertools.product([-1, 1], repeat=m):
                    h = sum(w*e*r for w, e, r in zip(p, signs, tags))
                    eig, vec = np.linalg.eigh(h)
                    sign_h = vec @ np.diag(np.sign(eig)) @ vec.conj().T
                    bias += abs(eig).sum() / 2**m
                    for j in range(m):
                        coeff[j] += signs[j]*sign_h / 2**m
                assert abs(tn(half_difference(p, I/2, Z/2, tags))-bias) < TOL
                assert np.linalg.eigvalsh(sum(b@b for b in coeff))[-1] <= 1+TOL
                guess = sum(w*np.trace(r@b@b).real for w, r, b in zip(p, tags, coeff))
                assert bias**2 <= guess + TOL
                assert guess <= min(1, max(p)*dim)+TOL
                assert bias**2 <= dim*(source@source)*(p@p)+TOL
                for cutoff in (0.01, 0.3, 1.0, 2.0):
                    a = sum(t for t in source if dim*t > math.exp(cutoff))
                    assert bias <= a+math.exp(cutoff/2)*np.linalg.norm(p)+TOL
                checks += 1
    for m in (2, 3, 4):
        for a in (0, 0.125, 0.5, 0.875, 1):
            tags = [(1-a)*np.eye(m)/m + a*np.diag(j) for j in np.eye(m)]
            spec = np.diag(tags[0])
            cost = math.log(m)+sum(t*math.log(t) for t in spec if t > 0)
            assert cost <= a*math.log(m)+TOL
            ptr = sum(tags[j][j, j] for j in range(m))/m
            upper = tn(half_difference([1/m]*m, I/2, Z/2, tags))
            assert abs(ptr-(a+(1-a)/m)) < TOL and ptr <= upper+TOL
            if a == 1:
                assert abs(upper-1) < TOL
    print(f"Route records: {checks} complex tag cases and 15 mixed label constructions passed")


def weights(d, horizon):
    """Exact first-hit probabilities with common denominator 2**horizon."""
    out = []
    for t in range(d, horizon+1, 2):
        count, remainder = divmod(d*math.comb(t, (t-d)//2), t)
        assert not remainder
        out.append(count << (horizon-t))
    return out


def sign_sums(w):
    s = [0]
    for t in w:
        s = [u-t for u in s] + [u+t for u in s]
    return s


def exact_bias(w):
    """Mean absolute Rademacher sum, by sorting two half-lists of integers."""
    cut = len(w)//2
    right = sorted(sign_sums(w[cut:]))
    prefix = [0]
    for t in right:
        prefix.append(prefix[-1]+t)
    answer = 0
    for z in sign_sums(w[:cut]):
        i = bisect_left(right, -z)
        answer += (len(right)-2*i)*z + prefix[-1]-2*prefix[i]
    return Fraction(answer, 2**len(w))


def check_walks():
    # Independent walk recursion. No returning branch after first arrival.
    total = 0
    for d in range(1, 12):
        horizon = 100
        pos = {d: 1}
        hits = []
        for tick in range(1, horizon+1):
            new = {}
            hit = 0
            for j, count in pos.items():
                for k in (j-1, j+1):
                    if k == 0:
                        hit += count
                    else:
                        new[k] = new.get(k, 0)+count
            pos = new
            if tick >= d and (tick-d) % 2 == 0:
                hits.append(hit << (horizon-tick))
            else:
                assert not hit
            total += 1
        assert hits == weights(d, horizon)
        assert sum(hits)+sum(pos.values()) == 2**horizon
    print(f"First hits: {total} direct walk steps passed")
    print("Finite horizon T=d^2. Exact rational calculations, rounded for display.")
    print(" d  slots      hit q       bias     P_success   P_tagged")
    for d in (2, 3, 4, 5, 6, 7, 8, 9):
        w = weights(d, d*d)
        den = 2**(d*d)
        q = Fraction(sum(w), den)
        a = exact_bias(w)/den
        if d <= 5:
            assert a == Fraction(sum(map(abs, sign_sums(w))), 2**len(w)*den)
        v = Fraction(sum(t*t for t in w), den*den)
        assert a <= q and a*a <= v <= 3*a*a
        print(f"{d:2d} {len(w):6d}  {float(q):.8f}  {float(a):.8f}  "
              f"{float((1+a)/2):.8f}  {float((1+q)/2):.8f}")
    print("Scaling at T=d^2. Recurrence sums (no simulation).")
    print("  d          hit q      d^2 sum p^2      d^2 max p")
    for d in (16, 64, 256, 512):
        p = math.ldexp(1.0, -d)
        vals = []
        for t in range(d, d*d+1, 2):
            vals.append(p)
            p *= t*(t+1)/((t+2)**2-d*d)
        q = math.fsum(vals)
        v = d*d*math.fsum(z*z for z in vals)
        peak = d*d*max(vals)
        assert abs(q-math.erfc(1/math.sqrt(2))) < 1.0/d
        assert abs(v-2/(math.e*math.pi)) < 1.0/d
        assert abs(peak-math.sqrt(54/math.pi)*math.exp(-1.5)) < 1.0/d
        print(f"{d:3d}     {q:.8f}       {v:.8f}     {peak:.8f}")
    print("Verified the finite checks. The asymptotic statements are proved in Bath.md.")


if __name__ == "__main__":
    check_readout()
    check_tags()
    check_walks()
