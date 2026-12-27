"""R293. What compulsory records can certify about untouched Schmidt rank.

Assume independent repetitions of the same process and private binary
balanced Lüders readouts. No contact is skipped in the data. The target
is a particular signal just before its contact on the trajectory with
all prior contacts replaced by identity. Its joint state with ALL
private memory is assumed pure. Only under that assumption does the
rank of its marginal equal its Schmidt rank. A mixed device can present
a mixed signal without entanglement. Nothing below certifies purity of
the global preparation, identifies a specific hidden system or needs
the terminal lamp.

1. An observable witness from the whole prefix
-----------------------------------------------
Fix the first L readouts in advance. Call one designated prefix of
answers the reference string. Let P be its measured probability and
sigma the target signal marginal averaged over ALL observed prefixes.
If the untouched signal has rank <=k, the largest k eigenvalues of
sigma have sum at least F, where

    F=1                                                   (L=0)
    F=P^2+(1-P)^2                                         (L=1)
    F=P max(0,1-L(1-P)/(2P))^2                            (L>1).

Use zero in the last case if P=0. This needs no prior Schmidt caps.
For L=1, purify the input and retain the environments of every common
channel. The two unnormalized projected vectors have inner products
P and 1-P with the untouched vector. Subsequent common isometries
preserve both. The untouched vector lies in the target rank-k signal
support tensored with the remaining space. Projecting the two branches
onto this space and summing squared norms gives the claimed inequality.

For L>1 keep just the reference path in this proof. Its conditional
probabilities p_i multiply to P. Each normalized Lüders projection
turns the real unit vector through theta_i=acos(sqrt(p_i)). All
intervening common isometries preserve angles. Comparing recursively
with the untouched trajectory gives total angle at most sum theta_i.
Since -2 log cos theta >= theta^2 on [0,pi/2), this sum is at most
sqrt(-L log P) <= sqrt(L(1-P)/P). Now cos x >= 1-x^2/2. If the
displayed positive part is nonzero the angle bound is below pi/2.
The projection weight from this path alone is at least F. This use
of one path in the proof does not discard any trials in the test.

For a target qubit, write sigma=(I+r.sigma_Pauli)/2. Rank one on the
untouched trajectory implies ||r|| >= max(0,2F-1). Give each of the
three Pauli questions n independent runs, in a privately shuffled order.
Use the same prefix policy in all 3n runs. Estimate r by the three
sample means of the signs. Challenge rank one only if

    at most 3 of the 3n prefixes differ from the reference string
    AND the Euclidean length of the measured vector is <= t.

For L=0 the first condition is automatic. Predeclare ONE design from
the table below. The values p0 are analysis cutoffs, not calibrations.

    L    n per axis    total    p0       t
    0        45         135     1       .43
    1        75         225     .943    .34
    2        90         270     .952    .31
    4       120         360     .960    .26

If P<p0 the probability of at most three misses is below .001 by
the exact binomial tails. Otherwise R=2F(p0)-1 is a lower bound on
the true length (all cutoffs exceed 1/2). Along the true unit direction
r/||r|| the projected estimate has mean ||r|| and sum of squared
individual ranges 4/n. The one-sided Hoeffding bound for passing the
length test is exp(-n(R-t)^2/2) < .001. Independence of the two tests
is unnecessary. This controls the conjunction even though we reuse
every trial. The strict margins below use integer and rational checks.
Each design has power above .95 for a deterministic prefix and a
maximally mixed target, e.g. prescribed input eigenstates followed
by one half of a Bell pair. A candidate prefix can also be selected
on fresh pilot data excluded from the predeclared test.

2. Arbitrary even target dimension, with only binary questions
-------------------------------------------------------------
When F>k/m, rank <= k forces

    purity(sigma) >= F^2/k + (1-F)^2/(m-k).

Indeed split the spectrum into its largest k and the rest, and apply
Cauchy-Schwarz on each side. For two independent repetitions choose
the same fresh random observable O at the target and record whether
the two signs agree. With probability 1/(m+1) use a uniformly balanced
diagonal sign pattern. Otherwise choose a uniform perfect matching of
the levels and on each pair independently use a fair choice among
X,-X,Y,-Y. This is one balanced binary projection per repetition.
The same Lüders instrument is returned even if the lab implementer
could refine the readout. Averaging yields

    Pr(agree) = (1 + (m purity(sigma)-1)/(m^2-1))/2.

For the diagonal menu the sign correlation of distinct entries is
-1/(m-1). For the matching menu each pair occurs with probability
1/(m-1) and contributes mean square 2 |sigma_ij|^2. The cross terms
vanish by independent signs. Adding gives the formula. Independent
pairs therefore allow an ordinary lower-tail binomial test. This
general menu is a simple alternative to the leaner three-axis test.

Known support can remove disturbance bias. If each prior untouched
marginal has known support of dimension k_i < m_i, include the whole
support in a balanced positive projector when k_i<=m_i/2. Otherwise
choose m_i/2 of the k_i support basis vectors uniformly as the positive
projector. Multiply the two target signs by the respective products
of earlier signs, independently choosing the earlier settings in the
two runs. The signed mean branch map P X P-(I-P)X(I-P)=P X+X P-X
on the untouched input averages to eta_i X, with

    eta_i = min(1,(m_i-k_i)/k_i).

Induction restores the exact untouched marginal in signed expectation.
The pair correlation above then uses the untouched purity, multiplied
after subtracting the 1/m baseline by (product eta_i)^2. No preceding
support assumption is needed for the first witness. Estimated supports
cannot silently replace the exact supports in this identity.

3. The obstruction is real even for pure, nonuniform inputs
-------------------------------------------------------------
With two qubits let the first signal and memory be in
psi=sqrt(p)|00>+sqrt(q)|11>, q=1-p, 1/2<=p<1. Suppose one model's
untouched second signal is exactly |0>. Among all models with the
same compulsory records in all orientations, the greatest possible
untouched leakage into |1> is EXACTLY 4pq.

For the upper bound measure the first signal in its Schmidt basis
and the second in the 0,1 basis. In model A the measured leakage is
at most 1-(p^2+q^2)=2pq by the L=1 proof, applied to this specific
support. In any indistinguishable model B the measured leakage is
the same. The omitted input X satisfies X<=2(PXP+(I-P)X(I-P))
by positivity of (2P-I) X (2P-I). Positivity of later dynamics gives
the bound 4pq. The upper bound does not assume the second model uses
the same memory or preparation.

For attainment the first contact is the same in both models. Generate
the second signal from a hidden effect E on the returned first pair.
Use E_A=I-|psi><psi|, E_B=E_A+2 sqrt(pq) C with

    C=|00><11|+|11><00|-2 sqrt(pq)(|01><01|+|10><10|).

The 00,11 block of E_B is the rank-one projector with diagonal q,p
and positive off-diagonal sqrt(pq). The other two eigenvalues are
1-4pq. For every balanced branch P, the expectation of C on
(P tensor I)psi is 2 sqrt(pq)(P_00 P_11 - |P_01|^2)=0. Thus every
branch gives the same conditional second signal in both models.
Untouched probabilities are 0 and 4pq. The second model has rank two
for every nonuniform full-rank first input. To attain a maximally
mixed second signal whenever 4pq>=1/2, interpolate toward E_A to
give untouched leakage 1/2. This includes the uniform first input.

4. Any full-rank bottleneck in even dimension can hide all later ranks
--------------------------------------------------------------------
Take an arbitrary full-rank first marginal with eigenvalues lambda_i,
purified as psi=sum sqrt(lambda_i)|ii>. Write m for its dimension,
tau=m min lambda_i, Phi for the uniform pair projector, and

    D=I tensor diag(sqrt(min lambda / lambda_i)),
    G=D (2 Phi-I) D.

This Hermitian contraction has expectation tau on psi and expectation
zero on (P tensor I)psi for every balanced branch. Indeed D takes
psi to sqrt(tau) times the uniform pair and commutes with P. Define
E_A=(I-|psi><psi|)/2 and E_B=E_A+(tau/4)G. Both are effects.
For a psi+w with w perpendicular to psi the lower quadratic bound
on E_B is tau^2 |a|^2/4 - tau |a| ||w||/2 + ||w||^2/4, nonnegative.
Its upper norm is at most 3/4. The untouched probabilities differ
by tau^2/4, strictly positive even for a very nonuniform spectrum.

For either construction use an isometry on an incoming vector x.
Send |0> with retained amplitude sqrt(I-E)x and each of the other
r-1 signal levels with retained amplitude sqrt(E)x/sqrt(r-1), giving
every level an orthogonal private flag. The total vector stays pure.
The reduced signal has diagonal 1-e,e/(r-1),...,e/(r-1), where
e=<x,E x> on normalized input. Thus the second untouched ranks can
be one versus ANY r up to the target dimension, but the measured
signal is identical on each earlier branch. Use fresh fixed signals
afterwards, ignore the private flags and hold the lamp fixed. This
hides the rank even under adaptive measurements, and a common prefix
can be prepended. The construction exhibits indistinguishable devices,
not an assertion that every device with full-rank inputs is ambiguous.
"""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial, sqrt
import numpy as np


def supported(L, p):
    if L == 0:
        return F(1)
    if L == 1:
        return p*p+(1-p)**2
    return p*max(0, 1-L*(1-p)/(2*p))**2 if p else F(0)


def fair_power(n, t):
    # All three unbiased binomials, grouped by squared sign sums.
    masses = {}
    for i in range(n+1):
        s = (2*i-n)**2
        masses[s] = masses.get(s, 0)+comb(n, i)
    total = 0
    cap = int((n*t)**2)
    for x, a in masses.items():
        for y, b in masses.items():
            if x+y <= cap:
                total += a*b*sum(c for z, c in masses.items() if x+y+z <= cap)
    return F(total, 2**(3*n))


def designs():
    print("Prior slots   total runs   t    prefix bound   length bound   ideal power")
    for L, n, p, t in [(0, 45, 1000, 43), (1, 75, 943, 34),
                       (2, 90, 952, 31), (4, 120, 960, 26)]:
        p, t = F(p, 1000), F(t, 100)
        fail = sum(comb(3*n, j)*(1-p)**j*p**(3*n-j) for j in range(4)) if L else 0
        R = 2*supported(L, p)-1
        assert R > t
        exponent = n*(R-t)**2/2
        length = 1/sum(exponent**j/factorial(j) for j in range(32))
        power = fair_power(n, t)
        assert max(fail, length) < F(1, 1000) and power > F(95, 100)
        print(f"{L:11d}   {3*n:10d}   {float(t):.2f}   {float(fail):.8f}"
              f"     {float(length):.8f}     {float(power):.6f}")


def controls(rng, m):
    for _ in range(32):
        z = rng.normal(size=(2, m, m))
        v = np.linalg.qr(z[0]+1j*z[1])[0][:, :m//2]
        P = v@v.conj().T
        yield P
        yield np.eye(m)-P


def check_effects(rng, psi, A, B, value):
    m = round(sqrt(len(psi)))
    for E, target in [(A, 0.), (B, value)]:
        ev = np.linalg.eigvalsh(E)
        assert ev[0] >= -2e-13 and ev[-1] <= 1+2e-13
        assert abs(np.vdot(psi, E@psi)-target) < 2e-13
    for P in controls(rng, m):
        x = (P@psi.reshape(m, m)).ravel()
        assert abs(np.vdot(x, (B-A)@x)) < 2e-13


def hidden():
    rng = np.random.default_rng(293)
    for p in (.5, .63, .83, .97, .999):
        q = 1-p
        psi = np.array([sqrt(p), 0., 0., sqrt(q)])
        A = np.eye(4)-np.outer(psi, psi)
        C = np.diag([0., -2*sqrt(p*q), -2*sqrt(p*q), 0.])
        C[0, 3] = C[3, 0] = 1.
        B = A+2*sqrt(p*q)*C
        check_effects(rng, psi, A, B, 4*p*q)
        print(f"p={p:.3f}   sharp hidden qubit leakage {4*p*q:.6f}")
    for m in (2, 4, 6, 8):
        for weights in (np.ones(m), np.arange(1., m+1)**2):
            lam = weights/weights.sum()
            psi = np.diag(np.sqrt(lam)).ravel()
            uniform = np.eye(m).ravel()/sqrt(m)
            tau = m*min(lam)
            D = np.tile(np.sqrt(min(lam)/lam), m)
            I = np.eye(m*m)
            G = D[:, None]*(2*np.outer(uniform, uniform)-I)*D
            A = (I-np.outer(psi, psi))/2
            check_effects(rng, psi, A, A+tau*G/4, tau*tau/4)
            eta = np.diag(1/np.sqrt(lam)).ravel()
            c = m/np.linalg.norm(eta)
            eta /= np.linalg.norm(eta)
            A = I-np.outer(psi, psi)
            Dsharp = np.outer(psi, eta)+np.outer(eta, psi)-c*I
            check_effects(rng, psi, A, A+c*Dsharp, c*c)
    print("21 pairs of effects including 8 sharp general cases, each checked on 64 complex balanced branches.")


def limited_menu():
    # Check every listed setting at m=4 on a non-real mixed test state.
    m = 4
    a = np.array([[1, 2j], [3j, -1], [1j, 1], [2, 1j]])
    rho = a@a.conj().T
    rho = rho/np.trace(rho)
    def second(O):
        assert np.allclose(O@O, np.eye(m)) and abs(np.trace(O)) < 1e-12
        return np.trace(rho@O).real**2
    diagonal, paired = [], []
    for subset in combinations(range(m), m//2):
        O = np.diag([1 if i in subset else -1 for i in range(m)])
        diagonal.append(second(O))
    for j in range(1, m):
        other = [k for k in range(1, m) if k != j]
        for x, y in product((1, -1, 1j, -1j), repeat=2):
            O = np.zeros((m, m), complex)
            O[0, j], O[other[0], other[1]] = x, y
            paired.append(second(O+O.conj().T))
    actual = (np.mean(diagonal)+m*np.mean(paired))/(m+1)
    expected = (m*np.trace(rho@rho).real-1)/(m*m-1)
    assert abs(actual-expected) < 1e-13
    print("Four-level purity identity checked over 6 diagonal and 48 paired settings.")


if __name__ == "__main__":
    designs()
    limited_menu()
    hidden()
