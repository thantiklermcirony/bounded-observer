"""Exact histogram distance to three classical states at perfect coherence.

Run with python -B three_gap.py. No third-party packages or other files.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, permutations
from math import factorial

P = (256, 64, 400, 196, 9, 99)
ONE = tuple(Q(x, 1024) for x in P)
TRIPLES = ((0, 1, 2), (0, 1, 3), (0, 2, 3))


def tails(p):
    return tuple(sum(p[k:]) for k in range(6))


def det(u, v, w):
    a,b,c = u
    d,e,f = v
    g,h,i = w
    return a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g)


def minors(s):
    cols = [s[i:i+3] for i in range(4)]
    return tuple(det(cols[i], cols[j], cols[k]) for i,j,k in TRIPLES)


def gap(x):
    return 6144*x**3 - 6800*x**2 + 2072*x - 65


def along(x):
    p = list(ONE)
    p[3] -= x
    p[4] += x
    return tails(p)


def identities():
    s = tails(ONE)
    assert s == (1,Q(3,4),Q(11,16),Q(19,64),Q(27,256),Q(99,1024))
    assert minors(s) == (Q(-3,32),Q(-5,128),Q(-5,256))
    # The minors have degree at most three and the gap at most six.
    for j in range(7):
        x = Q(j, 100)
        d,e,f = minors(along(x))
        assert d == -Q(3,32)+x/8
        assert e == -Q(5,128)+7*x/32
        assert f == -Q(5,256)+31*x/64-x*x
        assert 16384*(e*e-3*d*f) == gap(x)
    lo,hi = Q(35,1000),Q(36,1000)
    assert gap(lo) < 0 < gap(hi) and 2072-13600*hi > 0
    for _ in range(70):
        m = (lo+hi)/2
        if gap(m) < 0:
            lo = m
        else:
            hi = m
    assert gap(lo) < 0 < gap(hi)
    print("Histogram optimum strictly between",lo,"and",hi)
    print("Approximation %.15f" % float(lo))


def mixed(x, y, z):
    # Homogeneous polarization. All tails include the zeroth coordinate.
    orderings = list(permutations((x,y,z)))
    value = tuple(sum(det(s[i:i+3], t[j:j+3], u[k:k+3])
                      for s,t,u in orderings) for i,j,k in TRIPLES)
    # Independent cubic finite differences. Neither formula divides by 6 yet.
    def add(*args):
        return tuple(map(sum, zip(*args)))
    plus = [minors(v) for v in (x,y,z,add(x,y,z))]
    minus = [minors(v) for v in (add(x,y),add(y,z),add(z,x))]
    assert value == tuple(a-b for a,b in zip(map(sum,zip(*plus)),map(sum,zip(*minus))))
    return value


def certificate():
    # Scale by 128000 to represent p + (9/250)(e_i-e_j) in integers.
    scale = 128000
    base = tuple(125*x for x in P)
    assert sum(base) == scale
    vectors = [tails(base)]
    labels = ["center"]
    for i,j in permutations(range(6),2):
        p = list(base)
        p[i] += 4608
        p[j] -= 4608
        assert Q(4608,scale) == Q(9,250)
        vectors.append(tails(p))
        labels.append((i,j))
    precise = labels.index((4,3))
    den = 6*scale**3
    checked, exceptions = 0, []
    min_d = min_slack = None
    for ijk in combinations_with_replacement(range(31),3):
        d,e,f = mixed(*(vectors[i] for i in ijk))
        slack = 3*d*f-e*e
        if ijk == (precise,)*3:
            assert slack < 0
            exceptions.append(ijk)
            continue
        assert -50*d > 3*den and 4000*slack > den**2
        if min_d is None or -d < min_d[0]:
            min_d = (-d,ijk)
        if min_slack is None or slack < min_slack[0]:
            min_slack = (slack,ijk)
        checked += 1
    assert checked == 5455 and len(exceptions) == 1
    print("Two polarization methods agree on 5456 unordered triples.")
    print("Positive definite on 5455 triples. Only (4,3) repeated three times excluded.")
    print("Minimum -D", Q(min_d[0],den), [labels[i] for i in min_d[1]])
    print("Minimum 3DF-E^2", Q(min_slack[0],den**2), [labels[i] for i in min_slack[1]])


def attaining_model():
    # Matrix entries are rational functions of the exact root.
    # Test by enclosing lambda, then prove the residual identities as polynomials.
    a,b = Q(11,100),Q(12,100)
    def lam(x):
        return (5-28*x)/(12*(3-4*x))
    assert a < lam(Q(36,1000)) < lam(Q(35,1000)) < b
    s1,s2,s3 = tails(ONE)[1:4]
    assert s1-b >= Q(63,100) and s1-a <= Q(64,100)
    assert s2-2*b*s1+a*a > Q(51,100)
    assert s2-2*a*s1+b*b < Q(54,100)
    assert s3-3*b*s2+3*a*a*s1-b**3 > Q(5,100)
    assert s3-3*a*s2+3*b*b*s1-a**3 < Q(11,100)
    assert b + Q(54,63) < 1 and b + Q(11,51) < 1

    # At the root, e^2 = 3*d*f. This identity is equivalent to b_char=3*lambda^2.
    # Check the residual identities for ticks 4 and 5. After the cubic
    # cancellation in r**3+w, clearing 27*d**3 gives degree at most 5.
    for j in range(7):
        x = Q(j, 100)
        s = along(x)
        d,e,f = minors(s)
        r = lam(x)
        u = s[1]-r
        v = s[2]-2*r*s[1]+r*r
        w = s[3]-3*r*s[2]+3*r*r*s[1]-r**3
        assert 3*r*d == e
        A = ((r,u,0), (0,r,v/u), (w/v,0,r))
        row = (1,0,0)
        model = [sum(row)]
        for _ in range(5):
            row = tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*A))
            model.append(sum(row))
        assert tuple(model[:4]) == s[:4]
        err = (e*e-3*d*f)/(3*d*d)
        assert s[4]-model[4] == err*(s[2]-s[1]**2)
        assert s[5]-model[5] == err*(s[3]-s[1]*s[2]+3*r*(s[2]-s[1]**2))
    print("Cycle row bounds and exact polynomial identities passed.")


def threshold_audit():
    # Separate check of the five-tick threshold polynomials.
    # Each cleared polynomial identity has degree at most 12.
    for j in range(15):
        z = Q(j,17)
        s = [Q(1)]
        x = (Q(1,2), Q(1,4), -z/2)
        for _ in range(5):
            u,v,w = x
            s.append(u+v)
            x = (v/2, (2*u+v-2*w)/4, z*(v-w)/2)
        d,e,f = minors(s)
        h = det(s[1:4],s[2:5],s[3:6])
        g,a = 1-3*z, 18*z*z-35*z+7
        assert h == -z*(1+z)**3/512
        assert d == 3*z*(1+z)*g/128
        assert e*12*g == d*a
        assert f*24*g == d*(11*z*z-17*z-4)
        assert -h*12*g == d*(1+z)**2
        t,b,c = a/(12*g),(11*z*z-17*z-4)/(24*g),(1+z)**2/(12*g)
        assert 288*g*g*(c+t*b) == 198*z**4-763*z**3+480*z*z-3*z-4
        assert 1296*g*g*(3*b-t*t) == -64-1000*g+89*g*g-78*g**3-36*g**4
        y = (7+4*z)/12 - 4*c/(3*t)
        assert 12*a*y == 33-249*z-30*z*z+72*z**3
        assert 144*g*a*(y*(1-t)+b+c/t) == 141-1296*z+2385*z*z+294*z**3+1656*z**4-1296*z**5
        assert 2048*(s[5]*s[3]-s[4]**2) == 4+14*z+27*z*z+4*z**3-13*z**4
        assert 512*(s[5]-s[4]*s[1]) == -9-18*z+28*z*z+24*z**3-16*z**4
        assert 512*(s[5]*s[1]-s[4]*s[2]) == (1-z)*(20*z**3-18*z*z-33*z+5)
    print("Threshold polynomial identities passed by rational interpolation.")


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    threshold_audit()
    identities()
    certificate()
    attaining_model()
    # exp(x) exceeds the finite sum for x>0.
    exponent = 2*14400*Q(7,400)**2
    assert sum(exponent**i/factorial(i) for i in range(30)) > 6200
    print("Fixed independent 14400-shot error bound below 1 percent per side.")


if __name__ == "__main__":
    main()
