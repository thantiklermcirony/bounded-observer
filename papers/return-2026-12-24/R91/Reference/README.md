# The cost of reading both energy and phase

[R91 overview](../README.md) · [R90 preparation model](../../R90/Orbit/README.md) · [Arithmetic checks](check.py) · [Replay output](results.txt)

**The way a clock and its reference are prepared determines whether a perfect memory can pass this test.** In dimension 17, a reference prepared independently on 17 energy levels forces at least **16.17%** wrong answers even with noiseless storage and optimal readout. The same number of complementary levels, prepared jointly with the clock at fixed total energy, allows zero errors.

Here are the sharp thresholds for an **average error of 0.001** on two equally likely bases. Different rows allow different preparations. Energy is in units of the clock spacing.

| Preparation constraint | What is needed |
| --- | --- |
| Independent reference with adjustable coherent amplitudes | Exactly 337 available levels at minimum, with minimum span 336 |
| Variance of an independent reference, no span cap | Infimum between 2992.807733 and 2992.807742 |
| Reference made of independent unit-gap two-level systems | Exactly 11,972 systems at minimum |
| Joint preparation at one fixed total energy | 17 complementary levels suffice even at zero error |

If the demand is at most 0.001 error **on the phase basis alone**, the independent level threshold becomes **479**. The phase error is twice the two-basis average when the energy labels are read perfectly. All figures describe single-use probabilities under explicit control assumptions. No experimental data were taken.

## 1. What the detector gets

Take a clock with distinct energies $k=0,\ldots,d-1$ and the two orthonormal bases

$$
Z_k=|k\rangle,\qquad X_j=\frac1{\sqrt d}\sum_{k=0}^{d-1}\zeta^{jk}|k\rangle,\qquad
\zeta=e^{2\pi i/d}.
$$

Each of the $2d$ challenges is equally likely. The basis may be told to the decoder after handoff. It gets no label, source record, second copy or other timing aid. The source prepares the stated states. Any intermediate memory is the same for every challenge. We calculate the limit from the reference alone, so storage can be ideal. A decoder must give a single label on each trial. A missing result is wrong and cannot help. One fixed POVM is allowed for each basis. The energy and phase measurements occur on different trials.

The independent model supplies the product of the clock and a fresh setting-independent reference, then removes access to their common time origin. Equivalently, all readout effects commute with the sum of their bare Hamiltonians. The coded phase is relative. A common evolution of both parts is invisible. All operations within a degenerate energy sector are allowed. This assumption includes the ability to implement the stated POVMs with degenerate record registers. It puts no cost on designing those operations.

For a pure reference let $x_m=\sqrt{p_m}$ be the norm of its component at energy $m$, extended by zero. Its known phases and any degeneracy can be included in the definitions of the sector basis vectors. Thus $\sum_m x_m^2=1$. An inaccessible purification of a mixed reference can be granted to the detector at zero extra energy. This can only improve its performance and leaves $p_m$ unchanged. The pure-state upper bounds on success therefore apply to mixed preparations too. A diagonal mixture need not attain them.

## 2. Exact optimum for a specified reference

Write $N$ for total energy. The subnormalized phase input in sector $N$ is

$$
v_{N,j}=\frac1{\sqrt d}\sum_{k=0}^{d-1}x_{N-k}\zeta^{jk}|N,k\rangle.
$$

Only terms present in the sector are used. The sector vectors for different $k$ are orthogonal. The energy challenge is solved by reading $k$ directly.

For phase decoding, average the measurement over simultaneous cyclic shifts of the challenge and answer. This preserves its mean success because the label prior is uniform. Within each sector the averaged effects have the form $U^j E_0 U^{-j}$ where $U|N,k\rangle=\zeta^k|N,k\rangle$. Summing over $j$ forces every diagonal entry of $E_0$ to equal $1/d$ on the occupied coordinates. Positivity bounds every off-diagonal modulus by $1/d$. Setting **every** entry equal to $1/d$ attains the bound for $v_{N,0}$ and its translates. The effects sum to identity even if some coordinates are missing. Complete them arbitrarily on unused subspaces.

Consequently the exact pure-reference success and the minimum two-basis error are

$$
P_X=\frac1{d^2}\sum_N\left(\sum_{k=0}^{d-1}x_{N-k}\right)^2,\qquad
\delta=\frac{1-P_X}{2}.
$$

The maximizing decoder has the same success on every phase label. For arbitrary storage noise acting only after the common time average, composing the noise with a measurement cannot improve this optimal success.

### What this says about quantum memory

In this particular channel $P_X$ is also the **best recovered Bell fidelity**. The time average has Kraus operators $V_N|k\rangle=x_{N-k}|N,k\rangle$. Feed one half of a maximally entangled pair through this channel and a decoder with Kraus operators $R_a$ into a degenerate logical register. The overlap probability with the original Bell state is

$$
\frac1{d^2}\sum_{N,a}|\mathrm{tr}(R_aV_N)|^2 .
$$

For fixed $N,k$ the vector with entries $\langle k|R_a|N,k\rangle$ has norm at most one by trace preservation. The triangle inequality therefore bounds the displayed probability by $P_X$. A decoder that reads $N$, maps each $|N,k\rangle$ coherently to $|k\rangle$ and discards the sector flag attains the bound. It can leave energy $N$ in the discarded system. Thus the best Bell infidelity here is exactly $2\delta$. This equality uses the explicit pure-reference channel. It is no general inference about arbitrary untrusted memories.

## 3. Counting levels and energy span

For consecutive energies $0,\ldots,L-1$, expand the square to obtain a real symmetric Toeplitz matrix,

```math
P_X=x^\top T_Lx,\qquad (T_L)_{ij}=\frac{(d-|i-j|)_+}{d^2}.
```

Hence the optimum is the largest eigenvalue $\lambda_L$. Replacing any trial vector by its entrywise absolute value cannot lower its score. A maximizing nonnegative eigenvector is strictly positive for $d\ge2$ because a zero would force its neighbors to vanish. It is unique up to normalization, since subtracting the largest possible multiple of another positive eigenvector would otherwise give a nonzero nonnegative eigenvector with a zero. Reversal symmetry then makes the normalized optimizer symmetric. Its squared components specify the preparation. Extending the ladder strictly improves the optimum, since padding an old optimizer with a zero cannot maximize on the longer ladder.

**Gaps cannot improve this full-label test.** Two reference energies interfere only if their difference is an integer number of clock steps. Partition them by fractional part, order each class, and compress its gaps to one step. Every old nonzero kernel entry can only increase. Concatenating the compressed classes adds nonnegative contributions. Thus $\lambda_L$ also optimizes over at most $L$ arbitrary distinct energies. With a cap $S$ on span, each class has at most $\lfloor S\rfloor+1$ energies, and their scores add as a weighted average. The best such score is again that of one consecutive ladder.

### Finite certificates

For any strictly positive integer vector $w$ the true $\lambda_L$ lies between the smallest and largest ratios $`(T_Lw)_i/w_i`$. Indeed multiplying by a positive top eigenvector exhibits $\lambda_L$ as a weighted average of those ratios. The replay first searches numerically for a trial vector, then uses integer sliding sums and rational comparisons to certify both sides independently of convergence.

| Two-basis target | Smallest $L$ | Best error at $L-1$, rounded | Best error at $L$, rounded |
| ---: | ---: | ---: | ---: |
| 0.10 | 26 | 0.1000022165 | 0.0947394928 |
| 0.05 | 40 | 0.0517024758 | 0.0496604759 |
| 0.01 | 101 | 0.0101166679 | 0.0099330281 |
| 0.005 | 146 | 0.0050554688 | 0.0049901903 |
| 0.001 | 337 | 0.0010015403 | 0.0009957431 |
| 0.0005 | 479 | 0.0005017616 | 0.0004997029 |
| 0.0001 | 1,081 | 0.0001000912 | 0.0000999074 |
| 0.00001 | 3,434 | 0.0000100040 | 0.0000099982 |

### Large ladders

Define $u_t=\sum_i x_i x_{i+t}$ with zero extension. Then

$$
\delta=\sum_{t=1}^{d-1}\frac{d-t}{d^2}(1-u_t).
$$

For each $t$, split the coordinates into chains separated by $t$. The longest chain has $\lceil L/t\rceil$ entries. On a chain of length $s$, the symmetric nearest-neighbor matrix with weights $1/2$ has top eigenvalue $\cos(\pi/(s+1))$ by substituting the positive sine vector. This bounds $u_t$ above. For a simultaneous construction choose $x_i=\sqrt{2/(L+1)}\sin(\pi(i+1)/(L+1))$. Telescoping the difference between $x$ and its $t$-step translate in squared norm gives $1-u_t\le t^2(1-u_1)$, with $u_1=\cos(\pi/(L+1))$. Thus

```math
\sum_{t=1}^{d-1}\frac{d-t}{d^2}\left[1-\cos\frac{\pi}{\lceil L/t\rceil+1}\right]
\le\delta_L^*
\le\frac{d^2-1}{12}\left[1-\cos\frac{\pi}{L+1}\right].
```

At fixed $d$ this squeezes the optimum to $`\delta_L^*\sim\pi^2(d^2-1)/(24L^2)`$, or $12\pi^2/L^2$ at $d=17$. A flat probability law over consecutive levels gives only $(d^2-1)/(6dL)$ for $L\ge d-1$. It needs 2,824 levels to reach 0.001 at $d=17$. Choosing the amplitudes matters.

## 4. What changes in a joint preparation

Use the [R90 encoding](../../R90/Orbit/README.md) $|k\rangle\mapsto|k,d-1-k\rangle$. All outputs lie at one total energy. The $Z$ and $X$ bases remain exactly orthonormal in that sector, so each admits a perfect invariant measurement. This uses $d$ complementary energies, necessary for this fixed-total-energy encoding of all distinct clock labels. A detector accessing only one member of a phase preparation sees a state independent of $j$. Both members must be delivered.

The source has changed. The isometry specifies a jointly prepared family. It does not implement a free time-invariant transfer of an arbitrary unknown external clock state, and waiting under the bare Hamiltonian does not generate these relative phases. The [private challenge](../Inside/README.md) discusses the corresponding access and timing assumptions. An extra wire carrying the answer or an uncounted phase standard would invalidate the comparison.

## 5. A sharp variance budget for the 17-state test

Variance and span measure different resources. A very long ladder can have almost all of its amplitude near the center. Here is a certificate that brackets the least variance needed at 0.001 to within $0.000009$ in squared clock steps.

Let $\mu$ and $V$ be the mean and variance of the reference energy. For each class $a$ of energies equal modulo one step, form

$$
\psi_a(\phi)=\sum_{m\in a}x_m e^{i(m-\mu)\phi}.
$$

Write $\int$ for the average over $[-\pi,\pi]$ and sum squared norms over the classes. The functions $|\psi_a|^2$ are periodic, even when $\psi_a$ is not. Orthogonality of the exponentials in each class and the score formula give

```math
\int\|\psi\|^2=1,\quad
V=\int\|\psi'\|^2,\quad
\delta=\int A(\phi)\|\psi\|^2,\quad
A(\phi)=\frac12\left[1-\left(\frac{\sin(17\phi/2)}{17\sin(\phi/2)}\right)^2\right].
```

The value at zero is continuous. Here $\delta$ is the optimal pure-reference error for those probabilities, so any measured error at most $\epsilon$ also requires $\delta\le\epsilon$.

**Lower certificate.** For a real periodic differentiable function $f$ and $t>0$, expand the nonnegative integral $`\int\|\psi'+tf\psi\|^2`$ and integrate by parts. This proves

```math
V\ge\int(tf'-t^2 f^2)\|\psi\|^2 .
```

It suffices to exhibit a number $b>0$ with $tf'-t^2 f^2+bA\ge t$ pointwise. Then $V\ge t-b\epsilon$. The following rational choice works. Set $u=\sin^2(\phi/2)$ and

```math
t=5992.8,\quad P(u)=(1-u)^{18}(1-0.52422u+28.1u^2),\quad
f(\phi)=\sin\phi\,P(u),\quad
b=\frac{4t^2+(2-3P'(0))t}{48}.
```

The inequality is an exact polynomial calculation since

$$
f'=(1-2u)P+2u(1-u)P',\quad f^2=4u(1-u)P^2,
$$

$$
A=\frac{1-C(u)^2}2,\qquad C(u)=\frac1{17}\sum_{j=0}^8(-1)^j
\binom{17}{2j+1}u^j(1-u)^{8-j}.
$$

The last expression follows by expanding the sine of a multiple angle. For $Q=tf'-t^2f^2+bA-t$ the degree-42 Bernstein coefficients are zero at indices 0 and 1 and strictly positive elsewhere. To check, express $Q=\sum_j q_j u^j$. The coefficient at index $k$ is $\sum_{j\le k}q_j\binom kj/\binom{42}j$. Each Bernstein basis polynomial $\binom{42}ku^k(1-u)^{42-k}$ is nonnegative throughout the interval. The replay verifies every sign rationally. This gives

$$
V\ge t-b/1000=2992.807733399 .
$$

**Upper certificate.** Search on 1,051 consecutive levels indexed about zero for an amplitude vector making $V+b'\delta$ small, using $b'=3000004.769$. The matrix is the diagonal matrix of squared energies plus $b'(I-T_L)/2$. The search uses shifted inverse iteration. Its numerical eigenvalue is never used as evidence. For the resulting symmetric integer vector $w$, check directly

$$
V=\frac{\sum_i (i-525)^2 w_i^2}{\sum_iw_i^2}<2992.807742,\qquad
\delta=\frac12\left(1-\frac{w^\top T_Lw}{\sum_iw_i^2}\right)<0.001 .
$$

These are rational comparisons. This witness need not minimize span.

### Why the constant has this size

For this same 17-state task, write $`V_*(\epsilon)`$ for the infimum variance at error at most $\epsilon$ over independent finite references. The sharp first two terms are

```math
V_*(\epsilon)=\frac3\epsilon-\frac{115}{16}+O(\epsilon).
```

For the lower bound use the preceding inequality with $t=6/\epsilon$ and $P_t(u)=(1-u)^{18}(1-(1/2+200/t)u)$. Use the same formula for $b$. The polynomial $Q$ now has degree at most 40, vanishing constant and linear coefficients, and coefficient $299t-4000$ at $u^2$. The limiting polynomial $Q/t^2\to A/12-4u(1-u)P_\infty^2$ has strictly positive degree-40 Bernstein coefficients at all indices $3,\ldots,40$ as checked rationally. Since there are finitely many, those coefficients remain positive for sufficiently large $t$. The index-2 coefficient is positive from $299t-4000$. Substituting $t$ into $t-b\epsilon$ proves the lower expansion.

For the matching upper construction take amplitudes proportional to $\exp(-i^2/(4v))$ on integer sites $i$ with $|i|\le\lceil v\rceil$, where $v\to\infty$. Completing the square gives $u_t=\exp(-t^2/(8v))+O(e^{-cv})$ for each fixed integer translation $t$, and the variance is $v+O(e^{-cv})$ for some $c>0$. To see the lattice error, the periodized Gaussian $\sum_{i\in\mathbb Z}e^{-(i+x)^2/(2v)}$ has Fourier coefficients $`\sqrt{2\pi v}\,e^{-2\pi^2v k^2}`$ by integrating each term over one period and combining intervals. The nonconstant coefficients and their $v$ derivatives are exponentially small relative to the constant. Differentiation also gives the second moment. Truncating at $\lceil v\rceil$ preserves exponential accuracy by the Gaussian tail bound, including for the fixed translates.

Inserting the autocorrelations into Section 3 yields $\delta=3/v-345/(16v^2)+O(v^{-3})$. Taking $v=3/\epsilon-115/16+C\epsilon$ with a sufficiently large fixed $C$ proves the upper expansion.

## 6. Independent two-level systems

Restrict the reference to $m$ independent systems with unit energy gap, allowing unequal occupation probabilities. Then $V\le m/4$. Already the preceding variance certificate forces $m\ge11972$ at 0.001.

A direct bound gives a second check and handles other tolerances. For $s>0$, apply Cauchy–Schwarz to the overlap of the energy law with its translate, inserting opposite exponential weights,

```math
u_t\le e^{-st/2}\sqrt{\mathbb E e^{sM}\,\mathbb E e^{-sM}}
\le e^{-st/2}\cosh^m(s/2)\le e^{-st/2+ms^2/8}.
```

Here $M$ is the reference energy. Each Bernoulli probability $p$ contributes $1+4p(1-p)\sinh^2(s/2)$ to the product of moment generating functions. The final inequality follows by integrating $\tanh y\le y$ for positive $y$. Choose $s=2t/m$ separately for each shift. Thus

$$
\delta\ge\sum_{t=1}^{16}\frac{17-t}{17^2}\big[1-e^{-t^2/(2m)}\big].
$$

The lower bound decreases with $m$. For achievability take all independent equal-amplitude superpositions, so $x_i=\sqrt{2^{-m}\binom mi}$. Round each amplitude down to a multiple of $10^{-40}$ using integer square roots. Because $T_L$ has nonnegative entries, the unnormalized rounded vector gives a rigorous lower bound on the true success. In the converse the even Taylor polynomial of degree 22 bounds $e^{-x}$ above for $x\ge0$ by the sign of its remainder.

| Target | Minimum $m$ | Error lower bound at $m-1$ | Error upper bound at $m$ |
| ---: | ---: | ---: | ---: |
| 0.01 | 1,172 | 0.010001454299 | 0.009993264612 |
| 0.001 | 11,972 | 0.001000020206 | 0.000999937015 |

This counts independent constituents with specified gaps. Correlating them, changing their gaps or directly preparing a ladder distribution changes that resource count.

## 7. A binary return test needs fewer levels

Consider a different question using only the phase preparations. Half the trials are $X_0$ and half are uniform over $X_1,\ldots,X_{d-1}$. The detector answers yes or no and must say yes with certainty on $X_0$. Charge the mean wrong-answer probability under these priors. This binary cost is separate from the score in Sections 1–6. It also differs from [R90's continuous return curve](../../R90/Precision/README.md), which used binomial clock weights.

The optimal yes effect projects onto the launch vector in each occupied sector. Indeed a positive contraction giving probability one there must fix that vector and dominate its projector. Define $`I_N=\{i:0\le i<L,\ 0\le N-i<d\}`$, $q_N=\sum_{i\in I_N}p_i$, $s_N=\sum_{i\in I_N}p_i^2$. A phase input $j$ contributes $|\sum_k p_{N-k}\zeta^{jk}|^2/(d q_N)$ to the yes probability. Summing over the $d$ labels by Fourier orthogonality and subtracting the one certain yes gives the optimal binary error

$$
B(p)=\frac{F(p)-1}{2(d-1)},\qquad
F(p)=\sum_{N:q_N>0}s_N/q_N .
$$

The function $F$ is convex and positively homogeneous because each summand is a squared Euclidean norm divided by a positive linear function, extended by zero at an empty sector. For any strictly positive trial law its derivative at $i$ is

$$
g_i=\sum_{N:i\in I_N}\frac{2p_iq_N-s_N}{q_N^2}.
$$

A supporting tangent and homogeneity imply $\min_i g_i\le\min_{p'}F(p')\le\sum_i p_i g_i$. The replay uses Newton steps only to find candidate weights, then bounds all derivatives by outward rational rounding. Below, $L$ counts consecutive available levels. The full-label proof about compressing arbitrary gaps does not enter this binary calculation.

| Binary target | Smallest $L$ | Best error at $L-1$, rounded | Best error at $L$, rounded |
| ---: | ---: | ---: | ---: |
| 0.01 | 38 | 0.0100395254 | 0.0096668322 |
| 0.001 | 154 | 0.0010054778 | 0.0009938220 |
| 0.0001 | 526 | 0.0001000530 | 0.0000996861 |

A detector that answers the binary question accurately can still fail the full label test. At the same nominal tolerance of 0.001, the binary budget is 154 levels, the two-basis budget is 337, and the phase-only full label budget is 479.

### The large-ladder cost of this binary question

For $d=17$ its optimal error is asymptotic to $3\pi^2/L^2$, one quarter of the leading two-basis cost. Here is a proof with the same exact-launch requirement. Take $K$ uniform on the clock energies, $M$ independent with law $p$, $T=K-8$, $\sigma^2=\mathbb E T^2=24$, $n=M+T$, and $r_N$ the conditional distribution of $K$ at $N=n+8$. Write $u$ for the uniform distribution. Then

```math
F-1=d\,\mathbb E\|r_N-u\|^2
\ \ge\ \frac{\mathbb E[\mathbb E[T\mid n]^2]}{\sigma^2}
```

by Cauchy–Schwarz. To bound the numerator, fix $\eta>0$ and take $a=\pi/((1+2\eta)L)$ and $g(x)=-2\sigma^2 a\cot(a(x+\eta L))$. For sufficiently large $L$, all possible $n$ are away from the poles by a distance of order $L$. Thus $g$ and its first two derivatives are uniformly of orders $L^{-1},L^{-2},L^{-3}$, respectively, at fixed $\eta$. Completing the square gives a lower bound $\mathbb E[2Tg(n)-g(n)^2]$. Conditional on $M=m$, Taylor expansion makes this

$$
2\sigma^2g'(m)-g(m)^2+O_\eta(L^{-3})
=4\sigma^4 a^2+O_\eta(L^{-3}).
$$

Take $L\to\infty$ and then $\eta\downarrow0$ for the lower coefficient.

For achievability set $\beta=\pi/(L+1)$ and $p_i=P(i)=2\sin^2(\beta(i+1))/(L+1)$ on the ladder. In $8\le n\le L-9$, put $x=\beta(n+1)$. The formula $`F-1=\sum_N q_N\|r_N-u\|^2`$ has summands

$$
\frac{\sum_{t=-8}^{8}(P(n-t)-q_N/d)^2}{q_N}
=\sigma^2\frac{P'(n)^2}{P(n)}
+O\left(\frac{\beta^3}{L\sin x}+\frac{\beta^4}{L\sin^2x}\right).
$$

Indeed $P(n-t)=P(n)-tP'(n)+O(\beta^2/L)$, $P'(n)=O(\beta\sin x/L)$, $q_N=dP(n)+O(\beta^2/L)$ and $q_N\ge P(n)$. The errors sum to $O(\beta^3\log L)$ by the linear lower bounds on sine from either endpoint. The omitted edge sectors carry only $O(\beta^3)$ total mass. Finally $P'(n)^2/P(n)=8\beta^2\cos^2 x/(L+1)$ sums to $4\beta^2+O(\beta^3)$ in the interior. This matches the lower coefficient after division by $2(d-1)$.

## Replay

Run `python -B check.py` using standard Python. The [recorded output](results.txt) gives outward intervals on both sides of each discrete threshold. Trial vectors come from numerical searches. The proof checks use integers and rational arithmetic. The analytical arguments here have no Lean verification in this folder. Error refers to the underlying single-trial probabilities. Finite sample inference, physical control errors and the resources needed to replenish a reference are additional questions.
