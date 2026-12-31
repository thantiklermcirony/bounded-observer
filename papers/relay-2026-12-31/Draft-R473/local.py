"""R473. Exact path counts, constructive phase tests and control experiments."""
from math import pi, sin, isqrt
import numpy as np


def area(q, d):
    return max(0, q-d)**2//4


def dp(d, limit):
    # z is position. t is net use of the phase. Track frequency extremes.
    # An idle also represents an exchange along either transverse axis.
    states = {(0, 0): (0, 0)}
    for q in range(limit+1):
        global_high = max(b for a, b in states.values())
        global_low = min(a for a, b in states.values())
        paired = max(b-a for a, b in states.values())
        assert global_high == area(q, d) == -global_low == paired
        for (z, _), (a, b) in states.items():
            assert abs(z) <= q and a <= b
        yield q, global_high, paired
        new = dict(states)
        for (z, t), (a, b) in states.items():
            h = max(0, z-d)
            for dz, dt in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                y = z+dz, t+dt
                lo, hi = new.get(y, (10**9, -10**9))
                new[y] = min(lo, a+h*dt), max(hi, b+h*dt)
        states = new


def word(k, m, sign):
    # Build a common-endpoint path of prescribed area. t advances one unit
    # for Z and goes back one for z. X moves right by one.
    h = k//2
    r = k-h
    assert 0 <= m <= h*r
    if not r:
        return ""
    a, b = divmod(m, r)
    first = "X"*a+sign*(r-b)
    tail = ("X"+sign*b) if b else ""
    return first+tail+"X"*(h-a-int(b>0))


def phase(path, d, mu, slope):
    z = 0
    t = 0
    out = 1.+0j
    for c in path:
        if c == "X":
            z += 1
        else:
            s = 1 if c == "Z" else -1
            out *= np.exp(1j*s*(mu+slope*max(0, z-d)))
            t += s
    return z, t, out


def witness(q, d, w, known):
    k = max(0, q-d)
    prefix = "X"*min(q, d)
    m = min(area(q, d), w//(4 if known else 2))
    a = prefix+word(k, m, "Z")
    b = prefix+word(k, m if known else 0, "z" if known else "Z")
    assert len(a) == len(b) == q
    for mu in (0, .187, -2.018):
        rays = []
        for slope in (0, 2*pi/w):
            x, y, u = phase(a, d, mu, slope)
            r, s, v = phase(b, d, mu, slope)
            assert x == r and (known or s == y)
            if known:
                u *= np.exp(-1j*y*mu)
                v *= np.exp(-1j*s*mu)
            rays.append(u*v.conjugate())
        assert abs(rays[0]-1) < 1e-11
        obs = abs(rays[0]-rays[1])/2
        assert abs(obs-sin(pi*m*(2 if known else 1)/w)) < 1e-11
        if mu == 0:
            ref = rays
        else:
            assert max(abs(u-v) for u, v in zip(ref, rays)) < 1e-11
    return obs


def unknown_failure():
    # At d=0 after 2 calls, compare the optimal calibrated paths XZ and Xz
    # to two balanced paths XZ and ZX. Average over a constant common phase.
    for a, b, expected in (("XZ", "Xz", 0.), ("XZ", "ZX", sin(pi/128))):
        mean = []
        for slope in (0., 2*pi/128):
            rs = []
            for u in range(9):
                mu = 2*pi*u/9
                rs.append(phase(a, 0, mu, slope)[2]*phase(b, 0, mu, slope)[2].conjugate())
            mean.append(sum(rs)/len(rs))
        assert abs(abs(mean[0]-mean[1])/2-expected)<1e-12
        print(a,b,"distance after phase averaging %.9f"% (abs(mean[0]-mean[1])/2))


if __name__ == "__main__":
    count = 0
    for d in [0, 1, 3, 9, 15, 40]:
        for q, _, _ in dp(d, 60):
            count += 1
    print("path-frequency budgets checked:", count)
    tests = 0
    for w in range(64, 261, 4):
        for d in (0, 1, 7, 40):
            for known in (False, True):
                end = d+isqrt((1 if known else 2)*w-1)+1
                for q in range(max(0,d-1),end+2):
                    x = witness(q, d, w, known)
                    assert (x>1-1e-10) == (q>=end)
                    assert (x>1e-10) == (q>=d+2)
                    tests += 1
    print("coherent witnesses in three reference phases:", tests)
    unknown_failure()
    print("d=40 w=128. Distance, then equal-prior success.")
    print(" q     known        blind       known        blind")
    for q in (40, 41, 42, 44, 48, 50, 51, 52, 55, 56):
        a, b = [witness(q,40,128,k) for k in (True,False)]
        print("%2d   %.8f   %.8f  %.8f   %.8f"%(q, a, b, .5+.5*a, .5+.5*b))
