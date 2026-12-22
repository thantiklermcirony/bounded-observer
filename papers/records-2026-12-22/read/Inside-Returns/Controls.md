[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Returns/Controls.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reading a transfer with ordinary signs

[Wave comparison](Modes.md) · [Exact calculation](../../collection/Inside-Returns/controls.py) · [Transcript](../../collection/Inside-Returns/controls.txt)

A classical observer can measure the first transfer in the specified reflection walk by reading the endpoint signs of an equilibrium run with a prescribed update order. On a frustrated square the two measured changes are **−0.0267492 and +0.0267492**. Pooling the paths gives exactly zero.

There is a second experiment for identifying a single bond. Repeatedly update just its two candidate sites, record sign flips at selected visits and discard failed trials. Each retained sign has mean **$\tanh(2J_{ij})$**, independent of all other fields and the update rate. No spin is set by the experimenter. The cost is waiting for the required observations, which can be severe. Both results concern specified finite models. The calculations below use no experimental data.

## 1. What is being measured?

Use the zero-field finite Ising model of [Modes](Modes.md), with finite real couplings, equilibrium law $\pi$ and spins $\sigma_i=\pm1$. Write $P_i$ for conditional redraw at $i$, $f_i=P_i\sigma_i$ and

$$
R_i=I-C_i(I-P_i),\qquad
P=I-\sum_i \rho_i(I-P_i).
$$

An addressed attempt applies $R_i$ with a fixed activation $`0<C_i\le1`$. The random experiment selects $i$ with probability $q_i=\rho_i/C_i$ and idles with the remaining probability, assuming $\sum_i q_i\le1$. Fresh independent randomness is used on every attempt. We assume the controller can choose sites, read signs without disturbance and leave all unselected sites unchanged.

Define $G_{ij}=E_\pi[\sigma_i\sigma_j]$ and $`(M_t)_{ij}=\langle\sigma_i,T_t(P)\sigma_j\rangle_\pi`$ for the Chebyshev polynomial $T_t(\cos\theta)=\cos(t\theta)$. These are the proposed signed wave amplitudes under the calibrated lift. Classical runs estimate the prediction. They cannot certify the coherent gate, as the [alternative lifts](Challenge.md) illustrate.

**Why test a bond directly?** In this finite pair model even exact equilibrium correlations already determine the couplings in principle. Include every pair in the parameter vector with zero on absent edges. The gradient of the log partition function is the vector of pair correlations. Its Hessian is the covariance of all pair products. Every nonzero linear combination has strictly positive variance, since distinct pair characters are linearly independent of each other and the constant on the full sign cube. Integrating the Hessian along the segment between any two parameter vectors proves injectivity. This inverse problem can be costly and ill-conditioned. The following experiments give local tests of the update rule and its predicted transfer without fitting a global model.

## 2. Direct the path and multiply two sign changes

Take a shortest path $p=(x_0=i,\ldots,x_l=j)$ with $i\ne j$. Start in equilibrium. Attempt each site **once in path order**, irrespective of previous results. For each endpoint let $\Delta$ be its final sign minus its initial sign. The observable $D_p=E[\Delta_i\Delta_j]$ uses only four sign readings.

Each attempt preserves $\pi$, so the initial and final equal-time correlations are $G_{ij}$. The new $i$ and old $j$ also have correlation $G_{ij}$ since both are present immediately after the first attempt. Expanding the product gives

$$
D_p=G_{ij}-\langle\sigma_i,R_{x_0}\cdots R_{x_l}\sigma_j\rangle_\pi .
$$

Here the first update is the leftmost operator on functions. Any update word of length at most $l$ leaves this overlap unchanged. In the backward calculation from $\sigma_j$, a redraw can introduce only neighbors of a site already in the support. Until $i$ has entered the support, a redraw at $i$ has no effect. A redraw at another site leaves the overlap with $\sigma_i$ unchanged by stationarity. It therefore takes at least $l$ support-expanding steps and one more at $i$ to change the overlap. At length $l+1$ the contributing words have exactly the shortest-path orders. All lower powers still give $G_{ij}$, and $T_{l+1}$ has leading coefficient $2^l$ and value one at one. Thus

```math
\boxed{\displaystyle
G_{ij}-(M_{l+1})_{ij}=2^l\sum_{p\text{ shortest }i\to j}
\left(\prod_{x\in p}q_x\right)D_p .}
```

For one edge the factor is $2q_iq_j$. Uniform random selection on $N$ sites dilutes each path by $N^{-(l+1)}$ before the Chebyshev factor. Addressing the path removes that dilution. The transfer along the path can itself still be small.

### Sign of a controlled path, including frustrated graphs

Condition on all initial signs except $i$. At the attempt on $x_a$, $a\ge1$, its only earlier updated neighbor is $x_{a-1}$ since a shortest path has no chord. Write $H_a$ for its fixed field excluding that predecessor and $J_a=J_{x_{a-1}x_a}$. The conditional mean of its new sign is affine in the predecessor's new sign with slope

$$
L_a=\frac{C_{x_a}}2\left[\tanh(H_a+J_a)-\tanh(H_a-J_a)\right].
$$

The initial and new signs at $i$ have the same conditional mean $f_i$, and $E[\Delta_i\sigma_i^{\rm new}\mid\sigma_{-i}]=C_i(1-f_i^2)$. The old $j$ is fixed. Iterating the affine means and using $E[\Delta_i\mid\sigma_{-i}]=0$ gives

$$
\boxed{\displaystyle D_p=E_\pi\left[C_i(1-f_i^2)\prod_{a=1}^l L_a\right].}
$$

Every factor has a strict fixed sign, so $D_p$ has the sign of the product of the path couplings. This also works for a longer chordless path, although only the shortest paths enter the first possible random transfer. A missing bond in a two-site trial gives exactly zero.

| Uniform selector, $\tanh\lvert J\rvert=4/5$ | Addressed $D_p$ | Random wave $`G_{ij}-(M_{l+1})_{ij}`$ |
|---|---:|---:|
| Isolated pair | 0.103196724 | 0.051598362 |
| Endpoints of a five-site path | 0.002569298 | 0.000013155 |
| Opposite corners, square with one negative edge | −0.026749188 and +0.026749188 | 0 |

These examples use the common activation $C=(1+v^2)(1+3v^2)/8$ from [Supply](../Inside-Branches/Supply.md), $v=\tanh\lvert J\rvert$. Signed examples assume the appropriate signed conditional redraws. A single path trial yields $0$ or $\pm4$. Repeated estimates need independent equilibrium starts or a justified treatment of correlations. Repeating a restricted schedule with the exterior fixed can estimate a conditional response different from the full equilibrium average.

## 3. Two ways to identify one bond

For a candidate pair $(i,j)$ write its signs as $(s,t)$ and its interaction as $J$ (zero on a nonedge). At a fixed exterior configuration the conditional law is proportional to $\exp(Jst+hs+gt)$, with exterior fields $h,g$. Write $u=\tanh J$.

### A single sweep

Attempt $i$ then $j$ from equilibrium. The endpoint product is $4st$ if both flip and zero otherwise. Conditional on the exterior and both flips, the initial sign weights are proportional to

$$
\frac{\exp(Jst)}{\cosh(h+Jt)\cosh(g-Js)} .
$$

This follows by multiplying the Gibbs weight by the two conditional flip probabilities, evaluating the second at the changed first sign. Summing over the four possibilities gives

$$
E[st\mid\text{both flip},h,g]=\frac{u-u^2\tanh h\tanh g}{1-u^3\tanh h\tanh g}.
$$

The sign is that of $J$. For $w=|u|$, the magnitude lies between $w/(1+w+w^2)$ and $w/(1-w+w^2)$ by taking the extreme exterior products. The bounds survive mixing over the exterior because the sign is fixed. On a nonedge the mean is zero even when the sites are strongly correlated through other paths. This test needs only two attempts per start. Its conditional magnitude depends on the exterior.

### A field-independent sign from one continuing run

Freeze the exterior by scheduling $i,j,i,j,\ldots$ with a fresh draw on each attempt. Each $i,j$ pair is called a sweep. Observe the sign pair just **before** each $i$ attempt and whether that attempt flips $i$. Always finish the sweep, including the $j$ attempt. Conditional on the observed pair,

$$
p_{st}=\Pr(i\text{ flips}\mid s,t)=\frac{C_i}2[1-s\tanh(h+Jt)].
$$

Use the following recording rule. It never changes the update schedule.

1. At a trial boundary choose a target $a=(s,t)$ uniformly from the four pairs, independently of the run. Assign the trial the sign $-st$.
2. Wait for the first sweep starting in $a$. If $i$ fails to flip, discard the trial and restart at the next sweep.
3. Otherwise wait for the first **subsequent** sweep starting in $-a=(-s,-t)$. Keep the trial sign only if $i$ flips there too. Restart at the next sweep.

Every pre-sweep pair can reach every other in one sweep with positive probability at finite fields and positive activation. Consequently each waiting time is almost surely finite, with finite moments. The test for a target uses only pre-attempt observations. The fresh randomness at its first visit gives flip probability $p_a$ regardless of the waiting history. After success the same reasoning applies at $-a$. No independent equilibrium restart or forced spin is needed.

The two signs have equal proposal probability. Their success odds and the resulting mean are

$$
\frac{p_{-+}p_{+-}}{p_{++}p_{--}}
=e^{4J},\qquad
\boxed{\ E[\text{retained sign}]=\tanh(2J)\ } .
$$

Indeed $p_{-,t}/p_{+,t}=\exp(2h+2Jt)$, so the exterior field and activation cancel. The chance of retaining any proposed trial is

$$
\alpha=\frac{C_i^2\cosh(2J)}{2[\cosh(2h)+\cosh(2J)]}.
$$

Given the fixed exterior these probabilities hold conditional on every past trial history. Thus the retained signs in order are independent with the stated common law. That law is the same for every exterior, so averaging over a random initial exterior preserves independence. Waiting times need not be independent of those signs. The result requires a fixed exterior during the experiment, memoryless conditional redraws and reliable sign readings. Configuration-dependent activation can invalidate the odds cancellation.

## 4. A finite decision and its waiting cost

Suppose the alternatives are $J=0$ or $|\tanh J|\ge4/5$. Count plus signs among the first **24 retained signs**. Report a negative edge for 0–3, a positive edge for 21–24 and no edge otherwise. Under the null the count is binomial with probability $1/2$. Under a positive edge the probability is at least $81/82$, since $\tanh(2J)\ge40/41$. The negative case follows by symmetry. The exact worst-case error probabilities per pair are

$$
2\sum_{k=0}^{3}\binom{24}{k}2^{-24}<0.000278,\qquad
\sum_{k=0}^{20}\binom{24}{k}81^k/82^{24}<0.000194 .
$$

Weaker edges may be classified as absent. A graph-wide error guarantee must account for all queried pairs. The [transcript](../../collection/Inside-Returns/controls.txt) also tests 64 signs with cutoffs 9 and 55.

### Counting all the sweeps

The acceptance probability $\alpha$ counts completed proposals. It does not count the visits needed to finish one. To compute the cost, use 32 transient phases $(x,a,b)$ comprising the current pre-sweep pair $x$, the currently sought pair $a$ and whether it is the first or second target. At each sweep, update $i$ and $j$ according to the conditional law. If $x\ne a$ keep the target. At a matching first success set the target to $-a$ and advance to the second stage. At a matching failure or second success restart with a uniform fresh target. Only the second success credits a sign.

Let $Q$ be the one-sweep matrix for transitions without credit and $B$ the matrix for transitions with credit, including the restart. Use row transitions. Let $e_r,z_r$ be vectors of the first and second raw moments of the time to $r$ credits, starting in each phase. With $e_0=z_0=0$, conditioning on the next sweep gives

$$
(I-Q)e_r=\mathbf1+B e_{r-1},\qquad
(I-Q)z_r=2e_r-\mathbf1+B z_{r-1}.
$$

There is a positive probability, uniformly over the finitely many phases, of reaching a credit within a bounded number of sweeps. This makes $I-Q$ invertible. Average the raw moments over the initial conditional equilibrium pair and an independent uniform first target, then subtract the squared mean to obtain the variance.

The [calculation](../../collection/Inside-Returns/controls.py) eliminates the waiting phases first. For target $a$, zero row $a$ of the four-state pair transition matrix to obtain $R^{(a)}$. The time through the target sweep has mean vector $m_a=(I-R^{(a)})^{-1}\mathbf1$ and second raw moment $(I-R^{(a)})^{-1}(2m_a-\mathbf1)$. At the target the random draw is independent of the time spent waiting. This lets us combine the moments for first failure, second failure or credit. The code checks the full one-sweep recursions in all 32 phases at counts 1, 2, 24 and 64. Arithmetic before display is rational.

For mean $m$ and variance $s^2$, set a cap $L\ge m+\sqrt{99s^2}$. Then $\Pr(T>L)\le0.01$. Indeed for $a=L-m>0$, applying Markov's inequality to $(T-m+s^2/a)^2$ gives the one-sided bound $s^2/(s^2+a^2)$. Each sweep costs two site attempts.

| Pair and fixed exterior, $J_0=\mathrm{atanh}(4/5)$, $C_i=C_j=0.5986$ | Mean sweeps for 24 signs | Conservative 99% cap |
|---|---:|---:|
| No edge, $h=g=0$ | 1,884.30 | 5,516 |
| $J=J_0$, $h=g=0$ | 3,427.26 | 9,485 |
| $J=J_0$, $h=g=2J_0$ | 3,509,872.99 | 10,880,635 |
| No edge, $h=g=2J_0$ | 11,265,705.18 | 34,322,993 |

For the isolated comparison $J=0,\pm J_0$ with $h=g=0$, commit to **9,485 sweeps** before inspecting the data. A sign reversal of one site maps either edge sign to the other and preserves the waiting law with uniform targets. The cap covers all three isolated hypotheses. Its guarantee does not extend to unknown exterior fields or arbitrary larger couplings. In the [stronger-bias example](../../collection/Inside-Returns/controls.txt) with $v=24/25$ and two aligned external bonds at each site, the interacting pair takes over four billion sweeps on average. The exact sign law trades small signal for potentially long waiting.

**On timeout report inconclusive.** An erroneous completed decision is a subset of an error in the uncapped experiment, so its unconditional probability obeys the binomial bound. Conditioning on completion can bias the sample. With at least 99% completion, divide the error bound by 0.99 for a conditional upper bound. Counting a timeout as a missing bond would discard this guarantee.

## Reproduction

Run `python3 -B controls.py` or `py -3.11 -B controls.py`. The script uses the standard library. It enumerates sign histories separately from the slope product and random Chebyshev recurrence, including a signed square and unequal activations. The pair calculations check the conditional odds, decision errors and waiting costs. No Monte Carlo samples or physical measurements enter the reported numbers.
