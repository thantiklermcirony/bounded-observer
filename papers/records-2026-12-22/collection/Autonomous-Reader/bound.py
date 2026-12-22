"""Exact rational checks for the scalar inequalities in Bound.md. Python 3."""
from fractions import Fraction as Q
from math import factorial

if not __debug__:
    raise RuntimeError("Checks require assertions enabled.")


def q(number):
    return Q(str(number))


def qs(*numbers):
    return tuple(map(q, numbers))


def report(label, values):
    print(label, " ".join(f"{float(x):.9f}" for x in values))


# Write all decimal constants as rationals before doing arithmetic.
pi0, F, G, L, K, v = qs(3.14, .62, .14, .203, 3.203, 4.85)
assert 1 / (q(.45) * 4 * pi0 * q(.95)**3 / 3) < F
assert 3 / q(.95)**3 < q(3.5)
assert 16 * q(1.2)**2 < 24
assert q(.15)**2 < 4 * q(.05) * q(.2)
assert 54 * Q(1, 4) * (Q(1, 2)-Q(9, 64)) > v
dv, ddv = qs(4, 1.7), q(2.23)
assert 24 * Q(8, 3) / 16 <= dv[0] and 24 * Q(10, 9) / 16 <= dv[1]
assert 24 * (Q(8, 3)**2 / 192 + Q(8, 9) / 16) < ddv

# Bound sinh(z)/z up to z=1.51*2/3. All terms are positive.
z = q(1.51)*Q(2, 3)
series = sum(z**(2*j) / factorial(2*j+1) for j in range(5))
series += z**10 / factorial(11) / (1 - z*z/(12*13))
assert series < q(1.18)
assert q(1.18) * (q(.125)*q(.75) + q(.625)*q(.125)) < L
assert K == L + 4*q(.75)
assert v-K*F*G > q(4.57) and F/(v-K*F*G) < G
lip = K*F**2/(v-K*F*G)**2
assert lip < q(.06)
d = v-2*K*G*F
df, dg = qs(24.8, 12.4), qs(6.3, 3.15)
ddf, ddg = qs(5952, 496, 1488), qs(1590, 180, 400)
assert df == (20*2*F, 10*2*F)
assert ddf == (20**2*24*F, 20*10*4*F, 10**2*24*F)
first = [((1+K*G**2)*df[i]+dv[i]*G)/d for i in range(2)]
second = []
for k, (i, j) in enumerate([(0, 0), (0, 1), (1, 1)]):
    val = ((1+K*G**2)*ddf[k]+ddv*G+dv[i]*dg[j]+dv[j]*dg[i]
           + 2*K*(F*dg[i]*dg[j]+G*(dg[i]*df[j]+dg[j]*df[i])))/d
    second.append(val)
    assert val < ddg[k]
assert all(a < b for a, b in zip(first, dg))
report("Inverse map norm and contraction", [F/(v-K*F*G), lip])
report("Switch derivatives t, y, tt, ty, yy", first+second)

early, A, J, cap, length = qs(.131, .776, .92, 1.041, 1.03)
assert q(.51)**2 / 2 < early
assert q(.51)*q(1.51)-q(.51)**2/2+q(.52)**2/2 < A
assert A*q(1.18) < J and q(1.01)*length < cap
assert q(.776)*F < q(.482)
D = q(.05)*dg[0]+q(1.05)*dg[1]
assert D < q(3.63)
D = q(3.63)
Dh = [q(.05)*ddg[i]+q(1.05)*ddg[i+1] for i in range(2)]
P, C, Pd, Cd = qs(1.09, .141, 4.6, 4.25)
data = [1+A*(G*C+4*G**2*P), J*G*P,
        q(.01)+A*(G*Cd+4*G**2*Pd+D*(C+8*G*P)), J*(G*Pd+D*P)]
assert all(a < b for a, b in zip(data, [P, C, Pd, Cd]))
report("Bootstrap right sides for signal, probes and spatial derivatives", data)
res, dres = C+4*G*P, Cd+4*(D*P+G*Pd)
S, Sd = qs(5.2, 2.6), qs(398, 441)
for i in range(2):
    raw = P*res*dg[i]
    grad = (Pd*res+P*dres)*dg[i]+P*res*Dh[i]
    assert raw < S[i] and grad < Sd[i]
    report("Label source and spatial derivative " + ["time", "rod"][i], [raw, grad])

budget = q(.0001)
delta = q(.0001)
for window, ceiling in [(A, q(.07)), (cap, q(.09))]:
    shift = [window*s*budget for s in S]
    space = [window*d*budget for d in Sd]
    time = [(length*s+window*d)*budget for s, d in zip(S, Sd)]
    assert max(shift) < q(.01) and max(space) < q(.05)
    normsq = sum(a*a for a in space+time)
    assert normsq < ceiling**2
    report("Shift, space and time bounds for both labels", shift+space+time)
    report("Squared operator norm upper estimate", [normsq])
    assert max(shift)+2*delta < q(.01) and max(space)+2*delta < q(.05)
    perturbed = sum((a+2*delta)**2 for a in space)+sum((a+3*delta)**2 for a in time)
    assert perturbed < ceiling**2
    report("Squared norm estimate including initial velocity perturbations", [perturbed])

# Integrated bias. Control each angular or temporal direction in the derivative
# estimate before integrating the operator norm. The bump is radial.
eta = P*J*G*q(.482)+q(.482)*(C+8*G*P)
loss = (L+6)*G*F
assert eta < q(.725)
assert (P*(v+q(.06))+q(.725))/(v-loss) < q(1.42)
assert 1/(1-q(.07))**4 < q(1.34)
assert (dv[0]+q(1.8))*q(.01) < q(.06)
variation = [2/q(.45), q(3.5)]
tv = qs(8, 5.2)
for i in range(2):
    ci = dv[i]+K*G*df[i]+L*F*dg[i]
    assert variation[i]+ci/q(4.57) < tv[i]
    report("Switch derivative numerator " + ["time", "rod"][i],
           [ci, variation[i]+ci/q(4.57)])
errors = [q(1.42)*q(1.34)*(early+A)*s*t for s, t in zip(S, tv)]
assert errors[0] < 72 and errors[1] < 24
report("Error coefficients before rounding", errors)
report("Uniform absolute error divided by input scale", [96*budget])
extra = q(1.42)*q(1.34)*(q(.51)+q(1.51))*sum(tv)
assert extra < 51
report("Initial velocity coefficient before rounding", [extra])
print("All rational inequalities passed.")
