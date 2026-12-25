"""Equilibrium mixer test. Finite oscillators computed without external packages."""
from fractions import Fraction as F
from math import comb, exp, factorial, floor, fsum, log, log2, sqrt


def matrix(rows, cols, entry):
    return [[entry(i, j) for j in range(cols)] for i in range(rows)]


def eye(n):
    return matrix(n, n, lambda i, j: float(i == j))


def tr(a):
    return fsum(row[i] for i, row in enumerate(a))


def transpose(a):
    return list(zip(*a))


def multiply(a, b):
    cols = transpose(b)
    return [[fsum(r*s for r, s in zip(row, col)) for col in cols] for row in a]


def scaled(a, k):
    return [[v*k for v in row] for row in a]


def add(a, b):
    return [[v+w for v, w in zip(row, col)] for row, col in zip(a, b)]


def norm(a):
    return max(fsum(abs(v) for v in row) for row in a)


def exponential(a):
    # Real symmetric or real skew matrices. Scale to norm at most 1/2.
    n = max(0, 2+floor(log2(max(0.25, norm(a)))))
    term = result = eye(len(a))
    for j in range(1, 23):
        term = scaled(multiply(term, a), 2.0**(-n)/j)
        result = add(result, term)
    for _ in range(n):
        result = multiply(result, result)
    return result


def diagonal(values):
    return matrix(len(values), len(values), lambda i, j: values[i] if i == j else 0.)


def unitary(a):
    assert norm(add(multiply(a, transpose(a)), scaled(eye(len(a)), -1))) < 5e-11


def mixing(m, cut):
    # Total occupation m. Copy A occupation is the basis index on full blocks.
    if m > cut:
        return eye(2*cut+1-m)

    def element(k, i):
        coeff = sum(comb(i, r)*comb(m-i, k-r)*(-1)**(m-i-k+r)
                    for r in range(max(0, k-m+i), min(k, i)+1))
        return coeff*sqrt(factorial(k)*factorial(m-k) /
                          (2**m*factorial(i)*factorial(m-i)))

    return matrix(m+1, m+1, element)


def gain(cut, weights):
    v = loss = cross = 0.
    rotations = [mixing(m, cut) for m in range(2*cut+1)]
    for u in rotations:
        unitary(u)
    for m in range(2*cut):
        lo, hi = max(0, m-cut), min(m, cut)
        lo1, hi1 = max(0, m+1-cut), min(m+1, cut)
        r, c = hi1-lo1+1, hi-lo+1
        a = matrix(r, c, lambda k, i: sqrt((lo+i+1)/2) if k+lo1 == lo+i+1 else 0.)
        b = matrix(r, c, lambda k, i: sqrt((m-lo-i+1)/2) if k+lo1 == lo+i else 0.)
        act = multiply(multiply(rotations[m+1], a), transpose(rotations[m]))
        ref = scaled(add(a, b), 1/sqrt(2))
        w = weights[lo]*weights[m-lo]+weights[lo1]*weights[m+1-lo1]
        delta = add(act, scaled(ref, -1))
        if m < cut:
            assert norm(delta) < 2e-10
        for i in range(r):
            for j in range(c):
                v += w*act[i][j]**2
                loss += w*delta[i][j]**2
                cross += w*act[i][j]*ref[i][j]
    assert abs(2*(v-cross)-loss) < 1e-12
    assert loss > 0
    return loss/(2*v), v


def example(n, beta, d):
    w = [exp(-beta*i) for i in range(n+1)]
    z0 = fsum(w)
    w = [val/z0 for val in w]
    loss, v = gain(n, w)
    gamma = diagonal(w)
    h = diagonal(list(range(n+1)))
    a = matrix(n+1, n+1, lambda i,j: sqrt(i/2) if i == j+1 else 0.)
    q = add(a, transpose(a))
    p = add(a, scaled(transpose(a), -1))  # -i times physical momentum
    assert abs(v-tr(multiply(gamma, multiply(q, q)))) < 1e-11

    def pulse(t):
        u = exponential(scaled(p, t))
        unitary(u)
        return multiply(multiply(u, gamma), transpose(u))

    def delta(rho, obs):
        return tr(multiply(add(rho, scaled(gamma, -1)), obs))

    r = pulse(d)
    x, work = delta(r, q), delta(r, h)
    tilt = exponential(add(scaled(h, -beta), scaled(q, beta*d)))
    z = tr(tilt)
    tilt = scaled(tilt, 1/z)
    psi = log(z/z0)
    # beta W = D(r || tilt) + beta*d*x - psi since r is a unitary copy.
    gap = beta*work-beta*d*x+psi
    assert gap > -1e-11
    # Same control amplitude. Check one split and the exact thermal response.
    residual = work-2*delta(pulse(d/sqrt(2)), h)
    chi = 2*(1-exp(-beta))/(1+exp(-beta))*v/beta
    assert abs(chi-(1-(n+1)*w[-1])/beta) < 1e-12
    assert abs(1-beta*chi) > 1e-10
    assert 0 < x < d and 0 < work < d*d/2
    def source(s):
        t = exponential(add(scaled(h, -beta), scaled(q, s)))
        z = tr(t)
        t = scaled(t, 1/z)
        radius = sqrt(fsum((t[i][j]-gamma[i][j])**2/w[j]
                           for i in range(n+1) for j in range(n+1)))
        return log(z/z0), radius

    # Transfer the pressure residual at 1/16 source to the full source.
    t = beta*d
    L = 8
    data = [source(t/(2**(k/2))) for k in range(L+1)]
    defect = sqrt(2*v*loss)
    budget = 0.
    for k in range(L):
        a, ra = data[k]
        b, rb = data[k+1]
        step = t*2**(-k/2)*defect*max(ra, rb*sqrt(2+rb**2))
        assert abs(a-2*b) <= step+1e-12
        budget += 2**k*step
    target = chi*t*t/2
    budget += 2**L * abs(data[-1][0] - target/(2**L))
    assert abs(psi-target) <= budget+1e-11
    # At finite cutoff the actual isothermal energy differs by the entropy shift.
    xt = delta(tilt, q)
    wt = delta(tilt, h)
    entropy = beta*wt-t*xt+psi
    assert abs(beta*wt-xt**2/(2*chi)) <= abs(entropy)+(xt-chi*t)**2/(2*chi)+budget+1e-11
    return ((loss, d-x, d*d/2-work, abs(residual), gap, abs(xt-d)),
            (abs(psi-target), budget))


def hidden():
    a, b = F(1), F(4)
    pulse = (a+b)/2
    thermal = 2*a*b/(a+b)
    assert pulse/2 == F(5,4) and thermal/2 == F(4,5)
    # amplitudes x_i = r_i/sqrt(2) with observable (x_1+x_2)/sqrt(2) = 1
    r1, r2 = thermal/a, thermal/b
    assert r1+r2 == 2 and (a*r1*r1+b*r2*r2)/4 == thermal/2
    assert (pulse-thermal)/2 == F(9,20)
    print("Two-frequency energy at unit load, pulse / constrained / gap:",
          pulse/2, thermal/2, (pulse-thermal)/2)


def four_ports():
    r = matrix(4, 4, lambda i, j: F(1, 2)-int(i == j))
    assert all(sum(row)==1 for row in r)
    for i in range(4):
        for j in range(4):
            assert sum(r[i][k]*r[j][k] for k in range(4))==int(i==j)
    q, k = (1, 2, 3, 4), (2, -1, 4, -3)

    def change(u):
        return tuple(sum(x*y for x,y in zip(row, u)) for row in r)

    def momentum(u, v):
        return sum(x*y for x,y in zip(u, v))

    assert change(change(q))==q and change(change(k))==k
    assert sum(change(q))==sum(q) and sum(change(k))==sum(k)
    assert momentum(q,k)==momentum(change(q),change(k))==0
    # Multiplicities at the first gap obey a signed count recursion.
    for n in range(1, 17):
        pos, neg = 1, 0
        for _ in range(n):
            pos, neg = 3*pos+neg, pos+3*neg
        assert pos+neg==4**n and pos-neg==2**n
    print("Four ports. Additive totals, zero momentum and 16 count doublings verified.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    hidden()
    four_ports()
    print("Two truncated oscillators. beta = log(4), pulse d = 0.9.")
    print("Cut    1-g      mean loss  work loss   split err   rel ent     tilt err")
    last = [float('inf')]*6
    extra = []
    for n in (2, 4, 8, 12, 16):
        row, estimate = example(n, log(4), 0.9)
        extra.append((n, estimate))
        assert all(x < y for x, y in zip(row, last))
        print(f"{n:2d}", *(f"{x:10.3e}" for x in row))
        last = row
    print("Log partition shift. Actual quadratic defect / eight-split upper bound")
    for n, estimate in extra:
        print(f"{n:2d}", *(f"{x:10.3e}" for x in estimate))
    print("PASS")
