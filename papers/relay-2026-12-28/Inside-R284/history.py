"""R284. Exact adjacent count data and sixth-order coherent error.

Theorem
-------
For all sufficiently large ladder widths D, a stationary sequential
isometry has the exact middle-output one-site law, the exact two-site
count law, and adjacent trace distance O(D^-6) from the common-phase
average. The last bound includes every two-site measurement. In particular
the R283 two-setting flag is O(D^-6). Only one fresh charge per tick is
supplied. The neutral memory has dimension O(D^2) in addition to the
ladder. It includes a cyclic register with random stationary origin.
This construction does not implement a Gaussian circuit or provide an
external phase. It makes no iid or conditional-output guarantee.

Use L=D+2 and let the ladder hold x-1 units at x=1,...,L-1. A step
s=-1,0,1 updates x to x+s and emits the normalized triplet ket with
1-s pairs. Its target probability is p_s=(1,2,1)/4. In the middle ket
the two placements are coherent and equiprobable. Write A(s)=2s^2-1.
In step coordinates the ideal two-site density is block diagonal by
q=s+r, with block w_q w_q^T and w_q(s,r)=sqrt(p_s p_r).

1. A weak periodic bias of a smooth bounded walk
-------------------------------------------------
Put h(x)=[x(L-x)]^8, zero also at the two exterior sites. For a period M
use lambda_t=(16/L) cos(2 pi t/M), with M an even integer asymptotic to
epsilon L^2. Fix epsilon>0 sufficiently small, independently of L. Use
also the untilted chain with lambda=0. At phase t define

    T_t(s|x) = p_s exp(lambda_t s) h(x+s) / H_t(x)
    H_t(x)   = sum_s p_s exp(lambda_t s) h(x+s).

The periodic stationary law exists and is unique by positivity of
nearest moves and holding on this finite interval, iterating whole
periods. Average over the uniform phase. Constants below are independent
of L, and in the endpoint estimate independent of M.

Endpoint estimate. With d=min(x,L-x) one has E d^-6 = O(L^-6). Here
and below expectations are in the stationary phase and position law.
For a proof use V=x^-4+(L-x)^-4. At 2<=x<=delta L, compare inward
and outward contributions to the first term's drift. The ratio of
the outward increase to the inward decrease is at most

    exp(32/L) ((L-x+1)/(L-x-1))^8 ((x-1)/(x+1))^3.

Indeed the ratio of absolute changes of x^-4 costs at most
((x+1)/(x-1))^5 by integration. For sufficiently small fixed delta
the displayed bound is <=exp(-c/x), since log((x+1)/(x-1))>=2/x.
The inward probability is bounded below and the inward change has
magnitude >=c' x^-5. At x=1 the outward term vanishes. Thus the drift
is <=-c'' x^-6. The other endpoint term costs O(L^-5/x + L^-6)
by Taylor's formula and |E[s|x,t]|=O(1/d). Shrink delta to absorb it.
Reflect for the right endpoint. In the middle the total drift is
O(L^-6). Stationarity of V proves the estimate. Lower inverse moments
follow by Holder.

Let u=h'/h and let b_t(x), a_t(x) be the conditional means of s,A(s).
Expansion of exp(lambda s)(1+s/x)^8(1-s/(L-x))^8 gives, uniformly,

    b = (lambda+u)/2 + O(d^-3)
    a = ((lambda+u)^2 + u')/4 + O(d^-4).

The denominator H/h is bounded away from zero by the holding term.
The expansions hold at bounded d by enlarging constants. The untilted
law has weights h H, hence E A is strictly negative by
sum h(x)h(x+1) < sum h(x)^2. In contrast the periodic law has E A>0
for large L. In fact L^2 h''/h = 56 y^2 - 240 y >= -64 for
y=L^2/(x(L-x))>=4, and E lambda^2 = 128/L^2. The only mixed term obeys

    |E lambda_t u(x_t)| <= C M/L^4.

To see this, the periodic partial sums of lambda have size <=16 M/L.
Sum by parts against E[u(x_t)|t]. A one-step expected change of u at
x is O(d^-3) by |u'|=O(d^-2), |u''|=O(d^-3) and the drift bound.
Use the endpoint estimate and average. In particular

    E A >= 16/L^2 - C M/(2 L^4) - O(L^-4).

These constants do not depend on M. Choose epsilon small enough here,
then hold it fixed in all later bounds which may depend on epsilon.
Mix the two stationary sources with a
fixed neutral flag to obtain E A=0 exactly. This mixing is unconditional.

2. Make all neighboring count probabilities exact
--------------------------------------------------
In either chain E[s_t s_{t+1}]=E A(s_t)+O(L^-3) and
E[A(s_t) A(s_{t+1})]=O(L^-3). Indeed

    b_{t+1}(x+s)=b_t(x)+s u'(x)/2+O(d^-3),
    a_{t+1}(x+s)=a_t(x)+O(d^-3)

on allowed steps because |lambda_{t+1}-lambda_t|=O(L^-3). Thus the
first conditional product mean is b^2+(1+a)u'/4+O(d^-3)=a+O(d^-3)
and the second is a^2+O(d^-3). After mixing both errors are O(L^-3).

Condition on the chain, current phase and x. Let R be the preceding
step law there, T the next step law. Write f=(s,A(s)), and put

    U(s|j) = T(s) [1 + sum_l c_l (f_l(j)-R f_l)(f_l(s)-T f_l)]

for previous step j. Summing over s gives one and averaging over R
returns T exactly. Consequently the old stationary law of phase, x
and previous step stays invariant. Adjacent same-observable moments
change linearly by B c where

    B_kl = E[ Cov_R(f_k,f_l) Cov_T(f_k,f_l) ].

B tends to diag(1/4,1). Indeed E KL(T||p)=O(L^-2) by the expansion
and KL(T||p)<=sum_s (T_s-p_s)^2/p_s. The same average divergence holds for R. The
two conditional entropies coincide by writing the joint entropy of
successive heights both ways and telescoping over phases, and the
marginal step law is unchanged. Strict positivity of divergence away
from p on the compact simplex now gives the limit of both covariances.
Choose c=-B^-1 times the two residual moments. Thus c=O(L^-3) and
positivity holds for large L. Complement averaging, obtained also by
reflecting x and advancing a half-period, kills the remaining odd
moments. Since 1,s,A span all functions of one step, the full pair
distribution is exactly p tensor p.

3. Store the previous step without leaving an orthogonal history
----------------------------------------------------------------
At each context (chain,t,x) use the normalized neutral ket m_j with
components sqrt(U(s|j)). Map it, with the current charge, to

    sum_s sqrt(U(s|j)) |s> |next context, x+s, m'_s>.

The prime denotes the next context's kets. This preserves the entire
Gram of the incoming kets, even when they are linearly dependent.
Different x belong to distinct total charges. The neutral phase and
chain labels advance by a permutation. Thus the map is a conserving
isometry on the used subspace, extendible in each total-charge sector.
The stationary mixture over contexts and previous steps returns exactly
on tracing one output. This supplies an indefinite stationary stream.
Storing j in orthogonal states then overwriting it would fail this proof.

4. Why adjacent trace distance is of sixth order
------------------------------------------------
For a fixed initial context and j, two paths (s,r) of equal q leave
the same charge. Divide their final memory vectors by sqrt(p_s p_r).
With T in place of U their scalar amplitude after division is

    sqrt(h(x+q) exp(lambda_{t+1} q) / H_t(x))
      * exp((lambda_t-lambda_{t+1}) s/2) / sqrt(Z_{t+1}(x+s)),
    Z_t=H_t/h.

For d>=3 adjacent Z values differ by O(d^-3). This follows directly
from the same binomial expansion, since the linear terms in 1/x and
1/(L-x) carry a factor sinh(lambda). The common factor is bounded.
For d<=2 bound the amplitudes by constants, including impossible paths
as zero. Hence divided amplitudes differ by O(d^-3). Using U in place
of T perturbs them by O(L^-3), and the final neutral kets for different
last steps differ by O(L^-3) in norm, since all U/T ratios on allowed
steps are 1+O(L^-3). Therefore the mean squared difference of the
divided vectors is O(L^-6).

Distinct totals have orthogonal remaining charges for each starting x.
Within equal totals the averaged squared norms of the divided vectors
are exactly one by the count calibration. All amplitudes are real.
Thus each ideal entry minus actual entry equals half the mean squared
difference times the two ideal amplitudes, hence is nonnegative and
O(L^-6). The trace distance has the same upper order by finite dimension.
More explicitly the flag F is the sum of these deficits weighted by
w_q(i) w_q(j) / ||w_q||^2, at least 1/6 off diagonal. The trace
distance lies between F and 3F. These statements use the triplet-only
support, where either R283 interferometer tests exactly the ideal rays.

5. Extension to any preassigned fixed count window
--------------------------------------------------
For each fixed K one can calibrate every K-word count probability and
get O_K(L^-6) trace distance on that window. The source may depend on K.
The argument is analytic, and the executable checks below concern K=2.

First, in the original mixture every fixed word has probability equal to
its product weight times 1+O_K(L^-3). With v=lambda+u, expanding the
product of its step likelihood ratios starting at (t,x) gives

    1 + v sum s_i + (v^2+u') [sum_{i<j} s_i s_j
                              + sum_i (s_i^2-1/2)/2] + O_K(d^-3).

The shifted height in each factor contributes u' times the earlier
step sum. Within K of a boundary use the bounded-ratio estimate instead.
The mean v is O(L^-3) by zero drift and the mean v^2+u' is O(L^-4)
by E A=0. Any fixed number of relative O_K(L^-3) updates retains the
word estimate.

Inductively let n sites already have exact product probabilities, with
step law depending on context and at most the last n-1 letters. For
each interior word w of length n-1 consider (j,w,s). Conditional on the
current context and w, j and s are independent. Use the correction in
section 2 with all four products of the two centered features, allowing
coefficients to depend on w. It preserves the stationary law of context
and (j,w) because the shift drops j. The four-by-four response for
conditional endpoint moments given w is the conditional expectation
of the tensor product of the two covariance matrices. It tends to the
invertible product of the p covariances. Indeed the average backward
and forward divergences still agree. Shifting from (context,w,s)
to (next context,w,s) is bijective. By stationarity the latter has
the entropy of (context,j,w). Subtract the entropy of (context,w).
Each w has fixed positive probability.
Conditional endpoint marginals already equal p by the n-site hypothesis.
Correcting the four O_K(L^-3) mixed moments thus makes n+1 sites exact.

For memory length K-1 take neutral kets whose components are square
roots of the probabilities of the next K-1 letters given the history.
The Gram identity of section 3 follows by factoring the first letter
and appending one more at the far end. After K-1 common future letters
both histories coincide, so that last appended overlap is one. At a
common context all these kets differ in norm by O_K(L^-3) since each
allowed future likelihood is within a relative O_K(L^-3) of the base
walk. Finally the scalar amplitude product telescopes as in section 4,
with K-1 intermediate Z factors and tilt differences O_K(L^-3).
The same squared-difference argument proves the trace bound, with at
most 3^(K-1) neutral components per clock and chain. There is no
uniform-in-K conclusion.

Numerics below use epsilon=0.04 as a finite example, verifying both
signs and positivity directly at each size. The existence proof only
requires some sufficiently small constant. Numerical results are not
a determination of the optimal constant or of the necessary clock size.
"""

from itertools import product

import numpy as np


STEP = np.arange(-1, 2)
FEATURE = np.column_stack((STEP, 2*STEP**2 - 1))
P = np.array([0.25, 0.5, 0.25])


def close(x, y):
    np.testing.assert_allclose(x, y, atol=3e-12, rtol=0)


def incoming(a):
    # Re-index an outgoing step as a previous step at the next height.
    b = np.zeros_like(a)
    b[..., :-1, 0] = a[..., 1:, 0]
    b[..., :, 1] = a[..., :, 1]
    b[..., 1:, 2] = a[..., :-1, 2]
    return b


def chain(length, tilted):
    m = max(4, 2*round(0.02*length**2)) if tilted else 1
    x = np.arange(length+1, dtype=float)
    h = (x*(length-x))**8
    lam = int(tilted)*16/length*np.cos(2*np.pi*np.arange(m)/m)
    t = np.stack((h[:-2], h[1:-1], h[2:]), axis=-1)*P
    t = t[None]*np.exp(lam[:, None, None]*STEP)
    z = t.sum(axis=2, keepdims=True)
    t /= z
    start = h[1:-1]*z[0, :, 0]
    start /= start.sum()
    pi = np.empty((m, length-1))
    for _ in range(150):
        for k, trans in enumerate(t):
            pi[k] = start
            w = trans*start[:, None]
            start = w[:, 1].copy()
            start[:-1] += w[1:, 0]
            start[1:] += w[:-1, 2]
        if max(abs(start-pi[0])) < 3e-16:
            break
    else:
        raise AssertionError("stationary iteration")
    pi /= pi.sum()
    joint = np.roll(incoming(t*pi[..., None]), 1, axis=0)
    close(joint.sum(axis=2), pi)
    r = joint/joint.sum(axis=2, keepdims=True)
    fr, ft = r @ FEATURE, t @ FEATURE
    residual = (pi[..., None]*fr*ft).sum(axis=(0, 1))
    dr, dt = (FEATURE-fr[..., None, :]), (FEATURE-ft[..., None, :])
    cr = np.einsum("txa,txai,txaj->txij", r, dr, dr)
    ct = np.einsum("txa,txai,txaj->txij", t, dt, dt)
    matrix = (pi[..., None, None]*cr*ct).sum(axis=(0, 1))
    bias = (pi*ft[..., 1]).sum()
    return bias, residual, matrix, (joint, t, dr, dt)


def density(data, c):
    joint, t, dr, dt = data
    factor = 1+np.einsum("txai,txbi,i->txab", dr, dt, c)
    assert factor.min() > 0
    u = factor*t[..., None, :]
    close(u.sum(axis=-1), 1)
    outgoing = np.einsum("txa,txab->txb", joint, u)
    close(np.roll(incoming(outgoing), 1, axis=0), joint)
    # Explicit amplitudes for the two observed outputs and the three
    # components of the outgoing neutral ket. Wrapped indices have zero
    # coefficient by the exact vanishing of the illegal charge move.
    rho = np.zeros((9, 9))
    for q in range(-2, 3):
        paths, cols = [], []
        for i, j in product(range(3), repeat=2):
            if i+j-2 != q:
                continue
            s = i-1
            amp = joint*u[..., i]
            amp *= np.roll(u[:, :, i, j], (-1, -s), axis=(0, 1))[..., None]
            ket = np.roll(u[:, :, j, :], (-2, -q), axis=(0, 1))
            cols.append(np.sqrt(amp[..., None]*ket[:, :, None, :]).ravel())
            paths.append(3*i+j)
        mat = np.asarray(cols)
        rho[np.ix_(paths, paths)] = mat @ mat.T
    return (rho + rho[::-1, ::-1])/2


def test(length):
    low, high = chain(length, False), chain(length, True)
    assert low[0] < 0 < high[0]
    alpha = -low[0]/(high[0]-low[0])
    def mix(i):
        return (1-alpha)*low[i] + alpha*high[i]
    c = np.linalg.solve(mix(2), -mix(1))
    rho = (1-alpha)*density(low[3], c) + alpha*density(high[3], c)
    close(np.diag(rho), np.kron(P, P))
    ideal = np.zeros_like(rho)
    accept = np.zeros_like(rho)
    q = np.add.outer(STEP, STEP).ravel()
    for k in range(-2, 3):
        ray = (q == k)*np.sqrt(np.kron(P, P))
        ideal += np.outer(ray, ray)
        accept += np.outer(ray, ray)/(ray @ ray)
    diff = ideal-rho
    flag = np.sum(diff*accept)
    dist = sum(abs(np.linalg.eigvalsh(diff)))/2
    assert flag-3e-12 <= dist <= 3*flag+3e-12 and diff.min() > -3e-12
    print(f"{length-2:4} {len(high[3][0]):5} {alpha:.6f} "
          f"{max(abs(c)):.3e} {flag:.6e} {dist:.6e} {flag*length**6:.3f}")


if __name__ == "__main__":
    print("   D clock mix      max|c|    flag         trace_dist   (D+2)^6 flag")
    for size in (24, 32, 48, 64, 96, 128):
        test(size)
    print("All nine adjacent count probabilities agree within 3e-12.")
