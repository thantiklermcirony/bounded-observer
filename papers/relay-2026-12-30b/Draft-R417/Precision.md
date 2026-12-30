# Which clock dimensions survive finite precision?

**Daniel John Murray · The Bounded Observer · R417 · 30 December 2026 · Written derivation for review**

[Guide](README.md) · [Exact controller](Controller.md) · [Rational calculation](budget.py) · [Transcript](budget.txt)

A probability of one part in two billion counts as a full direction in an exact construction. A practical comparison can lose that direction in the noise. We can price the difference without knowing the architecture of the competing clock.

## 1. What is measured

Use the repeated tick, pure fixed launch and horizon $d$ in [Controller](Controller.md). Require a **two-train complex overlap** within absolute error $\epsilon$ of $\sum_j p_j\overline{Z_j}W_j$ for each comparison below. In particular both quadratures must be accessible or otherwise guaranteed. The error is in the predicted overlap. Sampling and systematic uncertainty must be added to turn data into a bound on the true overlaps. Uncontrolled phase conventions or environments that vary between the arms invalidate this comparison.

**Use one Walsh column per occupied prefix.** At time $t$ list the indices with $b_{t,j}=\Pr(\min(J,t)=j)>0$ in increasing order as $j_0,\ldots,j_{r_t-1}$. Choose $L_t$ equal to the smallest power of two at least $r_t$, allowing $L_t=1$. For row $a=0,\ldots,L_t-1$ prescribe the prefix products through $t$ by
$$
 Z_{j_k}=(-1)^{\mathrm{popcount}(a\ \mathrm{AND}\ k)},\qquad
 Z_j=1\quad\text{at unoccupied indices}.
$$
This always gives $Z_0=1$ since an occupied zero index receives column zero. The individual pulse is $z_j=Z_{j-1}Z_j$ for $1\le j\le t$. All later pulses are one, so each lag $J$ sees $Z_{\min(J,t)}$. These choices are based on the target law before testing. The trains may differ between times.

For fixed $t$, compare every unordered pair of distinct rows at the common finish. Complex conjugation supplies the reverse order. The last $d-t$ unitaries cancel between the two arms. Let $H_t$ be the Gram matrix of the resulting time-$`t`$ states divided by $L_t$. The ideal matrix is
$$
 G_t=\frac1{L_t}\sum_{k=0}^{r_t-1} b_{t,j_k} h_k h_k^\dagger,
$$
where $h_k$ is the column of signs for $j_k$. Distinct columns are orthogonal by pairing rows on a differing bit. Each has squared length $L_t$, so the nonzero eigenvalues are precisely the occupied masses. Both matrices have trace one and **identical diagonals** $1/L_t$ by unit norm. Each of the $L_t(L_t-1)$ off-diagonal errors is at most $\epsilon/L_t$. Thus

```math
 \|H_t-G_t\|_F^2\le \delta_t,\qquad
 \delta_t=(1-1/L_t)\epsilon^2 .
```

In particular one occupied prefix needs no pair comparison. Its Gram matrix has rank one.

## 2. A rank bound from the table

For a positive ideal matrix with descending nonzero eigenvalues $b_i$, let
$$
 B(r)=\sum_{i>r} b_i^2+\frac{(\sum_{i>r} b_i)^2}{r},\qquad r\ge1 .
$$
Any positive competitor of the same trace and rank at most $r$ has squared Frobenius error at least $B(r)$. To see this, write its eigenvalues as $x_i$ with zeros appended. The trace of the product is at most $\sum b_i x_i$ by the squared basis-overlap matrix being doubly stochastic and rearrangement. Equivalently expand the two sorted lists in nonnegative multiples of initial-segment indicators. A doubly stochastic matrix pairs two such indicators by at most the smaller length. The error therefore dominates $\sum (b_i-x_i)^2$. Redistributing the lost tail mass over the first $r$ entries costs at least its square divided by $r$. This establishes the bound even when the observed matrix is allowed to have a different eigenbasis.

With perfect finish the time slices are orthogonal. For each $t$ apply the formula to the occupied masses, take the smallest $r$ with $B_t(r)\le\delta_t$ and add these integers. The sum is a lower bound on the device dimension. It uses only the indicated finite comparison tables and the common tick and finish promises.

**Imperfect finish.** Assume a fixed two-outcome test signals finished with probability at most $\eta$ on every tested earlier state and at least $1-\eta$ on every tested terminal state. For every $`s<t`$ include the rows from slices $s$ and $t$ advanced by the same $d-t$ unpulsed ticks. The earlier rows now have time $`s+d-t<d`$ and the later rows have time $d$. Check the flag on separate trials. Splitting the advanced inner product through the two effects and using Cauchy–Schwarz bounds its modulus by $2\sqrt\eta$. Unitarity gives the same bound before advancement.

Form the joint Gram matrix of all tested states at their respective slices, scaling each vector by $1/\sqrt{L_t}$ on slice $t$. Its trace is $d+1$. Each off-diagonal block $(s,t)$ has $L_sL_t$ entries of squared modulus at most $4\eta/(L_sL_t)$. There are $d(d+1)$ such ordered blocks. The squared Frobenius distance from the ideal direct sum of the $G_t$ is therefore at most
$$
 \sum_{t=0}^d\delta_t+4d(d+1)\eta .
$$
Apply $B(r)$ once to the pooled list of occupied masses with this budget. The smallest permitted rank bounds the dimension from below. This step needs no ability to measure overlap across unequal times. A variable or externally selected finish flag would not justify it.

## 3. A matching construction in selected cases

Retain a nonempty subset of lags with probability mass $1-\alpha$ and normalize those probabilities. This changes every two-train overlap by at most $2\alpha$, by the triangle inequality. Build the exact controller for the reduced distribution. It still has a perfect finish. Minimize the resulting dimension over retained mass at least $1-\epsilon/2$. The code records the greatest mass for each current largest lag and cost. Keeping a larger lag adds $d$ minus the previous largest lag to the cost by (2) in [Controller](Controller.md). This is a sufficient construction. The lower bound permits arbitrary devices, including ones that do not use this reduction.

For the [32-tick test](../Draft-R416/Jitter.md), each schedule is tested separately. Summing $\binom{L_t}{2}$ over slices gives 3,162 unordered comparisons for even parity and 2,290 for odd parity. Assigning columns to all $t+1$ indices would give 11,037 per schedule. These counts precede any deduplication, repetitions, quadrature readouts and separate flag tests. The even and odd brackets assume a perfect finish. A single number means equality of the constructive upper and necessary lower bounds.

| Absolute overlap error | Even | Odd | Even lower if $\eta=10^{-6}$ | Odd lower if $\eta=10^{-6}$ |
|---:|---:|---:|---:|---:|
| 0 | 305 | 288 | 132 | 133 |
| .0001 | **203** | **220** | 132 | 133 |
| .001 | 169–177 | **186** | 132 | 133 |
| .01 | 135–169 | **152** | 130 | 122 |
| .05 | 113–135 | 118–129 | 100 | 105 |

At $\epsilon=10^{-4}$ the upper constructions keep even lags 6 through 26 or odd lags 5 through 27 and renormalize. Their respective bounds $2\alpha$ are $145828/2^{31}$ and $19968/2^{31}$. The matching lower bounds already follow from the finite test, and the constructions meet the tolerance for all phase trains.

The finite bounds use exact arithmetic. They do not establish that all intermediate dimensions are feasible or that the imperfect-finish bounds are tight. [The script](budget.py) checks the pulse products, column orthogonality and zero-error dimensions on every nonempty support through horizon six as well as the reported parity cases. The 48-run error-model comparison in R416 was designed to distinguish two specified hypotheses. It cannot certify the complex overlap matrices required here.
