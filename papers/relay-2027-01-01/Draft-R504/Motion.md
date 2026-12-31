# Can a clock check every instant without recording the time?

[R504 guide](README.md) · [How the comparison is measured](Keeper.md) · [Hard deadlines](Ring.md) · [Simulation](motion.py) · [Results](motion.txt)

The observers can measure a normalized contrast $C(t)$ that equals one when an operation at time $t$ preserves their chosen comparison. A gate can turn a record over and then restore it just before every inspection. How can a bounded observer detect this without knowing the fastest possible motion?

**For the stationary model below, let two independent exponential intervals pass before each inspection.** Set their common mean to $T/2$. The largest loss anywhere from zero to $T$ is at most twice the expected loss at inspection. The factor two is best possible among all random wait laws with no frequency cutoff. A drifting reset can invalidate every fixed multiplicative guarantee of this kind. We give a separate test for that drift.

## 1. Trial and exact criterion

Take a continuous finite-dimensional time-homogeneous semigroup of real channels on one side, including every degree of freedom assigned to that channel. Write $\Phi_t$ for its unital Heisenberg action, $\Lambda_t$ for the state action, $\tau$ for normalized trace, $d$ for real dimension and $\rho=I/d$. The local turn $J$ obeys $`J^*=-J,\ J^2=-I`$. Let

```math
C(t)=\tau(J^*\Phi_t(J)),\qquad D(t)=1-C(t).
```

This is the unilateral contrast in [Keeper](Keeper.md). Insert a resting partner with turn $v$. Since $v^2=-I$, the two-sided expression with $W=Jv$ equals this one-sided formula. An independent wait $U$ gives $\mathbb E C(U)$ by normalizing the measured mean by the idle mean. Each wait begins from the same reset.

For Kraus operators $K_i(t)$ define for any local density $\eta$

```math
D_\eta(t)=\tfrac12\sum_i\mathrm{Tr}\big(\eta[J,K_i(t)]^*[J,K_i(t)]\big).
```

The operator paired with $\eta$ is independent of the Kraus representation by expansion. It lies between $0$ and $2I$ by completeness and the squared triangle inequality. In particular $D_\rho=D$. If $U$ has positive mass on every open interval of positive times, exact zero of the averaged loss implies $D(t)=0$ for every $t$ by continuity and nonnegativity. This implication needs no stationarity. Finite error is a different question.

## 2. The optimal ratio with a stationary reset

Assume $\Lambda_t(\rho)=\rho$ for all $t$. Then $C(|t|)$ is the cosine transform of a probability measure on nonnegative frequencies. Here is the reasoning. Trace stationarity and the Schwarz inequality for unital completely positive maps make $\Phi_t$ contractions in the real inner product $`\tau(a^*b)`$. To check positive definiteness at a finite set of ordered times, start with a centered random vector of identity covariance in that real inner product space. At each gap apply the corresponding contraction $A=\Phi_{\rm gap}$ and add independent centered noise with covariance $`I-AA^*`$. This keeps the covariance equal to $I$. The scalar projections onto the unit vector $J$ have covariance $C(|t_i-t_j|)$ by the semigroup property. The continuous positive-definite function has the asserted representation by Bochner's theorem. No assumption of reversible evolution is needed for this step.

For $T>0$, among all such systems the sharp constant for $`\sup_{0\le t\le T}D(t)\le B\,\mathbb E D(U)`$ is
$$
B_T(U)=\sup_{\omega>0}
\frac{1-\cos(\min(\omega T,\pi))}{1-\mathbb E\cos(\omega U)} .
$$
A vanishing denominator gives infinity. For the upper bound, integrate each frequency's pointwise inequality. For sharpness four real dimensions suffice. Take $R=XZ$ on a real bit, $J=R\otimes I$, $K=Z\otimes R$. These are anticommuting orthogonal turns. Conjugation by $\exp(t\omega K/2)$ gives $C(t)=\cos(\omega t)$, realizing each scalar ratio separately.

**Lower bound independent of clock.** The average of $\mathbb E\cos(\omega U)$ over $0\le\omega\le L$ tends to $\Pr(U=0)$ by integrating first at fixed wait and using bounded convergence. At high frequencies the numerator is two. Hence $B_T\ge2$ for every law. In fact every countably supported law gives $B_T=\infty$. Retain finitely many atoms carrying all but $\epsilon$ of its probability. The pigeonhole principle on simultaneous phases gives arbitrarily large frequencies where all those phases approach multiples of $2\pi$. For example, put the vectors of phases of consecutive integer frequencies into a fixed finite partition of the torus. One box receives infinitely many visits. Subtract two arbitrarily widely separated visits in that box, then refine the partition. The missing mass changes the deficit by at most $2\epsilon$. Let $\epsilon$ decrease to zero. Exact sampling on a dense countable set can still detect every exact failure.

**Attainment.** Let $U$ be the sum of two independent exponential intervals of rate $2/T$. For $y=(\omega T/2)^2$,
$$
1-\mathbb E\cos(\omega U)
=1-\mathrm{Re}(1-i\omega T/2)^{-2}
=\frac{y(3+y)}{(1+y)^2}\ge\min(y,1).
$$
The numerator in the ratio is at most $2\min(y,1)$. The high-frequency limit gives equality in the supremum. The time unit can be defined by the mean of the two rings. An independently established exponential law and independence from the system are essential.

This timer can ring **after** $T$. The hard-deadline problem is harder. [Ring](Ring.md) certifies a universal lower bound $213/101$ for every timer supported in $[0,T]$ and solves the bounded-spectrum design up through one full turn. A finite register saying how many rings occurred is compatible with continuous random waiting. Finite mark support and finite register size are different restrictions. The related [R462 sharp comparison](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R462/Sharp.md) used a permutation average and stationary unitary motion.

## 3. What if the reset drifts?

Let $\lambda$ be a positive rate and let $\omega$ now denote the mean state after one exponential wait of that rate. Let $A=\mathbb E D_\rho(U)$ after two independent such waits. Denote $`\delta=\|\rho-\omega\|_1`$. For arbitrary dynamics in section 1 we have
$$
\boxed{D_\rho(t)\le 4 e^{\lambda t} A+\delta .}
$$
This conservative bound can be capped at two. It is useful for very small losses. If $\delta=0$ use the sharper stationary bound with $T=2/\lambda$. Indeed, writing $`L_*`$ for the state generator and integrating the exponential average gives $`L_*\omega=\lambda(\omega-\rho)`$. Hence equality of the one-ring average state and the reset implies stationarity at all times.

**Proof.** Stack all Kraus products for a wait of $t$ followed by $s$. Expand
$$
[J,K_j(s)K_i(t)]=[J,K_j(s)]K_i(t)+K_j(s)[J,K_i(t)].
$$
Multiply by $\sqrt\eta$ on the right and use the norm of the stacked matrices, divided by $\sqrt2$. Completeness and the reverse triangle inequality give
$$
\sqrt{D_\eta(t)}\le \sqrt{D_\eta(t+s)}+\sqrt{D_{\Lambda_t\eta}(s)}.
$$
Take $\eta=\omega$. In the exponential average defining $\omega$, deleting the first $t$ units shows $\Lambda_t\omega\le e^{\lambda t}\omega$. Average the last inequality in the quadratic mean over an independent exponential $s$. The first term on the right is at most $e^{\lambda t/2}\sqrt A$ by a shift in the integral, the second has the same bound by state domination. This proves the estimate for $\omega$. The test operator is in $[0,2I]$, so changing the input from $\omega$ to $\rho$ costs at most $\delta$ by subtracting $I$ inside the trace.

**How to check drift.** Compare two independent one-ring states with a swap measurement. Its expectation is $P=\mathrm{Tr}(\omega^2)$. For $\rho=I/d$,
$$
\delta\le\sqrt{dP-1}
$$
by Cauchy–Schwarz. The swap itself requires additional joint control on two local copies, and the dimension must be known. See [Ekert et al. on direct state functionals](https://arxiv.org/abs/quant-ph/0203016). A stable-looking visible marginal cannot certify stationarity of ignored active memory.

## 4. A short-lived complete reversal that the timer can miss

Fix a positive inspection horizon, in units where $T=1$. A finite chain has $k^2$ launch labels, a common forward delay line, a marked stage and an absorbing stage. Conditional on launch, arrival at the marked stage requires $k$ exponential transitions of rate $r=k/(1-k^{-1/4})$. Its residence has rate $a=k^{1/8}$. Use $k-1$ intermediate labels. Attach a real bit with turn $R$ to each label. A transition transports the bit unchanged except at entrance to and exit from the marked stage, where it applies $Z$. In channel notation each transition has jump $\sqrt{\gamma}|j\rangle\langle i|\otimes V$ in the conventional dissipator $`D^*xD-\{D^*D,x\}/2`$, with $V=Z$ or $I$. This is a finite continuous Markov dynamics on real matrices. The turn is the identity on labels tensored with $R$.

The maximally mixed reset starts on a launch label with probability $k^2/(k^2+k+1)$. From launch, the loss is twice the probability of being marked. Indeed the jump histories contribute according to their classical probabilities and only an odd number of flips reverses the turn. The entrance time has mean $1-k^{-1/4}$ and standard deviation of order $k^{-1/2}$. With probability tending to one the bit has entered by time one but has not left, since the typical residence $k^{-1/8}$ dominates the lead time. The loss at one tends to two. At every fixed other time the marked probability tends to zero. The two-ring average tends to zero by bounded convergence. The reset drift tends to two because the one-ring state has vanishing launch mass.

Thus one cannot lower the coefficient of $\delta$ below one uniformly in dimension even by replacing the multiplier on $A$ by an arbitrarily large fixed finite constant. More generally, for any fixed wait law choose a reversal time in the window that is not one of its atoms. Rescale this construction to that time. Without stationarity, a dimension bound or another safeguard no finite average-to-peak multiplier works for the entire class.

[The calculation](motion.py) evaluates the launch probabilities from the waiting law. Its largest examples are analytic evaluations of finite models, not simulations allocating trillions of states.

## 5. Finite data

For a fixed trial plan with $m$ binary means in $[-1,1]$, each from $n$ independent repetitions, simultaneous half-width $\sqrt{2\log(2m/\alpha)/n}$ has failure probability at most $\alpha$ by [Hoeffding's inequality](https://www.tandfonline.com/doi/abs/10.1080/01621459.1963.10500830) and a union bound. The signed trial product counts as one binary variable. Use a lower bound strictly above zero on the idle mean before forming a ratio, minimize the ratio over the endpoint combinations of the two intervals and use an upper bound on the one-ring purity if needed. Intersect the resulting loss bound with its physical range. Empty feasible intervals challenge the assumptions or the error budget. An interval covering zero idle signal leaves this test inconclusive. Roundoff, hardware calibration and independence errors are separate. No hardware data enter these results.
