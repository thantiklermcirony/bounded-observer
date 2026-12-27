"""R283. Pre-cutoff detector energy for the whole three-rail channel.

Assume the unit-rate R282 observations on every coherent rail input
(x,y,z). Empty has probability (|x|^2+|y|^2)/4, AA is zero, and the
AB channel is T(G entrywise input)T*. The marker Gram G has diagonal
one and is feasible in the R282 triangle test. Write r,s,t for the
magnitudes of G12,G13,G23. Costs are 0,2,4,6,8 on empty, AA, AB, BB,
full. A separate failure flag can carry zero detector energy. It is
distinguished from the tested vacuum. All means are per start, including
the unobserved high outcomes before the cutoff. Detector energy is not
total work, battery energy or the cost of preparing the apparatus.

1. Sharp energy effects on all superpositions

A refined Gaussian branch has AB amplitudes (a x,b y,b y,d z)/2.
The vectors (a,b,d) factor G as a sum of outer products, with a b d=0.
Write w,f for its empty and full linear forms. The Gaussian identity is
    w f = (b^2 y^2 - a d x z)/4.
For b nonzero both w,f are multiples of y. On input y the AB total
is 1/2 and twice the sum of |w f| is 1/2. The unit budget forces
|w|=|f|=|b|/2 there, and every other outcome vanishes on y. In
particular BB and tagged failures kill y. On the remaining branches
w is a multiple of x, since its z coefficient must always vanish.
If w is nonzero, f is then a multiple of z only.

Call branches with a d nonzero active. Put A_j=|a|^2, D_j=|d|^2,
U_j=4|w(1,0,0)|^2, V_j=4|f(0,0,1)|^2 on these branches. Then
    U_j V_j=A_j D_j,   sum U_j <= 1,   sum V_j <= 3,
    s <= sum sqrt(A_j D_j) <= sqrt(sum U_j sum V_j).
Thus the full effect dominates F0=diag(0,1,s^2)/4 in positive order.
The active branches and the y branches alone pay this diagonal floor,
so unused off-diagonal amplitudes cannot cancel it.

More precisely write the BB effect as B and full as F0+C. The entire
region is B,C >= 0 and B+C <= D0=diag(1/2,0,(3-s^2)/4). For equality
at the floor, concentrate the 13 edge on one vector with |a d|=s
and set w=x/2, f=-a d z/2 there. For s=0 supply x vacuum separately.
Use w=f=b y/2 on b branches. All residual outer singletons can have
zero w,f. The R282 Instrument construction realizes these zero-Gram
Kraus frames. Add spectral decompositions of B,C and D0-B-C on
separate BB-only, full-only and tagged failure branches, respectively.
This proves sufficiency even for nondiagonal surplus effects.

With zero-energy failures the mean effect is exactly
    Hmin + 6B + 8C,   Hmin = diag(1,4,1+2s^2).
The minimum works simultaneously on every input, as does Hmin+8D0
at the top. If failure is forbidden and only these even sectors exist
the minimum rises to Hmin+6D0. These statements use the measured
probabilities before dividing by the chance of acceptance.

2. Energy spread conditional on a refined branch

For input psi let V(psi) be the sum over pure flags of their probability
times the variance of detector energy on that flag. A zero flag costs
zero. This differs from variance after pooling the flags. Each term is
min_c sum_E p_E (E-c)^2 with unnormalized p_E. Dropping extra BB or
failure terms cannot increase it. Write Vx,Vy,Vz for the basis inputs.
Always Vy=8. Even on a superposition, branches with b nonzero contribute
at least 8|y|^2, because their empty and full masses balance around 4.

Suppose s>0. Define the closed interval [l,h] of lambda in [s^2,1]
obeying
    r^2/(1-lambda) + t^2/(1-s^2/lambda) <= 1,
where zero over zero costs zero. This is exactly the range of a
single 13 edge spending lambda and s^2/lambda at its ends. The
remaining x,z budgets pay the other edges by Cauchy-Schwarz, and
the displayed expression is their minimum total y cost. Conversely
if active totals are A=sum A_j, D=sum D_j then A D>=s^2 and
r^2/(1-A)+t^2/(1-D)<=1. Both A and s^2/D therefore lie in [l,h].
In particular D<=Dmax=s^2/l.

At the simultaneous minimum of the mean effect, no higher surplus
remains. Equality in Cauchy-Schwarz forces U_j to sum to one and
    V_j=s^2 U_j, A_j=lambda_j U_j, D_j=s^2 U_j/lambda_j.
Consequently Vx+Vz/s^2=4. More precisely the possible pairs are
    Vx=4 lambda/(1+lambda), Vz=4 s^2/(1+lambda),  l<=lambda<=h.
Indeed lambda/(1+lambda) is the U-weighted average of lambda_j/(1+
lambda_j). Concavity in lambda_j and convexity in its reciprocal put
lambda between s^2/D and A. Every value is achieved by one active edge.

For a pure input put X=|x|^2, Z=s^2|z|^2, m=(lambda X+Z)/(1+lambda).
At a given pair Vx,Vz the sharp lower bound is
    V(psi) >= 8|y|^2 + 4(m + X Z / m),
with the fraction zero at m=0. On each active branch the three masses
at 0,4,8 are U_j/4 times (X,lambda_j X+Z/lambda_j,Z). Substitution
gives the same formula inside the weighted average with lambda_j.
Convexity of m+XZ/m proves the bound. One active edge attains it
simultaneously on all inputs. At s=0 both outer variances can vanish.

3. Cost of changing the variance target

Without minimizing the mean first, a bound sum V_j <= omega in
[s^2,3] gives the sharp separate minima
    Vx >= 4s^2/(omega+Dmax),   Vz >= 4s^2/(1+h).
Indeed the active terms on x cost at least 4 sum A_j U_j/(A_j+U_j).
Multiplying the summands without the 4 by D_j+V_j gives A_j D_j.
Cauchy-Schwarz proves the first claim. Exchange the two ends for
the second. To attain the first use one edge lambda=l, U=s^2/omega,
V=omega and a separate x vacuum filler. For the second use lambda=h,
U=1, V=s^2. These are individual minima, generally at different maps.

4. What a finite energy reference can do

Assume equal input energies, subtract their common offset, and impose
total energy conservation. For the following obstructions the pure
Gaussian refinement must be valid in definite FINAL environment
energies. Merely knowing that the reduced channel has some Gaussian
decomposition after forgetting those energies is insufficient.

Any y-carrying flag requires all of 0,4,8 above the same residual
energy, so incoming width at least 8 is necessary. At width 8 the
incoming populations have to be (1,2,1)/4 on exactly these three
levels up to translation. Every active flag also connects the two
endpoints, from x vacuum to z full. Hence omega=1 suffices as an
upper bound on sum V_j, by the top population on input z.

These resource bounds are attainable as conserving dilations. Use
the pure reference with those three populations and set every tested
branch's final environment energy to the same baseline. For the
one-edge constructions with s^2 <= U <= 1 the output effects at
0,4,8 are diag(1,1,0)/4, diag(1,2,1)/4, diag(0,1,s^2/U)/4. Each
fits its corresponding initial population times I. At each total
energy, fill the deficit with an orthogonal, separately tagged vacuum
whose environment holds that energy. Divide these output columns by
the square root of the initial population. Their Gram is I, so they
extend to a unitary in that energy sector with enough neutral flags.
The same flag across the three energies restores the prescribed pure
branch on a coherent input. This includes the minimum mean family and
the sharp width-eight Vx bound. This is a joint conserving dilation of
Gaussian output maps, not a gate-by-gate conserving Gaussian circuit.

For s>0 no finite incoming energy support reaches the unrestricted
Vx minimum at omega=3 in this energy-resolved model. Let p_low be
the initial probability strictly below the lowest occupied energy
plus 4. Let Dsolo count |d|^2 on branches with a=b=0. We have
D+Dsolo<=Dmax by the same interval test, since this larger charge to
the z budget still leaves enough for the 23 edge. In the low band a
z input cannot give an active full event, or an AB event carrying
either a or b. Each such branch would require an x or y vacuum at
the same residual energy, below the lowest incoming energy. Thus
    4 p_low <= 3 - sum V_j + Dsolo,
    Vx >= 4s^2/(3 + Dmax - 4 p_low).
This is a strict gap for every fixed finite populated support.

Nevertheless the abstract minimum is the infimum over finite widths.
For m>=2 use m copies of the lambda=l construction with uniform
classical branch weights 1/m, residual energies 4j, j=0,...,m-1.
Set omega_j=min(3,m-j) and U=s^2/omega_j in copy j. Use a pure
reference with populations (q_n+2q_(n-1)+q_(n-2))/4 at 4n where
q_j=1/m on the m sites and zero elsewhere. The x column fits since
it costs (q_n+q_(n-1))/4 there. The y column exhausts the budget.
The z column costs (q_(n-1)+omega_(n-2) q_(n-2))/4, which fits because
(omega_j-1) q_j <= q_(j+1)+q_(j+2). Off-diagonal sector Grams vanish.
Complete the sectors as above. Only the last two copies pay excess
Vx, giving a gap of order 1/m. The low-band bound also has this order
for these reference populations. No optimal rate over all reference
profiles at fixed width is claimed.
"""

from math import sqrt

import numpy as np


I = np.eye(3, dtype=complex)
J = np.fliplr(np.diag([1, -1, 1, -1, -1, 1, -1, 1]))
T = np.array([[1, 0, 0], [0, 1, 0], [0, 1, 0], [0, 0, 1]])/2
COST = np.array([0, 2, 4, 4, 4, 4, 6, 8])


def adj(a):
    return a.conj().T


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=2e-10)


def root(a):
    eig, u = np.linalg.eigh(a)
    assert eig[0] >= -2e-10
    return (u*np.sqrt(np.maximum(eig, 0))) @ adj(u)


def interval(g):
    r, s, t = abs(g[0, 1]), abs(g[0, 2]), abs(g[1, 2])
    assert s > 0
    if s == 1:
        assert r == t == 0
        return 1., 1.
    mid = 1+s*s-r*r-t*t
    disc = (1-r*r-s*s-t*t)**2-4*r*r*s*s*t*t
    assert disc >= -1e-12 and t < 1
    high = (mid+sqrt(max(disc, 0)))/(2*(1-t*t))
    low = s*s*(1-r*r)/((1-t*t)*high)
    return max(s*s, low), min(high, 1.)


def edge_maps(g, lam, u):
    """Use a single active edge. lam is its x budget, u its vacuum weight times 4."""
    s = abs(g[0, 2])
    x, z = sqrt(lam), s/sqrt(lam)
    a, d = sqrt(max(0, 1-x*x)), sqrt(max(0, 1-z*z))
    b = g[1, 0]/a if a else 0.
    h = g[1, 2]/d if d else 0.
    left = 1-abs(b)**2-abs(h)**2
    assert left >= -1e-10
    rows = np.array([[x, 0., g[2, 0]/x], [a, b, 0.], [0., h, d],
                     [0., sqrt(max(0., left)), 0.]], complex)
    check(rows.T @ rows.conj(), g)
    maps = []
    for j, row in enumerate(rows):
        f = np.zeros((8, 3), complex)
        f[2:6] = T*row
        if j == 0:
            f[0, 0] = sqrt(u)/2
            f[7, 2] = -g[2, 0]/(2*sqrt(u))
        else:
            f[0, 1] = f[7, 1] = row[1]/2
        maps.append(f)
    filler = np.zeros((8, 3), complex)
    filler[0, 0] = sqrt(1-u)/2
    return np.array(maps+[filler])


def effect(maps, weights):
    return np.einsum("jki,k,jkl->il", maps.conj(), weights, maps)


def variance(maps, state):
    p = abs(maps @ state)**2
    total = p.sum(axis=1)
    means = np.divide(p @ COST, total, out=np.zeros_like(total), where=total > 0)
    return np.sum(p * (COST[None, :]-means[:, None])**2)


def verify(maps, g, v):
    """All nine matrix units, plus the unused effect going to a tagged vacuum."""
    for f in maps:
        check(f.T @ J @ f, 0.)
    check(effect(maps, COST == 0), np.diag([.25, .25, 0]))
    check(effect(maps, COST == 8), np.diag([0., .25, v/4]))
    check(effect(maps, COST), np.diag([1., 4., 1+2*v]))
    spare = I - effect(maps, np.ones(8))
    check(adj(root(spare)) @ root(spare), spare)
    for i in range(3):
        for j in range(3):
            unit = np.outer(I[i], I[j])
            ab = maps[:, 2:6]
            check((ab @ unit @ ab.conj().transpose(0, 2, 1)).sum(axis=0),
                  T @ (g*unit) @ T.T)
    return np.array([variance(maps, ket) for ket in I])


def battery(maps):
    """Build all three occupied energy blocks. Success flags coincide across blocks."""
    recovered = np.zeros_like(maps)
    for level, p in ((0, .25), (4, .5), (8, .25)):
        tested = maps * (COST == level)[None, :, None]
        columns = tested.reshape(-1, 3)
        failures = root(p*I-adj(columns) @ columns)
        isometry = np.vstack((columns, failures))/sqrt(p)
        check(adj(isometry) @ isometry, I)
        recovered += (sqrt(p)*isometry[:-3]).reshape(maps.shape)
    check(recovered, maps)


def broad_battery(g, m):
    """Check the finite-width approach to the otherwise unattained Vx value."""
    s = abs(g[0, 2])
    lo, _ = interval(g)
    dmax = s*s/lo
    weights = np.convolve(np.ones(m)/m, [.25, .5, .25])
    sectors = np.zeros((m+2, 3, 3), complex)
    vx = 0.
    for j in range(m):
        omega = min(3., m-j)
        maps = edge_maps(g, lo, s*s/omega)/sqrt(m)
        vx += variance(maps, I[0])
        for k in range(3):
            sectors[j+k] += effect(maps, COST == 4*k)
    for p, gram in zip(weights, sectors):
        deficit = root(p*I-gram)
        check(gram+adj(deficit) @ deficit, p*I)
    expected = 4*s*s*((m-2)/(3+dmax) + 1/(2+dmax) + 1/(1+dmax))/m
    check(vx, expected)
    assert vx >= 4*s*s/(3+dmax-4*weights[0])-1e-10
    return vx


def extra_effects(maps, g, rng):
    """Supply noncommuting BB, surplus full and failure effects."""
    s = abs(g[0, 2])
    free = np.diag([.5, 0., (3-s*s)/4])
    v = np.linalg.qr(rng.normal(size=(6, 2))+1j*rng.normal(size=(6, 2)))[0]
    v = v @ root(free)[[0, 2]]
    b, c, failure = [adj(q) @ q for q in np.split(v, 3)]
    check(b+c+failure, free)
    extra = np.zeros((4, 8, 3), complex)
    extra[:2, 6] = v[:2]
    extra[2:, 7] = v[2:4]
    joined = np.concatenate((maps, extra))
    check(effect(joined, COST), np.diag([1., 4., 1+2*s*s])+6*b+8*c)
    check(effect(joined, np.ones(8))+failure, I)


def exercise(g, rng):
    s = abs(g[0, 2])
    lo, hi = interval(g)
    choices = [lo, (lo+hi)/2, hi]
    for lam in choices:
        maps = edge_maps(g, lam, 1.)
        v = verify(maps, g, s*s)
        check(v, [4*lam/(1+lam), 8., 4*s*s/(1+lam)])
        battery(maps)
    extra_effects(maps, g, rng)
    mix = np.concatenate((edge_maps(g, lo, 1.), edge_maps(g, hi, 1.)))/sqrt(2.)
    v = verify(mix, g, s*s)
    check(v[0]+v[2]/s**2, 4.)
    lam = v[0]/(4-v[0])
    assert lo-1e-11 <= lam <= hi+1e-11
    compressed = edge_maps(g, lam, 1.)
    check(verify(compressed, g, s*s), v)
    battery(mix)
    for _ in range(6):
        ket = rng.normal(size=3)+1j*rng.normal(size=3)
        ket /= np.linalg.norm(ket)
        x, y, z = abs(ket)**2
        z *= s*s
        m = (lam*x+z)/(1+lam)
        target = 8*y+4*(m+x*z/m)
        assert variance(mix, ket) >= target-1e-10
        check(variance(compressed, ket), target)
    for omega in (1., 3.):
        maps = edge_maps(g, lo, s*s/omega)
        v = verify(maps, g, omega)
        check(v[0], 4*s*s/(omega+s*s/lo))
        if omega == 1.:
            battery(maps)
    return lo, hi


def main():
    rng = np.random.default_rng(28303)
    cases = [np.eye(3)*.5 + .5, np.array([[1., 0., 1.], [0., 1., 0.], [1., 0., 1.]]),
             np.array([[1., .6, .8], [.6, 1., 0.], [.8, 0., 1.]])]
    for _ in range(50):
        rows = rng.normal(size=(6, 3))+1j*rng.normal(size=(6, 3))
        rows[np.arange(6), np.arange(6) % 3] = 0.
        rows /= np.linalg.norm(rows, axis=0)
        cases.append(rows.T @ rows.conj())
    print("s        lambda interval        least means x y z    Vx at h     width 8 min    abstract min")
    for j, g in enumerate(cases):
        lo, hi = exercise(g, rng)
        if j < 5:
            s = abs(g[0, 2])
            d = s*s/lo
            print("%.5f   [%.5f, %.5f]   1 4 %.5f      %.6f       %.6f       %.6f" %
                  (s, lo, hi, 1+2*s*s, 4*hi/(1+hi), 4*s*s/(1+d), 4*s*s/(3+d)))
    print("53 marker Grams, 318 superpositions and 265 three-level conserving dilations checked.")
    print("At s=1/2 with all overlaps equal, minimum-mean variances are 4/3, 8 and 2/3.")
    print("Equal overlaps 1/2. Allowing higher mean energy, Vx tends to 2/7 as width grows.")
    for m in (2, 4, 16, 64, 256):
        print("  width %4d    Vx %.8f" % (4*(m+1), broad_battery(cases[0], m)))


if __name__ == "__main__":
    main()
