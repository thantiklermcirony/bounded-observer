# Opposite answers from clocks with matched timing statistics

**Daniel John Murray · Bounded Observer R416 · 30 December 2026 · Written mathematics for review**

[Guide](README.md) · [Prior work and two examples](Context.md) · [Noise model](Jitter.md) · [Exact calculations](calibration.py) · [Transcript](calibration.txt)

Suppose two readers observe the same binary system at randomly chosen delays. Their delay distributions match on the mean, variance and many higher moments. One reader always reports a change. The other never does. What must be true about the system?

Under a stationary clock model, **all frequencies coupled to the record must flip sign at a common short delay and return at twice that delay**. There is an exact upper bound on how late this can happen. When the calibration is almost complete it also gives a practical prediction at the very first two ticks.

## 1. Inputs and observable

Use a fixed finite Hamiltonian, tick interval $\tau$, stationary density, one fixed sharp binary observable with eigenvalues $\pm1$, and fresh trials with two Lüders readings. No intervening monitoring. Each delay is chosen independently of the system. Let $f_j$ be the probability the two answers disagree at lag $j$. For a zero delay use the immediately repeated sharp measurement. The [spectral argument](Context.md) gives

```math
 f_j=\int \frac{1-\mathrm{Re}(z^j)}{2}\,d\nu(z)
     =\frac14\int|1-z^j|^2\,d\nu(z),\qquad |z|=1. \tag{1}
```

The probability law $\nu$ weights energy differences according to the matrix elements of the measured observable. Here $\hbar=1$. There is no need for equal one-time marginals to obtain the unconditional disagreement probability. To interpret it as both conditional scores in [R415](../Draft-R415/Record.md), use a symmetric binary partition with equal stationary masses and the assumptions there.

Conversely any finite mixture of these frequencies is realized by a direct sum of two-level rotations with the corresponding stationary block weights. Real parts cannot distinguish $z$ from $\bar z$. Different absolute energies and multiplicities are possible. The two readers share **the same** function $f$. Timing-dependent changes of measurement or source can defeat that premise.

For laws $p,q$ on $0,\ldots,d$ define $e=p-q$ and $\Delta_f=|\sum e_j f_j|$. At fixed laws, the exact worst disagreement over (1) is
$$
 \max_{0\le\theta\le\pi}
 \left|\sum_j e_j(1-\cos(j\theta))/2\right|. \tag{2}
$$
An average cannot exceed the largest absolute single-frequency response. A single qubit at that frequency attains it. The same proof holds for arbitrary real coefficients comparing two linear processing rules, without assuming they are probabilities. In that use the answer need not lie in $[0,1]$. A passed constant-input test checks just the coefficient sum. A rising-step test checks suffix sums. An oscillating clock checks (2). [Context](Context.md) shows the sharp factor of $d$ between the last two worst errors for a pair of probability laws.

## 2. All ways of matching a finite list of moments

Take $`0\le k<d`$ and require
$$
 \sum_{j=0}^d e_j j^a=0,\qquad a=0,\ldots,k, \tag{3}
$$
with $j^0=1$ throughout. Use $k=d$ or higher and interpolation already forces $p=q$. The following finite formula gives the largest possible disagreement for a **fixed record** $f$, over all matched laws. For each ordered subset $`S=(j_0<\dots<j_{k+1})`$ set
$$
 u_i=\frac1{\prod_{h\ne i}(j_i-j_h)},\qquad
 w_i=\frac{u_i}{\sum_{u_h>0}u_h}.
$$
Then
$$
 D_k(f)=\max_S\left|\sum_{i=0}^{k+1} w_i f_{j_i}\right|
       =2\min_{\deg P\le k}\max_{0\le j\le d}|f_j-P(j)| . \tag{4}
$$

**Proof.** Differences of matched probability laws are exactly the signed vectors satisfying (3) with $\ell^1$ norm at most two. The positive and negative parts have the same mass at most one. Pad each with the same remaining probability mass. A nonzero optimum can be taken at norm two. If its support has more than $k+2$ entries, choose a nonzero perturbation on this support preserving the $k+1$ equalities and the sum weighted by the current signs. Both small directions remain feasible, so optimality forces zero change in the linear objective after choosing its sign. Move to the first vanished coordinate. Repeat. No nonzero vector on at most $k+1$ nodes obeys (3) by interpolation. On $k+2$ nodes the nullspace is one-dimensional. Its displayed generator follows by taking the top coefficient in Lagrange interpolation of each monomial through degree $k$. The signs alternate. Normalization gives positive mass one. When the optimum is zero every such subset also gives zero.

For the distance identity, subtract any degree-$`k`$ polynomial before pairing with $e$ for the upper bound. For the converse consider the vector $f$ modulo the subspace of polynomial tables, with quotient of the sup norm. A norm-one supporting functional at a nonzero class lifts to a functional on the full table annihilating that subspace and having $\ell^1$ norm one. Double it to obtain feasible $e$. The zero class gives both sides zero. This is the elementary finite-dimensional duality of approximation and signed measures.

For example with $\cos\theta=-2/5$, delays 0 through 6 and matching through degree two, one optimal support is $2,3,5,6$ and the sharp difference is $13328/15625$. The [rational search](calibration.py) reproduces this without sampling the angle.

## 3. The short common flip

For (1) and (3), the following statements are equivalent.

1. Some matched laws give $\Delta_f=1$.
2. Some integer $1\le h\le\lfloor d/(k+1)\rfloor$ satisfies $z^h=-1$ for every occupied record frequency.
3. The phases in units of $\pi$ are reduced fractions $p_i/q_i$ with odd numerator, all denominators have the same power of two in their factorization, and their least common multiple $Q$ obeys $(k+1)Q\le d$.

**Proof.** By (4) choose an alternating optimizer. For a difference of one, each positive site has value one and each negative site zero, or vice versa. By (1), at a zero site all the occupied powers equal $+1$, and at a unit site they all equal $-1$. Two successive sites have opposite signs. Their distance $h$ is a simultaneous flip time. The shortest such separation is at most $d/(k+1)$. Conversely use the sites $0,h,\ldots,(k+1)h$. Alternating binomial weights matched through degree $k$ give a difference of one. In phase units $z^h=-1$ means $h p_i/q_i$ is an odd integer for every $i$. Thus $h$ is an odd multiple of each $q_i$ and all $p_i$ are odd. This is possible exactly under the stated common-power condition, with least positive solution $Q$. This proves all directions.

In particular at $h$ the measured sign reverses and at $2h$ it returns, on the support of the stationary state in the sense of the pair probabilities. The conclusion involves the observable and its populated matrix elements. It does not require all of $H$ to be periodic. The factor $k+1$ is sharp by a single phase $\pi/h$ and the spaced binomial construction. Matching more calibration moments restricts a perfect hidden reversal to a shorter period.

## 4. Stability with explicit constants

Assume exact moment matching but $\Delta_f\ge1-\epsilon$. Choose a maximizing subset by (4). At two consecutive nodes of distance $h$ with weights of magnitude $a,b>0$, orient the labels so that the first is meant to stay and the second to flip, or reverse the roles. Their weighted error is at most $\epsilon$. If $j$ is the first node, the triangle inequality gives
$$
 |1+z^h|=|z^j+z^{j+h}|\le |1-z^j|+|1+z^{j+h}|.
$$
With opposite orientation exchange the two signs on the right. Squaring by weighted Cauchy–Schwarz and averaging gives
$$
 1-f_h\le(1/a+1/b)\epsilon,\qquad f_{2h}\le4(1-f_h). \tag{5}
$$
The second bound uses $|1-z^{2h}|\le2|1+z^h|$. The shortest adjacent pair again supplies $h\le\lfloor d/(k+1)\rfloor$. For a bound known without the optimizer, take the largest reciprocal sum over the selected shortest pairs of all subsets. It can be very large. Measured moments with error require calibration bounds of their own. In particular (3) cannot simply be replaced by rounded equality.

**A useful choice of experiment.** Let $s=k+1\ge2$, choose the two binomial parity laws on $0,h,\ldots,sh$, and write $C=\Delta_f$. At a single frequency the absolute difference is bounded by $|(1-z^h)/2|^s$, since the difference of the generating polynomials is $(1-z^h)^s/2^{s-1}$. This is no greater than $|1-z^h|^2/4$. After mixing, $C\le f_h$. Also $f_{2h}=4\mathbb E[x(1-x)]$ for $x=|1-z^h|^2/4$. Concavity gives
$$
 C\ge1/2 \quad\Longrightarrow\quad
 \boxed{f_h\ge C,\qquad f_{2h}\le4C(1-C).} \tag{6}
$$
If each actual schedule is within total variation $\delta_p,\delta_q$ of its intended law, the ideal contrast is at least the true observed contrast minus $\delta_p+\delta_q$, since $0\le f_j\le1$. Use that lower bound in (6) if still above one half. Account for statistical error separately. Shared drift in the waiting times can change the frequency model itself, as [Jitter](Jitter.md) demonstrates.

Take $s=8,h=1$. The schedules match seven nontrivial moments. If contrast is at least .999, a direct one-tick test must flip at least 99.9% of the time and a two-tick test must flip at most 0.3996%. Keep these direct checks separate from the two aggregate samples. In the [example](calibration.txt) the cosine $-0.9999$ misses the contrast target despite an excellent one-tick flip. The cosine $-0.99999$ clears it. Equation (6) goes in only one direction.

[Calibration.lean](Calibration.lean) checks the mixture and variation inequalities, the weighted two-node step, the doubled-time norm bound and a finite parity averaging implication. [Compiler report](Calibration-log.txt). The support reduction, classification, spectral representation and statistical interpretation are written mathematics. Established ingredients are credited in [Context](Context.md). A disagreement can identify an operation that a calibration overlooked. It cannot, on its own, certify the microscopic generator or rule out alternative invasive models.
