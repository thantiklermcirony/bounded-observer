# An exact delay experiment on 64 sites

**R580 · A falsifiable prediction for a finite quantum walk**  
[Underlying test](Delay.md) · [Exact arithmetic](eighth.py) · [Certificate output](eighth.txt) · [Attaining event](attain.py) · [Direct replay](attain.txt) · [Additional numerical tests](pulse.py) · [Output](pulse.txt) · [Lean probability steps](Witness.lean) · [Log](Witness-log.txt)

An instrument can keep a message in the right place when used immediately. How often can it keep doing so when the instant of use is unknown? The test does not require access to what the instrument stores. All counts below are model predictions or simulation checks.

## 1. Experiment and result

Use an eight-by-eight periodic grid, with two internal levels at each site. The phase labels are multiples of $2\pi/8$. Choose the receiver and sender ticks

$$
 W(k)=e^{ik_1 Z}e^{ik_2 X},\qquad S(k)=W(2k),
$$

respectively. These are two conditional shifts per tick. In the long-wavelength comparison their squared directional splittings differ by a factor of four. A hit means landing within one generator step in each coordinate of the initial site, including wraparound and the initial site itself. The target contains nine sites.

1. Choose a uniformly random starting site and one of the two internal basis states, also uniformly. Choose a delay independently with the distribution below. The box receives only the propagated state. Keep the schedule, clock metadata and classical inputs unavailable to the box.
2. Apply $S^j$, then the conversion. Declare acceptance before the final readout. Include every attempt in the log. On an accepted output apply $W^{-j}$ and read the site. A missing position on an accepted attempt cannot count as a hit.
3. Prespecify one of the following designs. Count hits among the first stated number of accepted trials. Do not select a later streak or stop at an unplanned subset.

| Assumption on the conversion | Delay distribution | Upper hit probability given acceptance | Probability of the stated all-hit result |
|---|---|---:|---:|
| Initially confined to the nine-site box | 1, 2, 3, 4 equally likely | **43/128 = 33.59375%**, sharp | Five of five at most 0.004279 |
| No spatial restriction | 0 with probability 1/2, each of 1–4 with probability 1/8 | At most **78.981%** | Twenty of twenty at most 0.008920 |

Use one design or adjust for multiple testing. If too few trials are accepted report inconclusive. These probabilities apply under the specified unequal walks and an arbitrary completely positive trace-nonincreasing acceptance map that is the same across current settings conditional on the past. The map may change between attempts when these conditions continue to hold. The input averaged over the starting labels is the same maximally mixed state for every delay. Thus the success probability of the box cannot depend on the delay under this design. A side channel carrying the setting, different preparations, inaccurate inverses or missed failed trials can invalidate the interpretation. The equal-walk identity control scores 100% for both designs. A rejection questions the whole model. It does not demonstrate a universal speed in nature.

## 2. What is calculated

Use the Hilbert–Schmidt space of conversion matrices. Write $P$ for orthogonal projection onto matrices with allowed displacement. Let $T K=W^\dagger K S$ and $P_j=T^{-j}P T^j$. For Kraus matrices $K_\alpha$ and input dimension $n=128$, the acceptance probability is $`s=\sum_\alpha\|K_\alpha\|_F^2/n`$. The hit probability **including acceptance** at delay $j$ is

$$
 \frac1n\sum_\alpha \langle K_\alpha,P_j K_\alpha\rangle.
$$

This is a sum of squared matrix entries from the actual preparation and measurement. No Kraus label is observed. Let $Q=(P_1+P_2+P_3+P_4)/4$. The exact matrix inequality for this pair of walks is

$$
 P Q P\le (43/128)P.
$$

For a strictly local accepted event $P K_\alpha=K_\alpha$. The first result follows by summing and dividing by $s$ if positive. Equality is possible. Use an eigenvector of the compressed operator at its largest eigenvalue as a single Kraus matrix and rescale it to operator norm one. This makes a trace-nonincreasing map, with an ordinary failure outcome completing the measurement. The optimum allows input-dependent success probabilities. It is not asserted optimal for deterministic converters.

The [independent reconstruction](attain.py) converts a maximizing matrix back to the position basis. Its average acceptance was 0.68 in this reconstruction, and the conditional hit rates for delays 1–4 were approximately 94.12%, 18.38%, 15.07%, 6.80%. Uniformly averaging those rates gives 33.59375%. The unevenness is why a preferred delay chosen after looking cannot use this bound.

## 3. Dropping the assumption of initial locality

Since $0\le Q\le I$, the bound gives $`\|P\sqrt Q\|\le c=\sqrt{43/128}`$. The map $v\mapsto(Pv,\sqrt Qv)$ has squared operator norm $`\|P+Q\|`$. Compute the norm instead using its product with its adjoint on the doubled space. For vectors of lengths $x,y$ the quadratic form is bounded by

$$
 x^2+y^2+2cxy\le(1+c)(x^2+y^2).
$$

Consequently $(P+Q)/2\le(1+c)I/2$. This gives the second design for **any** spatial range. The bound may be loose. It never conditions on the observed zero-delay performance.

For each possible earlier history, one step has joint hit-and-accepted probability at most $p$ times acceptance probability. Sum over each possible sequence of rejections before the next acceptance. The chance of reaching another hit before an accepted miss is at most $p$, including any chance of never reaching the next acceptance. Iterate to bound an all-hit prefix by $p^n$. [Witness.lean](Witness.lean) checks the scalar inequality, conservative rounding and two finite probability products. It does not formalize the matrix computation.

## 4. Integer certificate of the sharp bound

In the Fourier description of [Delay](Delay.md), each of the 64 momentum shifts $u$ has a displacement-supported subspace of dimension $9\cdot4=36$. On it define $B_j=P T^j P$ in that shift. Prove separately for each shift that

$$
 (43/32)I-\sum_{j=1}^4 B_j^\dagger B_j\succeq0.
$$

Here are all details needed to reproduce [the exact arithmetic](eighth.py).

* Expand $W^j$ and $S^j$ in translations, with coefficient matrices $W_x,S_y$ divided by $2^j$. At one step the numerator at $(a,b)$ is $(I+aZ)(I+bX)/2$ for $a,b=\pm1$ and twice those displacements for the fast walk. Thus every numerator is an integer. Use periodic convolution for later steps.
* An input displacement $r$ contributes to $r+y-x$ modulo eight. Retain the term only if that output is in the nine-site box. In row-major vectorization the numerator of the block is $W_x^T\otimes S_y^T$ times $\omega^{-u\cdot x}$ for $\omega=e^{2\pi i/8}$. Here $u$ is the pair of shift **indices**. The denominator is $4^j$.
* Replace $\omega$ by the four-by-four signed cyclic permutation representing multiplication by $z$ on $1,z,z^2,z^3$ with $z^4=-1$. It is orthogonal. After complex diagonalization the resulting real representation splits into the four odd powers of $\omega$. In particular it includes the desired representation. Form the real symmetric matrix for the inequality multiplied by $256^2$. Its identity coefficient is 88,064. The compressed integer blocks are bounded in absolute value by 256, checked directly. Even the crude product bound $4\cdot144\cdot256^2\cdot16^3$ fits signed 64-bit storage. The pre-compression convolutions and coefficient sums are smaller as well.
* Split only along zero couplings. Check each block by exact integer elimination. A positive pivot permits a Schur complement, multiplying through by positive previous pivots and checking each division. A zero pivot is allowed only on an identically zero remaining row. The result gives 48 positive definite cases and 16 singular cases. A singular odd-power copy at offset $u$ is the original representation at another offset $ju$ for an odd integer $j$ modulo eight. Thus a zero mode is attained on the actual grid.

The integer certificate is separate from floating-point eigenvalue checks. It establishes the sharp uniform ratio for trace-nonincreasing maps in this model, without assuming an instrument made of any fixed number of hidden levels.

## 5. More general finite-error tests

For arbitrary specified walks and a declared support, replace four by a horizon $H$ and form the average **loss** matrix $G=I-\sum_{j=1}^H B_j^\dagger B_j/H$ on the supported subspace of each shift. Its smallest eigenvalue, minimized over shifts, bounds the conditional probability of a miss from below. If $G$ has a kernel there can still be a bound for a chosen input. In the Fourier basis normalized by $1/\sqrt{|G_{\rm sites}|}$, let $R_0$ sum the four-component coefficient vectors over displacements. It evaluates the incident zero mode times $\sqrt{|G_{\rm sites}|}$. If $R_0$ vanishes on the kernel, let $c_0$ be the largest squared norm of $R_0 G^{-1/2}$ on the positive eigenspaces across all shifts. Then the average unconditioned miss probability is at least $s_0/c_0$, where $s_0$ is the acceptance probability for the maximally mixed two-state signal at zero momentum. This is a quadratic-form inequality, summed over all Kraus matrices and shifts.

For comparison with coherent process measurements, write $J=\sum_\alpha |K_\alpha\rangle\langle K_\alpha|$ in the same vectorization, and $`\Delta=\|TJT^\dagger-J\|_1/n`$. If $PJP=J$, the probability of leakage at delay $j$ is at most $j\Delta/2$. The two positive matrices have equal trace, and the trace distance telescopes. Thus twice any lower bound on mean unconditioned leakage divided by $(H+1)/2$ gives a lower bound on $\Delta$. This is an optional channel comparison. The position protocol needs neither an auxiliary entangled input nor tomography.

[The numerical script](pulse.py) uses axes $X,Y$ in place of $Z,X$, a fixed unitary rotation of the internal bases. It checks additional sizes and the [opposite orientation example](Delay.md). Its [rounded eigenvalue results](pulse.txt) are numerical controls. Only the stated eight-by-eight certificate above is exact.
