"""R292. Linear leakage costs from two uniform displacement tables.

Assume two composable unitaries U,V on N cyclic positions of equal
rank, with N>4h and h>=1. All inputs including hidden memory are
weighted by normalized trace. Compare the displacement tables p,q
of U,V with r of the uninterrupted W=VU. Calibration must use those
same maps. No control of phases or norm bound on a hidden defect is
required. A probability-one error on a tiny subspace is allowed.

For a displacement multiplier f[A], multiply each block of A at
signed displacement x by f(x). Put f(x)=x on [-h,h], zero elsewhere,
and use g for the corresponding cutoff at 2h. Write b^2,c^2 for
the outside probabilities of p,q. Let

  mu = sum f(x)(p_x+q_x),    L = sqrt(2h+1),
  w = sqrt(sum f^2),         G = sqrt(sum g^2),   M = h(1+L)+w.

The population bound is

  |sum g(z)r_z - mu| <= M ((b+c)^2 + 4bc) + G bc
                       <= (4M+G/2)(b^2+c^2).

In particular replace the square-root leakage in the pilot by a
cost per leaked count. For h=4, 4M+G/2 < 106. Two truncated means
at most .005 and two outside probabilities at most 1e-6 imply
r_1 <= (8+.01+.000212)/9. The constants need not be sharp.

Proof
-----
Use normalized trace tau, normalized Hilbert-Schmidt norm ||.||_2,
and operator norm ||.||. Orthogonality of displacement blocks gives
||f[A]||_2 <= h ||A||_2. For a unitary U its displacement blocks obey
sum U_x* U_x=I. Hence ||f[U]||<=w by Cauchy-Schwarz on each vector.
The corresponding central part U0 has ||U0||<=L, and ||g[W]||<=G.
These are consequences of the model, not small-tail norm assumptions.

Split U=U0+E, V=V0+F into central and exterior blocks. Then
||E||_2=b, ||F||_2=c. Work in the common intermediate space with

  A=f[U] U*,  B=V* f[V],  X=V* F,  Y=E U*,
  D=V* g[W] U* - A - B,   T=W-V0 U0.

Because central displacements add without wrapping,
g[V0 U0]=f[V] U0+V0 f[U]. Consequently

  D = V* g[T] U* - X A - B Y.

Writing T=V E+F U0 or T=V0 E+F U yields
||T||_2 <= (1+L)(b+c)/2. Thus ||D||_2 <= M(b+c).

The main cancellation uses near-Hermiticity of A and B. Indeed
f[U] U0* - U0 f[U]* = g[U0 U0* - I], using the same central rule
for differences. Since ||U0 U0* - I||_2 <= (1+L)b by subtracting
U U* in two steps, ||A-A*||_2 <= 2M b. Similarly ||B-B*||_2 <= 2M c.

The desired signed error is Re tau(D). Move the self-adjoint
Hilbert-Schmidt multiplier g from T to W in that trace, and write
T=V(X+Y)U-F E. Since tau(A*Y)=tau(B*X)=0 by disjoint supports,

  Re tau(D) = Re tau((A*-A)X + (B*-B)Y + D*(X+Y) - g[W]* F E).

Trace Cauchy-Schwarz now gives the asserted bound. This is the step
that removes all first-order errors, even for N=4h+1.

A further endpoint test
-----------------------
Let H_k be the probability of -2h <= z <= -k for 1<=k<=2h.
Keep only the k components of U with h-k < x <= h in J. V0 J
cannot reach the negative target set. Since W=V(U-J)+F J+V0 J,

  sqrt(H_k) <= sqrt(1-sum_(h-k<x<=h) p_x) + sqrt(k)c.

Also interchange p,q and b,c by expanding the other factor.
For each integer 0<=s<=2h, pointwise weighting of the record gives

  (s+1) r_1 <= s + sum_z g(z) r_z + sum_(k=s+1,...,2h) H_k.

The endpoint choice s=2h gives the usual ceiling. With zero tails
there is another useful two-level estimate. Put
P_xy=||V_y U_x||_2^2. These nonnegative numbers have marginals p,q
by unitarity and orthogonality at fixed x or fixed y. The uninterrupted
table need not be their classical sum. In fact r_(-2h)=P_(-h,-h),
while r_(1-2h) <= 2(P_(-h,1-h)+P_(1-h,-h)) by Cauchy-Schwarz.
Hence H_(2h)+H_(2h-1) <= 2(p_(-h)+q_(-h)).
For the pilot's weights (25-x^2)^2, h=4, this improves 8/9 to
(6+324/3333)/7. No claim of optimality for these tables.

Finite experiment with nonzero observed leakage
-----------------------------------------------
Predeclare h=4, two independent 20000-trial calibration batches, and
an independent 1000-trial uninterrupted batch. Within each batch draw
independent trials of its fixed law. Pool the two calibration sums
of f, assigning zero to exterior displacements. Require this sum <=0
and at most 8 TOTAL outside counts. Challenge only if those tests
pass and at least 930 of the 1000 final outcomes advance by one.
The null probability of this conjunction is below .001. Alternatively
predeclare zero outside counts and 922 successes, again below .001.
These are separate fixed designs. Do not choose between them on data.

Proof. Score each calibration trial by Z=f inside and 106 outside.
Let u be the average of the two population scores. The theorem gives
r_1 <= (8+2u)/9. For 0<=t<=.005 consider the nonnegative product
of 1-tZ over the calibrations. Its expectation is at most
(1-tu)^40000 by independence and AM-GM. On a calibration pass with
at most m exterior counts the product is at least

  (1-16 t^2)^20000 (1-106t)^m.

Indeed interpolate log(1-tx) above its chord on [-4,4], using the
nonpositive pooled interior sum and the negative slope. Using all
40000 slots for the negative constant term only weakens the bound.
Apply Markov and multiply by the independent binomial tail. Cover u
by intervals of length .001, using the lower endpoint for Markov
and the upper for the binomial. Include u<0 in the first interval
with trivial calibration bound and use Markov alone above .14.
The maximum over this cover, not its sum, controls the probability
since u is a fixed unknown population parameter. The calculation
below verifies all comparisons by integer arithmetic.
"""

from fractions import Fraction as F
from math import comb, sqrt
import numpy as np


def constants(h):
    L = sqrt(2*h+1)
    w = sqrt(h*(h+1)*(2*h+1)/3)
    G = sqrt(2*h*(2*h+1)*(4*h+1)/3)
    return h*(1+L)+w, G


def ceiling(p, q, h):
    n = len(p)
    k = np.arange(n)
    k = np.where(k <= n//2, k, k-n)
    assert n > 4*h
    f = k*(abs(k) <= h)
    b, c = [sqrt(t[abs(k) > h].sum()) for t in (p, q)]
    M, G = constants(h)
    error = M*((b+c)**2+4*b*c)+G*b*c
    mu = f@(p+q)
    total = 0.
    cap = (2*h+mu+error)/(2*h+1)
    for j in range(2*h, 0, -1):
        mask = (k <= h) & (k > h-j)
        total += min(1., (sqrt(p[~mask].sum())+sqrt(j)*c)**2,
                     (sqrt(q[~mask].sum())+sqrt(j)*b)**2)
        cap = min(cap, (j-1+mu+error+total)/j)
    if b == c == 0:
        cap = min(cap, (2*h-2+mu+2*(p[-h]+q[-h]))/(2*h-1))
    return mu, error, min(1., cap)


def audit(U, V, n, h):
    d = len(U)//n
    k = np.arange(n)
    k = np.where(k <= n//2, k, k-n)
    x = k[(np.arange(n)[:, None]-np.arange(n)) % n]
    x = x.repeat(d, axis=0).repeat(d, axis=1)
    f, g = x*(abs(x) <= h), x*(abs(x) <= 2*h)
    W = V@U
    p, q, r = [np.bincount((x % n).ravel(), weights=(abs(M)**2).ravel())/len(U)
               for M in (U, V, W)]
    mu, error, cap = ceiling(p, q, h)
    delta = (k*(abs(k) <= 2*h))@r-mu
    assert abs(delta) <= error+2e-11 and r[1] <= cap+2e-11
    E, Fout = U*(abs(x) > h), V*(abs(x) > h)
    A, B = (f*U)@U.conj().T, V.conj().T@(f*V)
    X, Y = V.conj().T@Fout, E@U.conj().T
    D = V.conj().T@(g*W)@U.conj().T-A-B
    terms = ((A.conj().T-A)@X + (B.conj().T-B)@Y
             + D.conj().T@(X+Y) - (g*W).conj().T@Fout@E)
    assert abs(terms.trace().real/len(U)-delta) < 2e-11
    return delta, error


def examples():
    rng = np.random.default_rng(292)
    count = 0
    for n, h in [(5, 1), (9, 2), (17, 4), (24, 4), (25, 4)]:
        for d in (1, 2):
            def stage(t):
                size = n*d
                U = np.eye(size, dtype=complex)
                for _ in range(h):
                    start = int(rng.integers(n))
                    for j in range(0, n-1, 2):
                        rows = (np.arange(2*d)+(start+j)*d) % size
                        z = rng.normal(size=(2, 2*d, 2*d))
                        U[rows] = np.linalg.qr(z[0]+1j*z[1])[0]@U[rows]
                # One distant coherent defect, including a strong one.
                rows = [0, d*(n//2)]
                s = np.sin(t)
                c = np.cos(t)
                U[rows] = np.array([[c, 1j*s], [1j*s, c]])@U[rows]
                return U
            for t in (0., 1e-5, .002, .03, 1.5):
                audit(stage(t), stage(.8*t), n, h)
                count += 1
    print(count, "coherent cases passed, including N=4h+1 and strong defects.")
    # A tail linear in probability really is necessary.
    n, h = 17, 4
    T = np.roll(np.eye(n), 1, axis=0)
    for d in (1, 5, 23):
        I = np.eye(d)
        P = np.zeros_like(I)
        P[0, 0] = 1.
        U = np.kron(np.linalg.matrix_power(T, 5), P)+np.kron(np.eye(n), I-P)
        delta, error = audit(U, np.kron(T.T, I), n, h)
        assert abs(delta-5/d) < 1e-12 and delta <= error
    print("One hidden rail leaks with probability 1/d and mean defect 5/d.")
    M, G = constants(4)
    assert 4*M+G/2 < 106
    print("h=4 cost per outside count %.6f. Pilot population ceiling %.8f."
          % (4*M+G/2, (8+.01+.000212)/9))
    p = np.zeros(17)
    for i in range(-4, 5):
        p[i] = (25-i*i)**2/3333
    upper = (6+F(324, 3333))/7
    assert abs(ceiling(p, p, 4)[2]-float(upper)) < 1e-12
    print("Nonuniform example ceiling", upper, "= %.9f" % float(upper))


def endpoint(k, target):
    # Binomial tail with p=(8000+2k)/9000.
    a, b = 8000+2*k, 1000-2*k
    term = a**1000
    total = term
    for j in range(1000, target, -1):
        term, rem = divmod(term*j*b, (1001-j)*a)
        assert not rem
        total += term
    return F(total, 9000**1000)


def calibration(k, allowed):
    u = F(k, 1000)
    t = min(F(1, 200), u/16)
    # Bound ((1-tu)^2/(1-16t^2))^20000 by truncating the
    # positive binomial sum in its reciprocal after term 40.
    z = (1-16*t*t)/(1-t*u)**2-1
    assert z >= 0
    inverse = sum(comb(20000, j)*z**j for j in range(41))
    return min(F(1), 1/(inverse*(1-106*t)**allowed))


def finite():
    for m, target in [(8, 930), (0, 922)]:
        bound = max(calibration(k, m)*endpoint(k+1, target) for k in range(140))
        bound = max(bound, calibration(140, m))
        assert bound < F(1, 1000)
        print("At most %d tails, at least %d successes, null bound %.9f"
              % (m, target, float(bound)))


if __name__ == "__main__":
    examples()
    finite()
