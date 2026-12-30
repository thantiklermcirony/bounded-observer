# How much randomness must already be inside?

**Daniel John Murray · Bounded Observer R444 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Necessity](Entropy.md) · [Construction](Encoding.md) · [Numbers](Examples.md) · [Two-visit probe](Probe.md)

A finite examiner asks a reversible device to mimic fresh dephasing until it gives a permanent warning. A clean device has to make room for the distinctions the examiner can test. A device that starts mixed can use different occupied columns of its own state. How much initial uncertainty is actually necessary? Counting available columns misses how much probability they carry.

## 1 · The two budgets

Use [R443's closed experiment](../Draft-R443/Main.md). For clarity, at horizon $N$ the port is one qubit. A quiet visit is described by two Kraus operators
$$
 K_i=\sqrt{p_i}|i\rangle\langle i|,\qquad
 p_i=2^{-d_i/N},\quad i=0,1,\qquad d_i\ge0 .
$$
A warning with effect $\sum_i(1-p_i)|i\rangle\langle i|$ returns a zero port, records the time in a visible flag and freezes the examiner. The reference discards the basis record on each quiet visit. This is **complete** dephasing. The ideal fresh environments merely specify the probabilities to be imitated.

One laboratory unitary acts before each active visit. Its working dimension $D$ counts the port, clock, program and records. The time flag starts quiet and the examiner can only read it. A catalogue of $J_N$ installed designs has $\ln J_N$ bounded by a polynomial and largest working dimension with $\limsup_N(\log_2 D)/N\le b$. The simulator must match every initial laboratory state, terminal visit through $N$ and binary effect on the laboratory including the flag, simultaneously for that catalogue. Error is the largest absolute discrepancy in event probability. There is no conditioning on successful survival.

The simulator uses a single repeated unitary on port, flag and private memory of dimension $m_N$. At launch its state $\sigma_N$ is independent of the examiner, fixed across tests and possibly mixed. No party receives a purifier. All private registers count. The design can depend on the horizon and catalogue. Nothing enters during a run. Costs of preparation, gate synthesis and physical time are outside this question.

Let $a,s\ge0$ be allowed upper limits on $(\log_2 m_N)/N$ and $S(\sigma_N)/N$ in bits per visit. Let $0<\epsilon<1$ be the allowed upper limit on the error. With binary entropy $h_2$, define

```math
 d(z)=(1-z)d_0+zd_1,\quad
 R_u=\max_{\substack{0\le x,z\le1\\xd(z)\le-\log_2 u}} xh_2(z),
 \qquad g(u)=\min\{b,R_u\}.
```

The fraction $x$ is the length of the prefix the examiner uses. The quantity $u$ is a minimum survival probability.

**Theorem.** For every admissible catalogue sequence a simulator exists within the two budgets if and only if

```math
 \boxed{\displaystyle
 a\ge \frac{g(\epsilon)}{2},\qquad
 s\ge \int_\epsilon^1 [g(u)-a]_+\,du .}
```

Here $`[t]_+=\max(t,0)`$. One sequence of single laboratory designs already forces both bounds. A particular less capable examiner may be cheaper.

## 2 · Necessity

The [lower bound](Entropy.md) uses a laboratory able to choose a length and a number of ones, then superpose distinct words of that type. All have the same chance $q$ of reaching the chosen visit. On survival the reference is uniform on $L$ orthogonal records. Starting from the first $K$ eigenvectors of the launch state, a simulator can cover at most $m_N K$ of these dimensions. A projection away from that span gives

```math
 \sum_{j>K}\lambda_j\ \ge\
 \left[q(1-m_N K/L)-\epsilon_N\right]_+ .
```

Every choice of program in the same laboratory constrains the same ordered eigenvalues $\lambda_j$. Taking $K=m_N$ forces the factor of two. Summing over logarithmic probability levels forces the integral. [Entropy.md](Entropy.md) also gives a finite certificate that can be evaluated before taking limits.

## 3 · Convert random stopping into an initial choice

Draw one $U$ uniformly in $(0,1)$. For each basis history $w$ let $q(w)$ be the product of the $p_i$ so far with $q(\varnothing)=1$. In the device for a fixed threshold, dephase fully and stay quiet exactly while $U\le q(w)$. On the first failure save the warning time and freeze.

A given quiet history has interval length $q(w)$. A first warning after parent $w$ on input $i$ has interval length $q(w)-q(wi)=q(w)(1-p_i)$. Before weighting by these lengths, the laboratory operators along each history are the successive laboratory unitaries and basis projections, with the same port replacement on a warning. Complete dephasing eliminates every cross term between distinct quiet histories, and the warning effect is diagonal. Thus averaging the threshold devices gives precisely the reference for arbitrary coherent laboratory controls and final tests. We never assign a definite input bit to a coherent state outside this instrument expansion.

For all sufficiently large $N$, take $\delta_N=1/(N+1)<\epsilon$ and $e_N=\epsilon-\delta_N$. Replace $`U<e_N`$ by an immediate warning branch, saving the incoming bit privately. This changes any event by at most $e_N$. Partition $[e_N,1]$ at every possible $q(w)$, and add a uniform mesh of spacing $1/N$. There are $O(N^2)$ intervals because the probability depends only on length and weight. Ignore zero lengths. Within each open interval the entire threshold device is constant. Use an interior representative $u$ and assign it probability equal to the interval length. All randomness can therefore be included in a finite launch state.

## 4 · Build the register for each interval

For representative $u$ choose

```math
 v(u)=[g(u)-a]_+,\qquad r_u=\lceil 2^{Nv(u)}\rceil .
```

Use a launch uniform on $r_u$ coordinates within that interval, with pure counters. [Encoding.md](Encoding.md) gives two implementations.

* If $R_u\le b$, the exact phase and shift construction has log dimension rate at most $`\max\{v(u),R_u-v(u)\}+o(1)`$. It is valid even when the two warning costs differ.
* If $R_u>b$, the finite catalogue estimate for the enlarged examiner gives rate at most $`\max\{v(u),b-v(u)\}+o(1)`$ with error $\delta_N$. The construction includes the threshold counter, warning register and noise clock.

The remainders are uniform since the overheads in the dimension bounds are polynomial in $N$, the catalogue satisfies the stated growth conditions and the maximum laboratory size is common. The function $g$ is nonincreasing and continuous on $(0,1)$. Compactness gives the upper limit. A slight shortening of any maximizing prefix with positive cost gives the lower limit, and a zero cost needs no change. Hence $g(u)\le g(e_N)=g(\epsilon)+o(1)\le2a+o(1)$. Both $v(u)$ and $g(u)-v(u)$ are at most $a+o(1)$.

Take a private direct sum of all these devices and the early warning branch. The repeated unitary is block diagonal. Summing polynomially many dimensions adds $o(1)$ to the rate. Event error is at most $e_N+\delta_N=\epsilon$. For the branch weights $w$ the initial entropy is exactly
$$
 H(w)+\sum_{\text{kept intervals }I}|I|\log_2 r_{u_I}.
$$
The first term is $O(\log N)$. After division by $N$ the second converges to the claimed integral by monotonicity, vanishing mesh, rounding error at most $1/N$ and $e_N\to\epsilon$. This proves sufficiency including equality of limiting budgets.

## 5 · What changed

An exactly pure start requires rate $g(\epsilon)$ by [R443](../Draft-R443/Main.md). The same rate is necessary at zero entropy rate by continuity of $g$. At the smallest mixed dimension rate only some branches need appreciable initial entropy. If an inaccessible purifier is counted too, the product of hidden dimension and launch rank restores the pure lower bound in [Entropy.md](Entropy.md). Accounting for the physical origin of a mixed state matters.

Mixed randomness for dephasing has precedents. See [Boes et al.](https://arxiv.org/abs/1804.03027) for the square-root advantage in a dephasing construction. [Douglas](https://arxiv.org/abs/2609.18267) studies a fixed repeated channel with vanishing error and arbitrary adaptive users. See also the [background to R439](../Draft-R439/Context.md). The question here combines a bounded examiner, input-dependent stopping, uniform error and the full distribution of launch probabilities. No priority claim is made.

Complete dephasing is load-bearing. With residual coherence, replacing survival amplitudes by shared hard cutoffs generally changes interference. The model also assumes the dynamics, a clock and a specified family of available tests. These arguments establish a conditional resource limit. They leave open how a single physical world supplies those ingredients.
