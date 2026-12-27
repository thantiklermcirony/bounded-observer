"""R289. What the first two returns control when angles disagree.

P and Q are input questions. Let d=rank(P)>0, Y=PQP on ran(P),
a=Tr(Y)/d, b=Tr(Y^2)/d, Delta=b-a^2. Denote the d eigenvalues by
x_i in [0,1]. All lists below are realized with equal ranks on
orthogonal planes by taking P on the first axis and Q on the ray
(sqrt(x_i),sqrt(1-x_i)). Thus sharpness refers to the class with
enough ambient room, not to arbitrary additional rank promises.
Trace and convexity statements here are mathematical consequences
in the finite representation. Reader capabilities are stated separately.

Exact finite spectral certificates
----------------------------------
Write s=d a, t=d b. Feasibility requires 0<=s<=d and

    s^2/d <= t <= floor(s)+(s-floor(s))^2.

The upper extreme packs mass into ones, a remainder and zeros. The
lower is uniform. Interpolating the lists attains every intermediate
square sum continuously. More generally the smallest possible maximum
entry is zero when s=0, and otherwise is

    C(s,t) = (s+sqrt(((j+1)t-s^2)/j))/(j+1),    j=floor(s^2/t).

For cap C, the largest square sum fills floor(s/C) slots with C
and one remaining slot if needed. Solving this piecewise quadratic
gives the formula. At integer s^2/t the remainder vanishes.
The largest possible maximum is min(1,a+sqrt((d-1)Delta)).
For the unclipped result use one exceptional entry and d-1 equal
entries. The others are nonnegative by t<=s^2. If clipped, s>=1,
and after fixing one entry at 1 the remaining t-1 is feasible by
the same two square-sum inequalities. Reflecting x to 1-x gives
the two opposite extrema for the minimum. Consequently the largest
angle chi_max=acos(sqrt(min x_i)) and smallest angle chi_min have
sharp upper and lower limits. These are separate extremizations.

Without d, for a<1 the largest possible minimum is at most
(a-b)/(1-a), the mean under weights proportional to 1-x_i.
It is the limiting upper endpoint by the formula for C on reflected
lists. Similarly the smallest maximum approaches b/a for a>0.
For fixed positive variance and unbounded feasible dimensions the
minimum can reach 0 and the maximum can reach 1. Repeat any feasible
list to increase d, then use the sharp extrema. For zero variance
every overlap equals a in every dimension.

Typical principal directions
----------------------------
For a threshold h in [0,1], the largest possible number of x_i>=h
is the largest k passing the following test. First require s>=kh.
For k<d and s<dh the least square sum is

    k h^2+(s-kh)^2/(d-k).

Otherwise it is s^2/d when feasible. For the greatest, start k
entries at h and all others at zero. Fill the k first, in order,
then fill the remaining slots. This saturates every possible upper
bound on a sorted partial sum, min(l,s-max(k-l,0)h) for l slots.
Convexity therefore maximizes the square sum. Require t between
these two extremes. The first k entries may be the distinguished
ones throughout interpolation, giving sufficiency. Reflecting the
list gives the corresponding sharp closed lower-tail bound.

For a uniformly chosen principal index and 0<h<1 the upper tail
is also bounded without d by min(1,a+(a-b)/h) and, when h>a, by
Delta/(Delta+(h-a)^2). The former uses the quadratic majorant
x(1+h-x)/h. The latter follows by applying Markov to (x-c)^2 at
c=a-Delta/(h-a). These bounds together are sharp for unrestricted
probability laws. If h>a and b<=ah use the two points c,h. If
the quadratic bound is active use 0,h,1. If the bound 1 is active
a law supported in [h,1] suffices. Finite equal weights can improve
the bound. A Haar random complex vector in ran(P) is different.
Its expectation of Q has mean a and variance Delta/(d+1), by the
second moment (I+swap)/(d(d+1)). Such a vector need not be principal.

Continuations and returns
-------------------------
For any effect 0<=F<=I, the largest absolute deviation
|Tr((PQP-aP)F)|/d for a fixed list is the sum of positive deviations
divided by d. Over all lists with these two moments its sharp value is

    max_{0<=k<=d} min(sqrt(k(d-k)Delta), k(1-a), (d-k)a)/d.

Indeed optimize the sum over a chosen k entries. Cauchy on the two
groups and the box give the bounds. When the square-root term wins
take two constant groups. When k(1-a) wins fill k ones. The residual
square sum is above its minimum by the square-root comparison and
below its maximum by global feasibility, since s>=k. The other cap
is the reflected case. The formula is at most sqrt(Delta)/2. For
arbitrary operator contractions the sharp bound doubles by trace
norm duality. A restricted monoid need not supply the extremizers.

For integer r>=2 and 0<a<1, put c=(a-b)/(1-a). Then

    a(b/a)^(r-1) <= Tr(Y^r)/d <= 1-(1-a) sum_{j=0}^{r-1} c^j.

Apply Jensen with the x weights to x^(r-1), and with the 1-x
weights to each term of (1-x^r)/(1-x). The endpoint laws use
0,b/a and c,1 respectively. They may require unequal weights.

Operational meaning with known controllable modes
-------------------------------------------------
Assume equal ranks, the R288 binary transport hypotheses for P or Q
into a common output question, and the stated calibration on the
actual reference history. For a reader who can use any known
principal plane, the sharp n-query minimax success while
n chi_max<=pi/2 is

    [1+sin(n max(chi_max-2 zeta,0))]/2.

Use the R288 reader on a largest-angle plane. Conversely in each
plane rotate each declared direction inward by min(zeta,chi_i/2)
and transport the resulting answer to the common output. Keep
orthogonal environment labels for different planes. Common
directions and the common complement use identical maps. Bit
mismatch is at most sin^2(zeta) on every input. Even revealing the
environments, the two maps on a common input have real overlap at
least cos(max(chi_max-2 zeta,0)). The spherical triangle inequality
therefore bounds all adaptive readers as in R288. Zero mismatch at
larger n allows perfect discrimination by tuning on that plane.
Positive error beyond the stated regime has no exact claim here.

This gives sharp envelopes of the mode-informed optimum from the
finite spectral endpoints, applying the noisy formula across the
whole family only if n times the largest possible chi_max is at
most pi/2. It does not locate a mode. If neither labelled question
is accessible, the numbers alone cannot even break the symmetry
between (P,Q) under hypothesis zero and (Q,P) under hypothesis one.
The same device transporting P realizes both descriptions.

A probe requiring no principal basis
------------------------------------
Suppose one can prepare a purification x of P/d and coherently
filter on the input question Q, retaining the purifying register.
Tensor identities on that register are understood. For 0<a<1 put

    y=(Q-aI)x/sqrt(a(1-a)),     psi=(x-i y)/sqrt(2),
    chi=acos(sqrt(a)),          delta=2 asin sqrt(Delta/(2a(1-a))).

Then x,y are orthonormal and Q has the nominal two-by-two plane
matrix on them by Q^2=Q. Meanwhile Px=x and
||Py||^2=Delta/(a(1-a)). Replacing P by the ray x on this plane
would make psi an eigenvector of U=(I-2Q)(I-2P) for exp(2i chi).
The actual vector error has norm sqrt(2)||Py||. Thus the real
spherical angle to exp(2i chi)psi is exactly delta. Up to a global
phase, psi is the normalization of

    [Q/sqrt(a) + i(I-Q)/sqrt(1-a)] x.

Scale the bracket by sqrt(min(a,1-a)) to make a contraction. With
coherent heralded preparation its success probability is 2min(a,1-a).
Prepare BEFORE contacting the device. No decision outputs are rejected.
This preparation and coherent control of the questions are additional
resources. The monoid alone need not provide them.

Finite calibration certificate
------------------------------
Use a design value a0 and its actual filtered state psi0, with
0<a_-<=a<=a_+<1, b<=b_+, a0 in the interval. Let chi0=acos sqrt(a0).
Each step the R288 reader applies the P reflection before the device
and the common output reflection after it on branch one only.
Calibrate the mean mismatch on the actual psi0 reference histories
to at most sin^2 zeta. The retained purification may be ignored by
the device and discarded after use. Assume the reference branch is
exact. If the two controlled operations on branch one have operator
norm errors at most e1,e2 in a common isometric realization, include
their spherical cost tau=sum_j 2 asin(ej/2).

Set r=sqrt(a/a0), s=sqrt((1-a)/(1-a0)). Aligning global phases,
the angle between psi0 and psi is atan(|r-s|/(r+s)). A bound omega
is the larger endpoint value. Thus U psi0 differs from the desired
exp(2i chi0)psi0 by angle at most

    D0 = delta_upper + 2 omega + 2 max |chi-chi0|.

Use Delta<=b_+-a_-^2 and the smaller endpoint a(1-a) for delta_upper.
For exact moments and a0=a this reduces to delta. The perturbed
eigenvector is needed only under label one. At each contact replace
the input reflection on psi0 by the declared question's reflection
times its target phase, paying at most D0. Then the usual echo
identity costs angle 2 asin sqrt(p_t) on the reference history.
The actual rotated branch may have a different hidden history.
Only the comparison on the reference history enters, since applying
the same actual isometry to the two old branches preserves angle.

For n chi0<=pi/2 the success guarantee is

    [1+sin(n max(chi0-2 zeta-D0-tau,0))]/2.

Indeed a positive margin implies n sin^2 zeta<=1. Averaging pairs
then gives sum asin sqrt(p_t)<=n zeta as in R288 Boundary. The final
equatorial sign measurement, centered at n chi0, loses at most the
total angular error on either side. Use a fair guess for a nonpositive
margin. Confidence or systematic calibration errors must already
be covered by the supplied intervals and mismatch premise. This is
a sufficient bound, not a claim of optimality for that filter.
"""

from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import acos, asin, atan, cos, pi, sin, sqrt

import numpy as np


def moments(x):
    return sum(x)/len(x), sum(t*t for t in x)/len(x)


def packed(d, s, k, h):
    """The most concentrated list subject to k specified lower bounds."""
    x = [h]*k+[F(0)]*(d-k)
    rest = s-k*h
    assert rest >= 0
    for i in range(d):
        change = min(rest, 1-x[i])
        x[i] += change
        rest -= change
    assert rest == 0
    return x


def tail(d, a, b, h):
    """Exact rational calculation of the largest count at or above h."""
    s, t = d*a, d*b
    for k in range(d, -1, -1):
        if s < k*h:
            continue
        least = s*s/d if s >= d*h else k*h*h+(s-k*h)**2/(d-k)
        most = sum(z*z for z in packed(d, s, k, h))
        if least <= t <= most:
            return k
    raise ValueError('infeasible moments')


def cap(s, t):
    if not s:
        return 0.
    j = s*s//t
    return (float(s)+sqrt(((j+1)*t-s*s)/j))/(j+1)


def extrema(d, a, b):
    u = sqrt((d-1)*(b-a*a))
    maxima = cap(d*a, d*b), min(1., float(a)+u)
    minima = max(0., float(a)-u), 1-cap(d*(1-a), d*(1-2*a+b))
    return minima, maxima


def support_bound(d, a, b):
    return max(min(sqrt(k*(d-k)*(b-a*a)), k*(1-a), (d-k)*a)
               for k in range(d+1))/d


def endpoints_of_return(a, b, r):
    if a == 0 or a == 1:
        return a, a
    c = (a-b)/(1-a)
    return a*(b/a)**(r-1), 1-(1-a)*sum(c**j for j in range(r))


def exact_checks():
    tests = 0
    for d in range(1, 7):
        for x in combinations_with_replacement([F(j, 4) for j in range(5)], d):
            a, b = moments(x)
            (lo, hi), (low, high) = extrema(d, a, b)
            assert lo-1e-12 <= x[0] <= hi+1e-12
            assert low-1e-12 <= x[-1] <= high+1e-12
            assert sum(max(z-a, 0) for z in x)/d <= support_bound(d, a, b)+1e-12
            for r in (2, 3, 11):
                l, u = endpoints_of_return(a, b, r)
                assert l <= sum(z**r for z in x)/d <= u
            for h in (F(1, 4), F(1, 2), F(3, 4)):
                k = tail(d, a, b, h)
                assert sum(z >= h for z in x) <= k
                assert F(k, d) <= a+(a-b)/h
                if h > a:
                    assert F(k, d) <= (b-a*a)/(b-a*a+(h-a)**2)
                # Recover a witness for the optimal count by interpolation.
                n, s = d-k, d*a
                bad = packed(d, s, k, h)
                good = [a]*d if a >= h else [h]*k+[(s-k*h)/n]*n
                diff = np.array(bad, float)-np.array(good, float)
                y = np.array(good, float)
                B = float(y@diff)
                if diff@diff > 1e-20:
                    C = float(y@y-d*b)
                    y += ((sqrt(max(0., B*B-C*(diff@diff)))-B)/(diff@diff))*diff
                np.testing.assert_allclose(moments(y), [float(a), float(b)],
                                           atol=2e-13, rtol=0)
                assert sum(y >= float(h)-1e-12) == k
            tests += 1
    print('Rational lists and interpolated tail witnesses', tests, 3*tests)


def certificate(n, a0, lo, hi, b_hi, zeta, errors=(0., 0.)):
    """Sufficient population bound, evaluated in floating point."""
    assert 0 < lo <= a0 <= hi < 1 and lo*lo <= b_hi <= 1
    chi = acos(sqrt(a0))
    assert 0 <= zeta <= pi/2 and n*chi <= pi/2+1e-12
    assert all(0 <= e <= 2 for e in errors)
    tau = sum(2*asin(e/2) for e in errors)
    res = min(1., (b_hi-lo*lo)/min(lo*(1-lo), hi*(1-hi)))
    delta = 2*asin(sqrt(res/2))
    def drift(a):
        r, s = sqrt(a/a0), sqrt((1-a)/(1-a0))
        return atan(abs(r-s)/(r+s))
    omega = max(drift(lo), drift(hi))
    tilt = max(abs(acos(sqrt(x))-chi) for x in (lo, hi))
    D0 = delta+2*omega+2*tilt
    return (1+sin(n*max(0., chi-2*zeta-D0-tau)))/2


def probes():
    rng = np.random.default_rng(289)
    count = positive = 0
    for d in (2, 3, 8, 32):
        for _ in range(40):
            center = rng.uniform(.45, .98)
            xvals = np.clip(center+rng.normal(size=d)*rng.uniform(.001, .06), 0, 1)
            a, b = moments(xvals)
            if a == 1:
                continue
            chi = acos(sqrt(a))
            P = np.diag(np.tile([1., 0.], d))
            Q = np.zeros_like(P)
            x = np.zeros((2*d, d))
            x[::2] = np.eye(d)/sqrt(d)
            angles = np.arccos(np.sqrt(xvals))
            for i, t in enumerate(angles):
                h = np.array([cos(t), sin(t)])
                Q[2*i:2*i+2, 2*i:2*i+2] = np.outer(h, h)
            y = (Q@x-a*x)/sqrt(a*(1-a))
            psi = (x-1j*y)/sqrt(2)
            I = np.eye(2*d)
            U = (I-2*Q)@(I-2*P)
            actual = np.linalg.norm(U@psi-np.exp(2j*chi)*psi)**2
            assert abs(actual-2*(b-a*a)/(a*(1-a))) < 2e-12
            rad = min(a, 1-a)*.02
            a0 = a+rng.uniform(-rad/2, rad/2)
            chi0 = acos(sqrt(a0))
            v = (Q@x/sqrt(a0)+1j*(I-Q)@x/sqrt(1-a0))
            v /= np.linalg.norm(v)
            zeta = .018
            n = max(1, int(pi/(2*chi0)))
            err = (.001, .002)
            promised = certificate(n, a0, a0-rad, a0+rad, min(1., b+rad*.05),
                                   zeta, err)
            positive += promised > .5
            for j in (0, 1):
                V = np.zeros_like(P)
                for i, t in enumerate(angles):
                    beta = min(zeta, t/2)
                    u = t-beta if j else beta
                    V[2*i:2*i+2, 2*i:2*i+2] = [[cos(u), sin(u)], [-sin(u), cos(u)]]
                label = Q if j else P
                mismatch = (np.linalg.norm((I-P)@V@label@v)**2+
                            np.linalg.norm(P@V@(I-label)@v)**2)
                assert mismatch <= sin(zeta)**2+1e-12
                # Small systematic relative phases on the two controlled gates.
                phase = np.exp((1-2*j)*1j*sum(err))
                coh = np.vdot(V@v, phase*(I-2*P)@V@(I-2*P)@v)**n
                signed = (2*j-1)*(np.exp(-1j*n*chi0)*coh).imag
                if promised > .5:
                    assert (1+signed)/2 >= promised-1e-12
            count += 1
    print('Purified probes with coherent gate errors', count, 'positive margins', positive)


if __name__ == '__main__':
    exact_checks()
    probes()
    X = [[F(0), F(3, 4), F(3, 4)], [F(1, 4), F(1, 4), F(1)]]
    assert moments(X[0]) == moments(X[1]) == (F(1, 2), F(3, 8))
    print('Same a=1/2, b=3/8. Third return, angles in degrees, best calibrated one-shot')
    for xs in X:
        angles = np.arccos(np.sqrt(np.array(xs, float)))
        print(sum(z**3 for z in xs)/3, np.round(np.degrees(angles), 6),
              f'{(1+sin(max(angles)))/2:.8f}')
    print('Finite three-contact bound at a0=.8, a radius .0001, b<=.6418')
    print(f'{certificate(3,.8,.7999,.8001,.6418,.01,(.001,.001)):.8f}')
