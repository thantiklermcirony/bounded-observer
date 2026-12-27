"""R282. A local marker test with basis errors and AA leakage.

Experiment
----------
Use the three input rails of R281 Four, their positive equal superposition,
and absolute counts per preparation. The preselection is one fixed
trace-nonincreasing instrument. Its refined linear branches have an AB
matrix F on the three rails and rows u,v,w,z for AA, BB, empty, full.
For all complex input columns q require the Gaussian identity

    det reshape(F q) = (u q)(v q) - (w q)(z q).

For context on fermionic Gaussian states see S. Bravyi,
https://arxiv.org/abs/quant-ph/0404180 and M. Oszmaniec et al.,
https://arxiv.org/abs/1406.1577. The proof below uses just the displayed
identity and the common norm budget. A cutoff may remove all BB and full
outcomes. It must transmit AA and AB without distortion, or independent
calibration must bound the preselection rates. No coherent postselection
by an untrusted preparation label is allowed. The test handles arbitrary
numbers of unobserved branch labels, including ordinary classical mixing.

On the three basis inputs record AB rates r_i, AA rates A_i and wrong AB
rates f_i, always per start. Targets are 00, psi=(01+10)/sqrt(2), 11.
Check first and third in the occupation basis. On the second uniformly
choose XX, YY or -ZZ and count a negative product as wrong. The wrong
effect is 2/3 times the projector off psi. Put

    e=(f_1, 3 f_2/2, f_3),   Delta=sum e_i,    A=sum A_i,
    S=(r_1-e_1)+(r_2-e_2)/2+(r_3-e_3),   B=(r_2-e_2)/2.

On the fourth input keep one binary score. Uniformly choose either sign
of theta=pi/3. Count a yes if AB occurs and both local analyzers pass

    q_theta = (1, exp(i theta), exp(-i theta), 1)/2.

This is a product of two equal-weight superpositions with opposite phases.
Write P for its average yes probability. This changes the fourth analyzer
of Four. It introduces no new input and needs no joint Bell operation.
For ideal column scale sqrt(D), populations (D,2D,D), A=Delta=0 and
equal real marker overlaps v, the prediction is 12 P=3D(1+2v). The
test below requires 12 P<=6D in that limit, exactly v<=1/2 at every
positive scale. The familiar ++ analyzer weights the columns 1,2,1
instead of 1,1,1. The chosen opposite phases equalize these weights.
For general complex overlaps the binary score reads their real sum.
A distinct four-input option using more local settings is given below.

Bound 1. Small basis errors do not need a fourth root
-----------------------------------------------------
Use the output order 00,psi,11,chi=(01-10)/sqrt(2). In each branch write
the first three rows of F as J=D0+E, D0=diag(a,sqrt(2)b,d), E zero
on the diagonal. Denote the chi row by h. Write epsilon^2=||E||_F^2+
||h||^2. Then sum epsilon^2=Delta, sum |b|^2=B and sum P0=S where
P0=|a|^2+|b|^2+|d|^2. All unmarked summations over branches below are
incoherent. Define

    L = sum |a+b+d|^2,    m = min(|a|,|b|,|d|),   M2 = sum m^2.

The two theta choices cancel the chi cross term. With g=(1,1/sqrt(2),1)
and 1 the all-ones column,

    12 P = sum [ |g J 1|^2 + (3/2) |h 1|^2 ],
    sqrt(12 P) <= sqrt(L) + sqrt(5 Delta).                         (1)

Indeed the linear functional g E 1 on zero-diagonal E has squared norm
5 and (3/2)|h 1|^2 <= (9/2)||h||^2. The term sqrt(L) may also be replaced
by the square root of the sum of (|a|+|b|+|d|)^2, denoted by L_abs.

In this output order the symmetric form for twice the determinant is
diag(J0,1), with J0 swapping the ends and negating the middle. Therefore

    J^T J0 J + h^T h = u^T v + v^T u - w^T z - z^T w.

The last two terms together have rank at most two. Test on a unit kernel
vector and use that J0 is unitary and the minimum singular value of a
matrix equals that of its transpose. This gives

    s_min(J)^2 <= ||h||^2+2||u|| ||v||,
    m <= ||E||_F+sqrt(||h||^2+2||u|| ||v||).

Let T>=sum ||v||^2. One can always take T=3-sum r_i-A. Additional
reliably counted preselection branches can be subtracted. Put C=2 sqrt(A T).
Minkowski and Cauchy-Schwarz bound sqrt(M2) by
sqrt(t)+sqrt(Delta-t+C) where t=sum ||E||_F^2 in [0,Delta]. Its maximum
is at t=min(Delta,(Delta+C)/2). Square this maximum and cap at S/3,
calling the result Z. Each branch's absolute sum is at most
m+sqrt(2(P0-m^2)). Apply Minkowski again and use monotonicity to S/3.

    L <= L_abs <= (sqrt(2(S-Z))+sqrt(Z))^2.                       (2)

Thus the excess in (1)-(2) is O(sqrt(Delta)+A^(1/4)) at fixed rates.
In particular the wrong AB population costs only a square root. A direct
perturbation of the determinant followed by taking roots can lose a power.

Bound 2. An improvement near the absolute rate of Four
-------------------------------------------------------
There is a further constraint on the UNSEEN BB column at input two.
Write Y>=sum |v_2|^2. Twice the determinant of the second AB column has
modulus at least 2|b|^2 minus the squared norm off psi, since psi is an
eigenvector of the form with no mixed terms. Consequently

    sum (|u_2|-|v_2|)^2 <= 1-r_2-(2B-e_2) = 1-4B,
    sqrt(Y) = min(sqrt(T),sqrt(A_2)+sqrt(1-4B))                 (3)

is a valid choice in the second line. In the first line also discarding
the nonnegative sum of (|w_2|-|z_2|)^2 only weakens the inequality.
B>1/4 already excludes this rival. The sharpening matters at B=1/4.

The following second cap can be used together with (2).

    L_abs <= 2S+2[6 sqrt(S Delta)+2 Delta+4 sqrt(A T)
                      + sqrt(2S) (A Y)^(1/4)].                    (4)

To check constants, put x=|a|, y=|b|, z0=|d| and

    e0=( (x+y+z0)^2-2P0 )/2
       =2 x z0 - (y-x-z0)^2/2 <= (x+z0)y.

Ignore branches with e0<=0. If x z0 <= 2 y^2, the least singular value
of D0^T J0 D0 is x z0. The rank-two argument and direct expansion give
x z0 <= 2 sqrt(2P0) epsilon + epsilon^2 + 2||u|| ||v||.
Multiply by two and use 4 sqrt(2)<6.

Otherwise put k=2+1/sqrt(2). Positivity of e0 gives
x+z0 < y+2 sqrt(x z0) <= k sqrt(x z0). Scale the three inputs with
R=diag(q,1,q), q=sqrt(2)y/sqrt(x z0)<1. The three singular values of
(D0 R)^T J0 (D0 R) all equal 2y^2. Also ||D0 R|| <= sqrt(2)k y.
Apply the preceding expansion on these scaled inputs. With v_o=(v_1,v_3),

    y^2 <= [sqrt(2)k epsilon + sqrt(2)||u|| ||v_o||/sqrt(x z0)]y
            + epsilon^2/2 + ||u|| |v_2|.

The positive quadratic root is at most

    (k+sqrt(k^2+1)) epsilon/sqrt(2)
    + sqrt(2)||u|| ||v_o||/sqrt(x z0) + sqrt(||u|| |v_2|).

This follows from the triangle inequality on the square root in the
quadratic formula. Multiply by x+z0 <= min(sqrt(2P0),k sqrt(x z0)).
Use k+sqrt(k^2+1)<6, sqrt(2)k<4 and sum by Cauchy-Schwarz to prove (4).
At exact B=1/4, (3)-(4) charge only O(sqrt(A)) for AA leakage. If also
the empty rate on input two is exactly 1/4, equality in the norm budget
forces A_2=0. That exact special case is not assumed in the confidence test.

Full overlap option
-------------------
Local Pauli tomography on the SAME fourth preparation estimates its
unnormalized AB density R4. Form the three by three matrix C4 by projecting
3 R4 onto the first three output rays and dividing the middle row and
column each by sqrt(2). Let O be the sum of absolute off-diagonal entries
above its diagonal. The matrix is a Gram of three branch lists differing
from the lists of a,b,d by total squared error <=2 Delta, since E has
only two off-diagonals per row. The resulting change in O is at most
2 sqrt(2 S Delta)+2 Delta by Cauchy-Schwarz, using the norm-two adjacency
matrix of the triangle. For the ideal lists the triangle inequality
gives O_ideal <= (L_abs-S)/2. Thus add the stated change to this bound,
using (2) or (4). At zero errors this gives sum |G_ij|<=3/2 on three
equal-scale markers, including arbitrary frustrated phases. The scalar
validation below concerns (1), not nine-setting tomography.

Finite observations
-------------------
Use four independent groups of n starts with the same instrument, each
group identically distributed. Randomize the order with no setting leak.
For each basis input bound r_i above and below, f_i and A_i above.
Bound P below. The 13 tails may be dependent within a trial. Invert the
binomial Chernoff bound n KL(empirical || bound) = log(13/alpha) on
each relevant side, with a union bound. For an upper tail this follows
by applying Markov to exp(t count) and minimizing over t, and likewise
for the lower tail with t negative. This uses a fixed validation size.

Optionally assume certified amplitude error eps for each observed event.
This means that the square roots of its actual and nominal probabilities
differ by at most eps. A sufficient condition is an input ket error e1
after phase alignment and an output event-amplitude map error e2 in
operator norm on the actual space, with eps=e1+e2. Use contractivity,
including the flag for any randomized choice. Alternatively a trusted
absolute probability error eta gives eps=sqrt(eta). Common unitary
changes of the input basis with its superposition transported exactly,
or common local rotations of the entire output frame, need no allowance.
Unknown relative rotations do. Missing counts, drift or source labels
cannot be silently treated as zero leakage. Include calibration failure
probabilities in the final error budget.

Use the lower endpoint for P and B, upper for S,A,A_2,Delta,T. All
resulting caps are monotone in the adverse directions. For (2) this
also follows by maximizing over 0<=Z<=min(M2_bound,S/3). The reported
margin is the lower sqrt(12 P) minus the upper right side of (1).
Only positive values reject the specified branch model.
"""

from math import log, sqrt

import numpy as np


def caps(S, delta, aa, aa2, T, B):
    """Return the two upper bounds for L_abs."""
    C = 2*sqrt(aa*T)
    t = min(delta, (delta+C)/2)
    Z = min(S/3, (sqrt(t)+sqrt(delta-t+C))**2)
    first = (sqrt(2*(S-Z))+sqrt(Z))**2
    rootY = min(sqrt(T), sqrt(aa2)+sqrt(max(0., 1-4*B)))
    second = 2*S+2*(6*sqrt(S*delta)+2*delta+4*sqrt(aa*T)
                    + sqrt(2*S)*sqrt(sqrt(aa)*rootY))
    return first, second


def raw(r, e, aa, P):
    """All entries are nominal probabilities per input."""
    S = (r-e) @ np.array([1., .5, 1.])
    delta = e.sum()
    T = max(0., 3-r.sum()-aa.sum())
    B = (r[1]-e[1])/2
    h = caps(S, delta, aa.sum(), aa[1], T, B)
    return sqrt(12*P)-sqrt(min(h))-sqrt(5*delta)


def kl(a, b):
    if a == b:
        return 0.
    if b == 0 or b == 1:
        return float('inf')
    return ((a*log(a/b) if a else 0.) +
            ((1-a)*log((1-a)/(1-b)) if a < 1 else 0.))


def endpoint(count, n, lower, eps, alpha):
    f = count/n
    left, right = (0., f) if lower else (f, 1.)
    if left != right:
        for _ in range(65):
            mid = (left+right)/2
            inside = n*kl(f, mid) <= log(13/alpha)
            if lower == inside:
                right = mid
            else:
                left = mid
    if lower:
        return max(0., sqrt(left)-eps)**2
    return min(1., sqrt(right)+eps)**2


def validation(n, counts, eps=0., alpha=.05):
    assert len(counts) == 10 and 0 < alpha < 1 and eps >= 0
    assert all(0 <= v <= n and int(v) == v for v in counts)
    assert all(counts[i+3] <= counts[i] <= n-counts[i+6] for i in range(3))
    def bound(v, lower=False):
        return endpoint(v, n, lower, eps, alpha)
    r = np.array([bound(v) for v in counts[:3]])
    rmin = np.array([bound(v, True) for v in counts[:3]])
    e = np.array([bound(v) for v in counts[3:6]]) * np.array([1., 1.5, 1.])
    aa = np.array([bound(v) for v in counts[6:9]])
    P = bound(counts[9], True)
    B = max(0., (rmin[1]-e[1])/2)
    if B > .25:
        return float('inf')
    T = max(0., 3-rmin.sum())
    h = caps(r @ np.array([1., .5, 1.]), e.sum(), aa.sum(), aa[1], T, B)
    return sqrt(12*P)-sqrt(min(h))-sqrt(5*e.sum())


def direct(branches):
    """Rows are AA, BB, empty, full, 00, 01, 10, 11."""
    u, v, w, z = (branches[:, j, :] for j in range(4))
    F = branches[:, 4:, :]
    norm = lambda x: np.sum(abs(x)**2)
    G = np.einsum('aji,ajk->ik', branches.conj(), branches)
    assert np.linalg.eigvalsh(G)[-1] <= 1+1.e-11
    J0 = np.fliplr(np.diag([1., -1., -1., 1.]))
    def outer(a, b):
        return np.einsum('ji,jk->jik', a, b)
    target = outer(u, v)+outer(v, u)-outer(w, z)-outer(z, w)
    assert np.linalg.norm(F.transpose(0, 2, 1) @ J0 @ F-target) < 1.e-10
    r = np.sum(abs(F)**2, axis=(0, 1))
    cols = np.stack((F[:, 0, 0], (F[:, 1, 1]+F[:, 2, 1])/2, F[:, 3, 2]))
    e = np.maximum(0., r-np.array([1., 2., 1.])*np.sum(abs(cols)**2, axis=1))
    aa = np.sum(abs(u)**2, axis=0)
    out = F @ (np.ones(3)/sqrt(3))
    P = 0.
    for theta in (np.pi/3, -np.pi/3):
        q = np.array([1., np.exp(1j*theta), np.exp(-1j*theta), 1.])/2
        P += norm(out @ q.conj())/2
    S, delta = norm(cols), e.sum()
    B = norm(cols[1])
    L = norm(abs(cols).sum(axis=0))
    T = max(0., 3-r.sum()-aa.sum())
    bounds = caps(S, delta, aa.sum(), aa[1], T, B)
    assert L <= min(bounds)+1.e-10
    assert sqrt(norm(v[:, 1])) <= sqrt(aa[1])+sqrt(max(0., 1-4*B))+1.e-10
    assert raw(r, e, aa, P) <= 1.e-9
    rows = sqrt(3)*np.stack([out[:, 0], (out[:, 1]+out[:, 2])/2, out[:, 3]])
    O = np.sum(abs(np.triu(rows @ rows.conj().T, 1)))
    assert O <= (min(bounds)-S)/2+2*sqrt(2*S*delta)+2*delta+1.e-10
    return P, S, aa.sum(), e.sum()


def leakage_example(b):
    """Common attenuation. A^(1/4) is necessary for the relaxed branch test.

    Set D=1/8 and s=sqrt(D/2). The columns of normalized marker amplitudes
    before dividing by sqrt(D) are (p,0,r), (q,q,b), (0,p,r). Here
    2q^2+b^2=D, p^2+r^2=D and p q+r b=r^2. All three overlaps are r^2/D.
    At b=0 all p,q,r=s. Implicit differentiation gives dr/db=1/3 there.
    So visibility exceeds 1/2 to first order while AA is b^4/D and all
    wrong populations vanish. The row construction below satisfies TNI
    strictly at zero, hence throughout an open neighborhood, and the empty
    probabilities of the attenuated example also agree. This is a sharp
    scaling obstruction for tests using only the stated linear Gaussian
    branch identity and norm budget. No synthesis of these branches from
    a more restricted family of physical gates is presumed.
    """
    D = .125
    s = sqrt(D/2)
    q = sqrt((D-b*b)/2)
    left, right = 0., sqrt(D)
    for _ in range(70):
        r = (left+right)/2
        if sqrt(D-r*r)*q+r*b > r*r:
            left = r
        else:
            right = r
    r = (left+right)/2
    p = sqrt(D-r*r)
    F = np.zeros((3, 8, 3), complex)
    F[:, 4, 0] = [p, 0., r]
    F[:, 5, 1] = F[:, 6, 1] = [q, q, b]
    F[:, 7, 2] = [0., p, r]
    F[:2, 2, 1], F[:2, 3, 1] = s, q*q/s
    F[2, 2, 0], F[2, 3, 2] = sqrt(D), -r*r/sqrt(D)
    F[2, 0, 1], F[2, 1, 1] = -b*b/sqrt(D), sqrt(D)
    P, S, aa, e = direct(F)
    visibility = r*r/D
    assert abs(P-D*(1+2*visibility)/4) < 1.e-11
    assert abs(S-3*D)+e < 1.e-11 and abs(aa-b**4/D) < 1.e-12
    return visibility, aa


def saturated_example(b=0., angle=0.):
    """Sharp error powers at full rate. Put D=1/4, s=sqrt(D/2).

    Use marker amplitudes (p,b,r), (s,s,0), (b,p,r) before dividing by
    sqrt(D). With p^2+b^2+r^2=D and s(p+b)=2pb+r^2, all three overlaps
    agree. At b=0, p=r=s. Differentiation gives p'=1/3. Thus visibility
    grows to first order while A=2(p b/D)^2 and there is no basis error.
    Empty rates agree, the second input consumes norm one and the other
    two columns have strict slack near zero. Hence a sqrt(A) allowance
    is necessary there even for the full uniform marker table.

    Separately set b=0 and rotate both AB arms of the first refined
    branch by the same real angle. The determinant and all column Grams
    are unchanged. Its unnormalized sum of three columns starts at
    s(1,1,1,0), with derivative s(-2,1,1,2). Against either fourth
    product analyzer this gives dP/dangle=s^2/3. Wrong populations have
    zero first derivative. This forces a sqrt(Delta) allowance in the
    scalar inequality (1) with the reported populations and wrong counts.
    It makes no assertion about all possible tomographic tests.
    """
    D, s = .25, sqrt(.125)
    p = (-(s-2*b)+sqrt((s-2*b)**2+4*(D-b*b-s*b)))/2
    r = sqrt(D-b*b-p*p)
    F = np.zeros((3, 8, 3), complex)
    F[:, 4, 0], F[:, 7, 2] = [p, b, r], [b, p, r]
    F[:2, 5, 1] = F[:2, 6, 1] = s
    F[:2, 2, 1] = F[:2, 3, 1] = s
    F[2, 2, 0], F[2, 3, 2] = sqrt(D), -r*r/sqrt(D)
    F[:2, 0, 0], F[:2, 1, 2] = p*b/D, D
    U = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
    F[0, 4:] = np.kron(U, U) @ F[0, 4:]
    P, S, aa, delta = direct(F)
    assert abs(aa-2*(p*b/D)**2) < 1.e-11
    if angle == 0:
        assert abs(P-(D+2*s*(p+b))/4) < 1.e-11 and delta < 1.e-11
    return 12*P-2*S, aa, delta


def checks():
    rng = np.random.default_rng(282)
    # The symmetric involution tests twice (det F - uv + wz).
    J = np.zeros((8, 8))
    J[0, 1] = J[1, 0] = -1
    J[2, 3] = J[3, 2] = 1
    J[4:, 4:] = np.fliplr(np.diag([1., -1., -1., 1.]))
    A = (np.eye(8)+J)/2+1j*(np.eye(8)-J)/2
    for _ in range(300):
        F = []
        for _ in range(2):
            O = np.linalg.qr(rng.normal(size=(8, 8)))[0]
            F.append((A @ O @ A.conj().T)[:, [0, 2, 4]]/sqrt(2))
        direct(np.stack(F))
    print("300 pairs of random isotropic frames passed both caps and local readout.")
    print("Perturbation    visibility       AA sum      excess / AA^(1/4)")
    for b in (0., .03, .01, .003, .001, .0001):
        v, aa = leakage_example(b)
        print(f"{b:12g}    {v:.8f}    {aa:.3g}       {(v-.5)/aa**.25 if b else 0.:.7f}")
    print("Full rate, separate excess (12P-2S) / sqrt(AA) and / sqrt(wrong population)")
    for b in (.01, .001, .0001):
        score, aa, _ = saturated_example(b=b)
        rotated, _, delta = saturated_example(angle=b)
        assert score > 0 and rotated > 0
        print(f"{b:12g}    {score/sqrt(aa):.8f}    {rotated/sqrt(delta):.8f}")
    a = np.array([.25, .5, .25])
    assert abs(raw(a, 0*a, 0*a, .125)) < 1.e-12
    print("Synthetic starts PER input, D=.25, alpha=.05. Positive rejects.")
    print("n          visibility    wrong/arm    AA/arm    amp err     margin")
    for n, v, f, aa, eps in [(10000, 1., 0, 0, 0.), (100000, 1., 0, 0, 0.),
                              (1000000, .9, 0, 0, 0.), (1000000, .9, 2, 1, .0005),
                              (1000000, .5, 0, 0, 0.), (10000000, .75, 2, 1, .0001)]:
        counts = [n//4, n//2, n//4, f, f, f, aa, aa, aa, round(n*(1+2*v)/16)]
        margin = validation(n, counts, eps)
        print(f"{n:9d}    {v:7.2f}         {f:3d}       {aa:3d}      {eps:.5f}    {margin:+.7f}")
        if v == .5:
            assert margin < 0
        if n == 10000000:
            assert margin > 0


if __name__ == "__main__":
    checks()
