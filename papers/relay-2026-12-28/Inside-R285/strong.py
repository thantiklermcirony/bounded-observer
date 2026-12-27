"""R285. One stored pair and one neutral qubit suffice in cubic time.

This is a separate low-memory construction for w=1 in width.py.
No neutral path labels are needed. We use causal classical control,
exact real rotations and an unbounded classical turn count. For a
closed width-D source and zero ideal flags, the miss is at most
312/6241 < 0.05 after (32 log(78)+o(1)) D^3 contacts. This coefficient
is sufficient. The cubic power matches the lower bound. The quantum
memory between contacts has dimension four, including its control.

Record and comparison
---------------------
Flag unpaired outputs locally and on the paired code read the two
occupation bits of each contact in order. An occupied bit is one
charged pair. The ideal on these bits is a product of identical
(|0>+z|1>)/sqrt(2), with any common phase z. Keep the first bit as
the charge register. In a coherent superposition of two arms, direct
and rotated, pass the subsequent bits to a common detector one at
a time. Observe sign s=+1 for one, -1 for zero. Direct simply passes
every bit. For every direct record of a closed source,

   c_t=sum_(i=1)^t s_i,    c_0=0,    max c_t - min c_t <= d=2D+2.

Indeed each complete contact contributes twice the drop of source
charge. At most two bits need be trimmed from any interval. The
restriction applies even to coherent sums by the history support in
R284. No such restriction on rotated records is needed.

In the rotated arm keep two nonnegative numbers p_-,p_+ for each
observed prefix. These are the ideal joint probabilities of that
prefix and register sign - or +, divided by 2^(-prefix length).
They start at 1/2 each. Direct has 1/2 each at all times. For any
classically prescribed b in [-p_-,p_+] perform the real rotation

    (sqrt(p_-),sqrt(p_+)) -> (sqrt(p_-+b),sqrt(p_+-b))

on |0,1>, |1,0> in register and incoming bit order. Leave the
other two states untouched. Equal input and output norms ensure
existence. The two amplitudes have the same phase since they have
the same charge. Conditional on every ideal record the amplitudes
are still nonnegative apart from the common phase power for the
total charge. After detection the exact update is

    s=+1    p_- += b        s=-1    p_+ -= b.

Thus L=p_-+p_+, A=p_+-p_- evolve by L'=L+s b and A'=A-b.
All decisions use only the earlier public record. On any infeasible
proposal use b=0. This never occurs on the bounded records above.
The reader can compute the sums and probabilities, without a
physical copy of the ideal.

After the schedule below, A=0 and L>=a^2 on every bounded record.
Measure the register charge. Given record and charge, the ratio R
of rotated to direct probabilities under the ideal is twice the
corresponding p, hence R=L there. Use prior direct probability
q=a/(1+a), a>1, and project the neutral arm qubit onto

    (sqrt(q),sqrt((1-q)R)) / sqrt(q+(1-q)R).

Accept this ray and flag its orthogonal complement. Elsewhere just
accept. There are no ideal flags, for every phase and therefore on
the ideal support. The two arms must remain coherent. No absolute
phase measurement is used.

To bound the miss, let x and y be the unweighted direct and rotated
amplitude vectors for a final record and charge, purifying all
other systems if necessary. Each arm separately has sum of squared
norms at most one. On bounded records Cauchy gives

    ||q x+(1-q)sqrt(R) y||^2 / (q+(1-q)R)
       <= [q^2+(1-q)^2 R]/[q+(1-q)R] (||x||^2+||y||^2)
       <= 2 q(1-q) (||x||^2+||y||^2).

The fraction decreases in R and takes the last value at a^2.
Elsewhere x=0 on the source and 1-q <= 2q(1-q). Sum to get
miss <= 4a/(1+a)^2. The argument also covers an arbitrary initial
state of the source, entanglement and the ideal phase average.

An online rotation schedule
---------------------------
The key is to make the ideal likelihood GROW exponentially on
bounded records. Let h=1/d^2, r=1-h. Track

    u_0=0,       u_t=r u_(t-1)+s_t,        m_t=c_t-u_t.

Then m_t=r m_(t-1)+h c_(t-1). On bounded records m stays inside
the range of c, |u|<=d. On ANY consecutive stretch of n steps,
using the values just before each step,

   sum(-s u) >= (gamma n-C)/(2r),
   gamma=1-(2-h)h d^2/(4r),     C=d^2+(2-h)d^2/(4r).

Indeed square the recursion for u and telescope. If z is the
midpoint of the full c range, the one-step change in (m-z)^2 is

   h [(c-z)^2-(m-z)^2-r u^2].

Hence h r sum u^2 <= (1+h n)d^2/4. Substituting this and the
bound d^2 on the final squared u gives the claim. In particular
gamma is positive even at d=2. No independence assumption is used.

Set

    beta=1/(C/(2r)+d/h+2d),     lambda=1+beta gamma/(2r).

For the first T steps choose b_t=-beta lambda^(t-1) u_(t-1).
On any bounded record, provided the preceding choices were feasible,

    L_t >= lambda^t - beta C lambda^(t-1)/(2r),
    |A_t| <= beta d lambda^(t-1)/h                    (t>=1).

For L, use the stretch inequality on every suffix ending at t.
The increasing weights lambda^(i-1) are a positive combination
of suffix indicators with total coefficient lambda^(t-1). The
linear term contributes lambda^t-1 by the geometric sum. For A,
sum the weighted increments of m divided by h. Each suffix has
net change of magnitude at most d. It follows at t>=0 that

    L_t-|A_t| >= 2 beta d lambda^t >= 2 |b_(t+1)|.

This proves feasibility inductively, including the initial step.
Now take d^2 more bits, each with fixed b=A_T/d^2. This is feasible
at first since |A_T|/d^2 <= beta d lambda^T. At each step |A|
drops by |b| and L can drop by at most |b|, so feasibility persists.
At the end A=0 and the total drop of L is at most d |b|. Thus

   L_final >= kappa lambda^T,
   kappa=1-beta (C/(2r)+d^2) > 0.

Take T=ceil(log(a^2/kappa)/log(lambda)). The number of contacts
is ceil((1+T+d^2)/2), ignoring one terminal bit if necessary.
Since lambda-1 ~ 1/(4d^3) and kappa -> 1 this gives the announced
coefficient for a=78. This construction charges the source its
full width and the reader its full coherent memory. It assumes
that bits within a release can be separately routed and that
the specified neutral control and number-conserving rotations are
available. It prices neither their gate count nor their precision.
"""

from fractions import Fraction as Q
from itertools import product
from math import ceil, log, log1p, sqrt

import numpy as np


def parameters(d):
    h = Q(1, d*d)
    r = 1-h
    gamma = 1-(2-h)*h*d*d/(4*r)
    C = d*d+(2-h)*d*d/(4*r)
    beta = 1/(C/(2*r)+d/h+2*d)
    lam = 1+beta*gamma/(2*r)
    kappa = 1-beta*(C/(2*r)+d*d)
    assert 0 < kappa < 1 and lam > 1
    return h, r, gamma, C, beta, lam, kappa


def budget(d, a=78):
    *_, lam, kappa = parameters(d)
    t = ceil(log(a*a/kappa)/log1p(float(lam-1)))
    # Certify the finite rounding by lower and upper fixed-point powers.
    scale = 10**42
    def power(n, up):
        def mul(x, y):
            return (x*y+up*(scale-1))//scale
        x = scale
        y = (scale*lam.numerator+up*(lam.denominator-1))//lam.denominator
        while n:
            if n % 2:
                x = mul(x, y)
            y = mul(y, y)
            n //= 2
        return Q(x, scale)
    while power(t, 0)*kappa < a*a:
        t += 1
    while power(t-1, 1)*kappa >= a*a:
        t -= 1
    assert power(t-1, 1)*kappa < a*a <= power(t, 0)*kappa
    return t, (2+t+d*d)//2


def short_exact(d, t):
    """Exhaust positive and negative signs using rational arithmetic."""
    h, r, gamma, C, beta, lam, kappa = parameters(d)
    seen = 0
    for signs in product((-1, 1), repeat=t+d*d):
        path = [0]
        for s in signs:
            path.append(path[-1]+s)
        if max(path)-min(path) > d:
            continue
        seen += 1
        L, A, u = Q(1), Q(0), Q(0)
        for j, s in enumerate(signs):
            if j < t:
                b = -beta*lam**j*u
            elif j == t:
                b = A/(d*d)
            assert L-abs(A) >= 2*abs(b)
            L += s*b
            A -= b
            u = r*u+s
        assert A == 0 and L >= kappa*lam**t
    return seen


def rotate(p, b):
    """Two-state number-conserving gate, written only on its active sector."""
    x, y = np.sqrt(p)
    v, w = np.sqrt(p+np.array([b, -b]))
    c, s = (x*v+y*w)/p.sum(), (x*w-y*v)/p.sum()
    return np.array([[c, -s], [s, c]])


def arms():
    """Propagate actual complex amplitudes and check the ideal dark port."""
    z = np.exp(1j*.731)
    _, r, _, _, beta, lam, _ = map(float, parameters(4))
    q = 78/79
    worst = 0.
    for signs in product((-1, 1), repeat=8):
        p = np.ones(2)/2
        psi = np.array([1, z])/sqrt(2)
        u = 0.
        for j, s in enumerate(signs):
            b = -beta*lam**j*u
            if not -p[0] <= b <= p[1]:
                b = 0.
            rot = rotate(p, b)
            # Multiply by sqrt(2) each step to remove the direct bit weight.
            pair = np.outer(psi, [1, z]).ravel()
            pair[1:3] = rot@pair[1:3]
            psi = pair.reshape(2, 2)[:, int(s > 0)]
            p[int(s < 0)] += b*s
            u = r*u+s
        for j in range(2):
            direct = z**(signs.count(1)+j)/sqrt(2)
            R = 2*p[j]
            amp = sqrt(q*(1-q))*(sqrt(R)*direct-psi[j])/sqrt(q+(1-q)*R)
            worst = max(worst, abs(amp))
    assert worst < 1e-13


def long_check(d):
    """Complete scheduled lengths on three deterministic confined records."""
    T, _ = budget(d)
    h, r, _, _, beta, lam, kappa = map(float, parameters(d))
    ratios = []
    for kind in range(3):
        c, u, L, A, weight = 0, 0., 1., 0., 1.
        for j in range(T+d*d):
            if kind == 0:
                s = 1 if j % 2 == 0 else -1
            elif kind == 1:
                s = 1 if j % (2*d) < d else -1
            else:
                s = 1 if c == 0 or (c < d and (j//(d*d)) % 2 == 0) else -1
            c += s
            assert 0 <= c <= d
            if j < T:
                b = -beta*weight*u
            elif j == T:
                b = A/(d*d)
            assert L-abs(A)+1e-11 >= 2*abs(b)
            L += s*b
            A -= b
            u = r*u+s
            if j < T:
                weight *= lam
        assert abs(A) < 1e-7 and L >= kappa*weight-1e-7
        ratios.append(L)
    assert min(ratios) >= 78**2-1e-7
    return min(ratios)


def main():
    assert Q(312, 6241) < Q(1, 20)
    print('Short bounded transcripts checked exactly', short_exact(2, 7))
    arms()
    print('Complex ideal dark amplitude below 1e-13 on 256 records')
    print('Full schedules on three paths per width, minimum likelihood ratios')
    for D in (0, 1, 4):
        print(f'D={D:2d}  {long_check(2*D+2):.2f}')
    print('D   sufficient contacts for 95 percent    contacts/(D+1)^3')
    for D in (0, 1, 2, 4, 8, 16, 32, 64, 256, 1024):
        _, n = budget(2*D+2)
        print(f'{D:4d} {n:30d} {n/(D+1)**3:20.6f}')
    print(f'Asymptotic sufficient coefficient {32*log(78):.6f}')


if __name__ == '__main__':
    main()
