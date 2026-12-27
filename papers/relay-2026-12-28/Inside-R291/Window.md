# A clock test that reads only positions

Daniel John Murray · Bounded Observer · R291 · Mathematical model and proposed test

[Guide](README.md) · [Static clock](Cycle.md) · [Numerical checks](block.py) · [Decision rule](advance.py) · [Phase argument](nearclock.py)

A perfect swap can advance a particular reading on command. Can the same device advance the whole dial? Here is a finite obstruction which survives **time-dependent controls**, arbitrary internal dimension and imperfect operation. It can be tested using only starting and ending readings, provided the hidden population and the generator can be independently certified.

## A quantitative test

Use a direct sum of $N$ reading spaces of equal dimension $d$, with no external controller levels. The reading labels are cyclically ordered. A piecewise continuous Hermitian generator $H(t)$ couples only equal or consecutive labels, including across the seam. Integrated spectral width in radians is bounded by

```math
 A=\int_0^T(\lambda_{\max}(H(t))-\lambda_{\min}(H(t)))\,dt/\hbar .
```

Call $a=A/2$. Rephasing by the midpoint energy makes the integrated operator norm $a$. Each reading is a question $P_j$. The test uses only the transition table

```math
 T_{ij}=W(P_i U P_j U^*)/d .
```

This means a uniform mixture inside reading $j$. For any $m=1,\ldots,N-1$, define

```math
 \epsilon_m=\frac{a^m}{m!}+\frac{a^{N-m}}{(N-m)!},\quad
 C_m=\frac1N\sum_{i,j} T_{ij}\min(m,N-m,\mathrm{dist}_N(i,j+1)).
```

Here distance is the shortest tick count around the dial. Then

$$
 1-\epsilon_m^2\ \le\ C_m\ \le\ \min(m,N-m)(1-p),\qquad
 p=\frac1N\sum_j T_{j+1,j}.
$$

The left side can be replaced by zero when negative. This needs neither a stationary generator nor translation symmetry. For fixed budget and increasing dial size, taking $m$ near half a lap forces a mean displacement error of at least one tick in the limit. That does not force a large fraction of mistakes unless their size is controlled. Smaller windows also bound their frequency.

## Proof by opening the dial

Take the interval of $m$ inputs $0,\ldots,m-1$. Correct advancement puts the output in $1,\ldots,m$. Temporarily isolate reading $m$ by removing its incident couplings. The other readings form a line from $-\ell$ through zero to $r$, where $\ell=N-m-1$ and $r=m-1$. Isolating a reading compresses the centered generator on each part and cannot increase its norm.

In the opened evolution the map from the $md$ input dimensions to the $(m-1)d$ interior output dimensions $1,\ldots,r$ has a kernel of dimension at least $d$. Take any unit input from this kernel. It begins in $0,\ldots,r$ and ends entirely in $-\ell,\ldots,0$. The desired advanced interval has zero final weight in this evolution.

At intermediate time $t$ let $u$ be the centered integrated norm already spent, measured in radians. At the left endpoint the amplitude norm is at most $u^\ell/\ell!$. At the right endpoint it is at most $(a-u)^r/r!$, applying the same argument backwards from the known output. For the first estimate, the norm in the tail at least $k$ links to the left of the initial support is bounded by integrating the previous tail against $du$. Indeed motion within the tail is unitary, so the incoming term alone suffices by variation of constants. Iteration from the bound one proves the estimate. The bounds include zero distance.

Restore the removed links. In Duhamel's formula the only perturbation acting on this opened trajectory goes into the isolated reading. Its two contributions are bounded by the endpoint estimates times $du$. Integration gives an output norm difference at most

$$
 \int_0^a \left(u^\ell/\ell!+(a-u)^r/r!\right)du=\epsilon_m .
$$

When $N=2$ the single incident link can simply be counted once. Thus in **every** interval there are at least $d$ independent directions, spanning a subspace on which the probability of landing inside the advanced interval is at most $\epsilon_m^2$. The inputs can depend on the whole generator.

Taking the trace over the interval, its total leakage divided by $d$ is at least $1-\epsilon_m^2$. Average this statement over all starting labels. The number of intervals containing $j$ whose translates exclude $i$ equals the smaller of the two interval sizes $m,N-m$ and the cyclic distance from $i$ to $j+1$. This follows by sliding the two endpoints around the dial, or counting the difference of two translated arcs of length $m$. This proves the lower bound for $C_m$. A correct transition contributes zero and any miss costs at most $\min(m,N-m)$, proving the upper bound.

## Twelve readings, one test

Fix $N=12$ and $A\le4$. This permits a perfect swap between two readings, costing $\pi$. With $m=6$ the amplitude error is at most $8/45$. Some coherent input in **each** six-reading interval misses the translated interval with probability at least $1961/2025$, about 96.84%. With $m=5$ the amplitude allowance is $92/315$, giving the stronger mean test

$$
 p\le 1-\frac{1-(92/315)^2}{5}=\frac{405364}{496125}=0.8170602166\ldots
$$

This is an upper bound. Its attainability is unknown. The [simulation](block.txt) checks 964 intervals in varying generators. A dense Fourier generator advances the entire 16-reading dial perfectly at a budget where the interval formula would exclude that result. This retained counterexample shows why the coupling assumption matters.

**Proposed population test.** Independently certify the closed space, its cyclic order, allowed couplings, integrated width and preparation. The clock is the same for all starts. Draw a fresh uniform reading and prepare its maximally mixed internal state on every trial. Blind the device controls to the sampled input. Read the endpoint once. Score only the exact successor, counting losses as misses. Make 1,000 independent identically distributed trials without exclusions or early stopping. Before taking data, choose the row justified by independent calibration.

| Certified maximum upward bias in the success probability | Successes that challenge the joint model | Worst null tail |
|---|---:|---:|
| Zero in the ideal model | 855 or more | 0.000836205 |
| At most one percentage point | 864 or more | 0.000870498 |

[Exact binomial sums](advance.txt) give the displayed probabilities rounded to nine decimals. Calibration uncertainty is separate. The second allowance covers combined preparation and readout bias. It does not waive the generator assumptions. If the actual generator has an extra term, a separately bounded integrated operator norm of that term divided by $\hbar$ may instead be added to $\epsilon_m$ by Duhamel, with a new threshold needed. No device is claimed to meet these requirements. A violation would first challenge the combined assumptions. Conventional unitary quantum mechanics predicts the same inequality.

## Cross-check using phases

There is an independent proof with a different observable. Let $S$ be an ideal shift with arbitrary unitaries on the links. Write $h=\pi/N$, $b=\pi-h$, $`D=2\max_{0\le j<N}|\sin(2jh-b)|`$ and $\theta=\max(0,b-A\sin(h)/D)$. Then

```math
 \|U-S\|_{\rm op}\ge 2\sin(\theta/2).
```

The [winding proof and attainment interval](nearclock.py) continuously interpolates between the generator and its conjugate by the reading phase. After aligning the target shift, the determinant winds $d$ times while the endpoints have identical spectra. An eigenvalue must cross $-1$. The operator bound measures how far this crossing can be from an endpoint. An exact advance requires $A\ge bD/\sin h$, asymptotic to $2N$. When $\theta\ge\pi/2$, some coherent input gives orthogonal actual and ideal outputs for a specified $S$. At fixed budget on a long dial even the best choice of link gates cannot remove this obstruction. [Gross and colleagues](https://arxiv.org/abs/0910.3675) treat the index for quantum walks. [Yin, Lucas and Stephen](https://arxiv.org/abs/2402.07990) study shifts on a many-body ring. Here the spaces form a finite direct sum.

To convert this into a binary test, let $L$ be the largest probability of missing the translated subset, over arbitrary subsets and unit inputs supported on them. Choose the unitary factors in the polar decompositions of the correct blocks as links of $S$, extending on kernels. The block diagonal $B$ of $`V=S^*U`$ satisfies $B\ge\sqrt{1-L}I$ by the single-reading tests. Some eigenvector $v$ of $V$ has eigenvalue of real part $x\le\cos\theta$. For independent random signs on each block, the diagonal sign matrix $J$ gives $\mathbb E[J V J]=B$. The two off-diagonal corners between opposite signs have norms at most $\sqrt L$, so $`\|V-JVJ\|\le 2\sqrt L`$. Consequently for $\theta\ge\pi/2$ and $q=-\cos\theta$,

```math
 4L\ge\mathbb E\|(V-JVJ)v\|^2=2-2x\langle v,Bv\rangle\ge 2+2q\sqrt{1-L}.
```

This gives $L\ge 1-((\sqrt{q^2+8}-q)/4)^2$. The [subset calculation](binary.py) checks the identity. At $N=12,A=1$ it gives 73.67% or more to the displayed precision. The interval proof above raises the guarantee to over 99.9999998% for a six-reading interval and also gives a separate population test. The phase test can retain power at larger budgets where the elementary factorial estimate becomes vacuous.
