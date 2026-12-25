[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R139/Reference/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can a finite source read a pair's sign and come back ready?

**Daniel John Murray · Bounded Observer R139 · Conditional quantum readout**

[Offline calculation](../../../../papers/signal-2026-12-25/Inside-R139/Reference/check.py) · [Checked numbers](../../../../papers/signal-2026-12-25/Inside-R139/Reference/check.txt)

A pair appears with either a plus or a minus sign relative to the empty mode. Counting pairs cannot distinguish the signs. Can the machine that paid for the pair read the sign, keep an answer, and recover its starting energy?

**It can, if the source participates coherently in both preparation and readout.** One source excitation can be used again on the next cycle. The answer changes if the receiver only gets an independently prepared signal and must return its separate phase reference exactly. The distinction is experimentally consequential even for one input.

## 1. Name the two preparations

Write $|0\rangle$ for empty modes and $|1\rangle$ for a specified normalized pair. The difference in energy is $\Delta>0$. One ladder step must match this **whole** difference and every other conserved charge. For opposite momenta the net momentum may be zero. If the alternatives already have identical total charges they can interfere within one sector without this ladder. A phase multiplying the whole state is unobservable.

The independent signal is $a|0\rangle+s b|1\rangle$, with $s=\pm1$, $a,b>0$, $a^2+b^2=1$. Known phases are included in the basis. Multiple inputs below have **independent equally likely signs**, each aligned to the same source convention. Repeating one unknown sign is a different task. For now use a pure independent reference $\sum_{n=0}^{D-1}x_n|n\rangle$ with $x_n\ge0$, $\sum x_n^2=1$, and zero amplitudes elsewhere. Its energy levels are $n\Delta$ up to a common offset.

Assume the quantum probability rule, arbitrary joint unitaries within total charge sectors, invariant readable labels, blank degenerate files and no additional phase resource. A common unknown time origin does not affect the label statistics. Independently randomizing the signal's phase destroys the comparison. The pure return tests below use the aligned description, including free evolution. Restoring a time-averaged histogram is weaker.

### A single independent pair

In total sector $n$ the off-diagonal term connects $|0,n\rangle$ and $|1,n-1\rangle$. If a discarded physical tag has branch overlap $\gamma$ and the independent reference has density matrix $\rho$, the best equal-prior success is

```math
P_1=\tfrac12+ab|\gamma|\sum_n|\rho_{n,n-1}|
\le\tfrac12+ab|\gamma|\cos\!\frac{\pi}{D+1}.
```

Indeed the difference of the two sector matrices has eigenvalues $\pm2ab|\gamma\rho_{n,n-1}|$. Projecting on their positive and negative eigenspaces attains the result. Positivity bounds each coherence by the geometric mean of the populations. The resulting quadratic form has $1/2$ on each adjacent off-diagonal. Its top eigenvector is proportional to $\sin[(n+1)\pi/(D+1)]$, by the sine addition identity. For amplitudes $4:1$ a balanced two-level reference gives $21/34$ without a tag. An orthogonal discarded source tag eliminates the advantage completely.

This finite-ladder obstruction is established background. See [Navascués and Popescu on energy-conserving measurements](https://arxiv.org/abs/1211.2101). Earlier programme calculations treated one sign, sequential degradation and repeated copies of *one* sign. We now ask how a **whole record of different signs** can survive.

## 2. The best collective record and the cost of returning the inputs

Use $k$ independent signs with no discarded tag. Set $M=2^k$. For a bit string $z$ let $j=|z|$ count pairs and $\chi_s(z)=\prod_i s_i^{z_i}$. In sector $t$ the joint amplitude of $|z,t-j\rangle$ is $\chi_s(z)y_{tz}$, where

$$
y_{tz}=a^{k-j}b^j x_{t-j},\qquad
w_t=\sum_z y_{tz}^2,\qquad
u_t=M^{-1/2}\sum_z y_{tz}.
$$

Two **simultaneously attainable** optima for the given amplitudes are

```math
\boxed{P=\sum_t u_t^2,\qquad F=\left(\sum_t\sqrt{w_t}\,u_t\right)^2.}
```

$P$ is the probability every label is correct. $F$ is the probability of correct labels **and** projecting the original signals and reference back onto their joint pure input. All energy-bearing resources are included in that projection. A zero-charge waste space is allowed. This overlap is a mathematical return criterion. Checking it directly might require further resources.

**Upper bound.** Dilate the readout to an isometry. For each $t$, collect the components with correct labels into a vector indexed by the true sign word, normalized by $1/\sqrt M$. For a single basis input $|z,t-j\rangle$, the squared norms over the orthogonal label projections sum to one. Multiplying its components by signs preserves that norm. The triangle inequality over $z$ bounds the collected vector's norm by $u_t$. Orthogonality of sectors gives $P$. Projecting the outputs back onto the actual input contracts each sector by at most $\sqrt{w_t}$. The triangle inequality across sectors then gives $F$.

**Construction.** Let $|\phi_{s,t}\rangle$ be the normalized input component in sector $t$. On occupied basis states implement

```math
|z,t-j\rangle\longmapsto
M^{-1/2}\sum_g \chi_g(z)\,|g\rangle_{\rm file}|\phi_{g,t}\rangle .
```

The images are orthonormal by summing products of the signs over $g$. Complete the map within each sector. On the correct file the output is $\sum_t u_t|\phi_{s,t}\rangle$. Thus both scores hold for every sign word. The same argument covers multiple pair numbers per packet if their signs are powers $s_i^{n_i}$ and their amplitudes are known. Group the orthogonal terms in each sector by their parity string $z_i=n_i\bmod 2$ and use the norm of each group as $y_{tz}$. The formulas for binary inputs below require the two-state restriction.

Since $u_t\le\sqrt{w_t}$ and $\sum w_t=1$, we have $P^2\le F\le P$. Conditional on all labels being right, this instrument returns the full pure input with projection probability $F/P$. Its coherent output has trace distance $\sqrt{1-F}$ from the ideal unchanged input with the correct file, by diagonalizing the difference of the two rank-one projectors. Ignoring degrees of freedom cannot increase this distinguishability. A correct record alone does not guarantee a reusable reference.

**The energy histogram returns exactly.** In each sector every output label has the same conditional basis probabilities $y_{tz}^2/w_t$. Summing over files restores $y_{tz}^2$, hence the full reference energy histogram, for every input word. The phase can still degrade. For one balanced sign and a balanced two-level reference the correct file has probability $3/4$ and leaves the normalized signal-reference state with amplitudes $(1,2,1)/\sqrt6$ across the three normalized input sectors. The wrong file has probability $1/4$ and leaves only the two end sectors. Tracing out signal and file leaves populations $(1/2,1/2)$ and off-diagonal magnitude $1/(2\sqrt2)$ instead of $1/2$. On the next independent sign that reference alone permits success at most $1/2+1/(4\sqrt2)\simeq0.67678$.

## 3. One reference can correlate a hundred errors

For this same instrument the probability that **any specified** $r$ positions are correct is

```math
P_r=\int_{-\pi}^{\pi}
\left|\sum_n x_n e^{in\theta}\right|^2
\left(\tfrac12+ab\cos\theta\right)^r\,\frac{d\theta}{2\pi}.
```

To see this, the amplitude for a given error pattern in sector $t$ is $1/\sqrt M$ times coefficient $t$ of $(\sum_n x_n z^n)\prod_i(a\pm b z)$, with minus at wrong positions. Squaring and summing over $t$ equals the integral of the squared modulus by Fourier orthogonality. Summing over either sign at an untested position cancels that factor. The formula is equivalent in distribution to drawing a single shared phase and then making independent errors conditional on it. It does not assert a hidden classical phase.

Each subset is optimal too. Averaging over the other inputs leaves an energy-diagonal ancilla, which can be conditioned on its energy without supplying any useful phase. Apply Section 2 to the remaining $r$ signs. In particular $P_k\ge P_1^k$ by convexity. Treating the individual file errors as independent can miss nearly the entire success probability.

For balanced inputs $a=b=1/\sqrt2$, convolution gives $P=x^\top A x$ with

```math
A_{ij}=4^{-k}\binom{2k}{k+i-j},\qquad 0\le i,j<D .
```

This follows by summing products of two shifted binomial coefficients. The best $P$ at fixed $D$ is the largest eigenvalue. A maximizing vector can be taken nonnegative by entrywise absolute values and symmetric by reflection and addition. Its mean ladder energy is $(D-1)\Delta/2$ above the bottom. For any positive trial vector the smallest and largest component ratios $`(Ax)_i/x_i`$ enclose the answer by taking a weighted average against a nonnegative maximizing eigenvector. The script computes these bounds with integers.

| Balanced signs | Levels | One position | Product of marginal probabilities | All correct | Also return the inputs |
|---:|---:|---:|---:|---:|---:|
| 100 | 1 | 0.50000 | $2^{-100}$ | 0.05635 | 0.05315 |
| 100 | 9 | 0.95273 | 0.00789 | 0.45029 | 0.42583 |
| 100 | 33 | 0.99536 | 0.62816 | 0.86537 | 0.84975 |

The reference in each row optimizes the entire record. The return entry uses that same preparation. It need not maximize $F$ over other preparations. This is one collective read with all inputs available, not a prediction for a serial meter that must release each packet immediately.

**Fixed width, growing record.** Every entry of $A$ is at most $4^{-k}\binom{2k}k$ and the ratio of each fixed offset to that central entry tends to one. Cauchy–Schwarz gives $\left(\sum x_n\right)^2\le D$ and uniform amplitudes attain that limit. Thus the best $P$ is asymptotic to $D/\sqrt{\pi k}$ by Stirling's formula. Even perfect collective control cannot keep the entire record reliable at fixed width.

For fixed amplitudes the conditional full return $F/P$ tends to $2\sqrt2/3$. To see this, write $p_j=2^{-k}\binom kj$ and $X=\sum_n x_n$. In a central window $|t-k/2|\le L\sqrt k$ all fixed translates $p_{t-n}/p_t$ tend uniformly to one by taking ratios of factorials. Hence $u_t\sim Xp_t$ and $w_t\sim p_t$ there. Stirling's formula and the Gaussian integral give $\sum_t p_t^{3/2}\sim 2^{3/4}/(\sqrt3(\pi k)^{1/4})$. The discarded tails of $\sum_t u_t\sqrt{w_t}$ are $O_D(k^{-1/4}/L)$ by Cauchy–Schwarz, $P=O_D(k^{-1/2})$ and the binomial variance $k/4$ with bounded shifts. The same bound applies to the Gaussian approximation step for $\sum p_t^{3/2}$. Taking $L$ large gives the stated ratio using $P\sim X^2/\sqrt{\pi k}$. This high conditional return occurs on increasingly rare successes.

## 4. What exact reuse removes

Suppose the independent reference must return to its **original pure state** even just on average over hidden signs and outcomes. For the binary input with both amplitudes nonzero, averaging over signs gives a diagonal mixture with every string $z$ present. Purity implies every basis input returns the same reference as a product with the rest of the apparatus. In a conserving dilation, condition on any stationary ancillary input energy. The remaining output for $z$ can have only the input energy $|z|\Delta$ plus that ancillary energy. Otherwise the lowest or highest occupied reference level in the returned product would exceed the original total support at one end.

An invariant file can therefore interfere only strings with equal pair count. The sharp answer is precisely the $D=1$ formula, attained by ignoring the reference. Each individual independent sign is a fair guess. For 100 balanced signs the best probability of the whole record is still 0.05635 because relative signs remain available. This exact statement uses purity and a bounded ladder. For general conservation and degradation results see [Bartlett and colleagues](https://arxiv.org/abs/quant-ph/0602069) and [Marvian and Spekkens](https://arxiv.org/abs/1812.08766).

## 5. Change the physical preparation and reuse becomes possible

Start with empty modes and a **source at definite level $N$**. Prepare a joint state inside that single total charge. Let the physical sign operation multiply the occupied components by $\chi_s(z)$. The resulting state is

$$
\sum_{|z|\le N} c_z\chi_s(z)|z,N-|z|\rangle,\qquad
c_z\ge0,\quad \sum_z c_z^2=1 .
$$

This is a relative phase between source and signals. Access to the source during readout is essential. The sharp all-correct probability is $(\sum c_z)^2/2^k$ by the one-sector proof. It is attained while resetting every mode to empty and the source **exactly to $N$ on every outcome**. Replace $|\phi_{g,t}\rangle$ in the isometry by the common initial blank with source $N$. All distinctions now reside in the file. This consumes the signal, unlike the full input projection in Section 2.

If the encoding weights are freely designable, uniform weights on the accessible strings give the sharp maximum

$$
P_{\rm source}=2^{-k}\sum_{j=0}^{\min(N,k)}\binom kj .
$$

For 100 simultaneous signs, $N=50$ gives 0.53979 and $N=60$ gives 0.98240. Perfect recovery requires $N\ge k$. These numbers assume a designed joint encoding, not independent weak emissions.

**One excitation can suffice for serial readout.** Prepare $(|0,1\rangle+|1,0\rangle)/\sqrt2$, let the unknown operation imprint $s$ on the second branch, and coherently map the two orthogonal alternatives to $|0,1\rangle$ with separate file values. Repeat with a fresh blank file after the source returns. For unequal amplitudes the same decoder succeeds with $(a+b)^2/2$ and still resets the source. If the same unknown sign also changed the analyser convention it could cancel. The analyser must be calibrated independently of the unknown operation.

This is an allowed finite unitary construction. The actual wave dynamics would still have to produce the controlled amplitudes, keep both branches accessible, implement the sector gates and provide timing, storage and a stable phase convention. Conservation permits the protocol. It does not supply that hardware or erase used files.

Run **python check.py** with Python 3. The script checks exact subset probabilities, integer spectral bounds and fixed-charge decoders. Return overlaps are rounded. Related minimum-error methods include [Eldar and Forney on geometrically uniform quantum states](https://arxiv.org/abs/quant-ph/0005132). All examples are synthetic.
