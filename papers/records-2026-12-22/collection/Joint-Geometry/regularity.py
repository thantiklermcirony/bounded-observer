"""Exact bounds for Regularity.md and a separate ten-bit numerical replay."""
from cmath import exp
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial, fsum, pi, sin, sqrt, tau

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

d = 1024
delta = Q(1, 100000)
Smin = 10**11
area = Q(1024 * factorial(5)**2, factorial(11))
assert area == Q(256, 693)
# b' has its largest absolute value at u=t(1-t)=2/9.
assert 5120 * Q(2, 9)**4 / 3 < 5
for u in (0, Q(1, 6), Q(1, 4)):
    assert abs(20480 * u**3 * (1 - Q(9, 2)*u)) <= 40
assert Smin * delta**2 * area / 4 < Q(3, 2)
assert d/2 < 23**2 and d/4 == 16**2


def multiply(x, y):
    """Product rule for absolute bounds on a value and two derivatives."""
    a, b, c = x
    h, j, k = y
    return a*h, b*h + a*j, c*h + 2*b*j + a*k


def add(x, y):
    return tuple(a+b for a, b in zip(x, y))


signal = (1, 5, 40)
comp = multiply(multiply(signal, signal), (1, 1, 5))
assert comp == (1, 11, 155)
T = (84, 1680, 53760)  # Bounds for S*T and its two V derivatives.
gate = add(multiply((36, 12, 5), T),
           multiply((36, 12, 2), tuple(Q(x, Smin) for x in multiply(T, T))))
rounded = (3100, 62000, 2000000)
assert all(x < y for x, y in zip(gate, rounded))


def certificate(name, low, high, terms):
    v, schur, gap, energy = Q(1), Q(3, 2), Q(1), Q(3, 4)
    cross = Q(0)
    for r, scale, bounds in terms:
        a, b, c = (scale*x for x in bounds)
        v -= 2*a/low + b + 32*r*(a/low+b)
        schur -= 2*a + 2*high*b + high**2*c + 32*r*high**2*c
        cross += r*(a+high*b)
        gap -= (1+32*r)*(b+high*c)
        energy -= 32*r*a
    schur -= 2048*cross**2
    assert min(v, schur, gap, energy) > 0
    # Print only strict lower bounds, rounding down to thousandths.
    margins = [((1000*x).numerator - 1) // (1000*x).denominator
               for x in (v, schur, gap, energy)]
    print(name, *(f">{n//1000}.{n%1000:03d}" for n in margins))


print("Rational lower bounds on v0, Schur complement, gap/s, (e/S^2-s)/s^2")
certificate("additive", 1, 2, [(23, delta, signal)])
certificate("compensated", 1, 2, [(23, delta, signal), (16, delta**2, comp)])
certificate("all gates", Q(1, 2), 6, [(16, Q(1, Smin), rounded)])

# Pointwise upper and lower ratios at k=1 (no quadrature).
assert Q(54, 100)**2 < Q(2, 3)**3 and Q(81, 100)**2 < Q(2, 3)
assert ((3+2*delta)/(4+2*delta))**3 < Q(65, 100)**2
assert (3+2*delta+delta**2)/(4+2*delta+delta**2) < Q(87, 100)**2
for num, bound in ((54, 74), (16, 24)):
    x = Q(num, 100)*Q(157, 100)
    assert x - x**3/6 > Q(bound, 100)
print("k=1 exact bounds on ideal Y+ fractions: additive >0.87, compensated <0.38")


def upper_tail(n, k, p):
    return sum(comb(n, j)*p**j*(1-p)**(n-j) for j in range(k, n+1))


for n in range(1, 100):
    for k in range(1, n+1):
        e0 = upper_tail(n, k, Q(2, 5))
        e1 = 1-upper_tail(n, k, Q(85, 100))
        if max(e0, e1) < Q(1, 100):
            break
    else:
        continue
    break
else:
    raise AssertionError("Missing tail bound")
print("With probability allowance 0.02: n", n, "threshold", k,
      "errors %.8f %.8f" % (e0, e1))


def bump(t):
    return 1024*(t*(1-t))**5 if 0 <= t <= 1 else 0.


def rates(t, k):
    V = 1+t
    z = float(delta)*bump(t)
    a, b, h = (sqrt(1+V+i*z+k) for i in range(3))
    u, w = sqrt(1+V), sqrt(1+V+z)
    extra = 2*(z/(u+w))**2
    factor = 2/(sqrt(3)*V)
    single = factor*z/(a+b)
    base = -2*factor*z**2/((a+b)*(b+h)*(a+h))
    correction = factor*extra/(sqrt(1+V+2*z+k+extra)+h)
    return single, base, base+correction


def integrate(k, n):
    values = [rates(i/n, k) for i in range(n+1)]
    return tuple(fsum((1 if i in (0, n) else 4 if i % 2 else 2)*x
                      for i, x in enumerate(column))/(3*n)
                 for column in zip(*values))


def replay(phi, D, y_test, faults):
    """Suppress the common phase. Store only occupied bit strings."""
    state = {(0,)*10: 1.}
    areas = []

    def flip(target, condition=lambda x: True, active=True):
        nonlocal state
        areas.append(pi if active else 0.)
        if active:
            state = {x[:target]+(x[target]^int(condition(x)),)+x[target+1:]: a
                     for x, a in state.items()}

    def hadamard(target):
        nonlocal state
        areas.append(pi)
        out = {}
        for x, a in state.items():
            for j in (0, 1):
                y = x[:target]+(j,)+x[target+1:]
                out[y] = out.get(y, 0.) + a*(-1)**(j*x[target])/sqrt(2)
        state = out

    def phase(target, angle):
        areas.append(angle)
        for x in state:
            state[x] *= exp(-1j*angle*x[target])

    if y_test:
        flip(0)
    else:
        hadamard(0)
    hadamard(1)
    for x in state:
        state[x] *= exp(-1j*(phi*(x[0]+x[1])+D*x[0]*x[1]))
    for j in range(2):
        phase(j, (-phi) % tau)
    phase(1, pi/2 if y_test else 0.)
    hadamard(1)
    for j in (0, 1):
        for m in range(3):
            flip(2+3*j+m, lambda x: x[j])
    for j, error in enumerate(faults):
        flip(2+3*j+error, active=error >= 0)
    for j in (0, 1):
        flip(8+j, lambda x: sum(x[2+3*j:5+3*j]) >= 2)
    assert len(areas) == 16 and all(0 <= a <= tau for a in areas)
    assert all(x[:2] == x[8:] for x in state)
    assert abs(sum(abs(a)**2 for a in state.values())-1) < 1e-12
    return sum(abs(a)**2 for x, a in state.items()
               if (x[9] == 0 if y_test else x[8] == x[9]))


print("Numerical replay, separate from the rational certificate")
S = -pi/(2*integrate(0, 8192)[1])
assert S > Smin
print("Retuned S %.10e" % S)
count = 0
for k in (0, 1):
    fine, coarse = integrate(k, 8192), integrate(k, 4096)
    assert max(S*abs(x-y) for x, y in zip(fine, coarse)) < 1e-7
    phi, add_D, comp_D = (S*x for x in fine)
    print("k", k, "single %.6f, correction area %.8f" % (phi, (-phi) % tau))
    for name, D in (("additive", add_D), ("compensated", comp_D)):
        if k == 0 and name == "compensated":
            assert abs(D) < 1e-12
            D = 0.
        probs = ((1+sin(D/2)**2)/2, (1-sin(D))/2)
        for y_test, expected in enumerate(probs):
            for faults in product(range(-1, 3), repeat=2):
                assert abs(replay(phi, D, y_test, faults)-expected) < 1e-7
                count += 1
        print(name, "D %+.8f, equal %.8f, Y+ %.8f" % (D, *probs))
print(count, "ten-bit replays passed across both readings and both settings")
