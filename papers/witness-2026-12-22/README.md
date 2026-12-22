# Can an observer tell which law is running?

**Daniel John Murray · The Bounded Observer · 22 December 2026 · Working paper following R13**

[Compare the machines](https://thantiklermcirony.github.io/bounded-observer/records.html#witness) · [Combined result](WitnessLaw.lean#L56) · [Read the assumptions](WitnessLaw.lean#L9) · [Reproduce](Checks.md) · [Previous paper](../records-2026-12-22/read/Inside-Relay/README.md)

**Two machines have the same list of energy levels. Every equilibrium measurement on fewer than all of their bits agrees. Prepare a specific input, let them run and read just one bit. One machine says yes with certainty. The other says no with certainty.** This is an exact finite model. It has no experimental data.

The previous paper showed why the price of a record need not determine the interaction that writes it. Here we ask a different question. Given a proposed interaction, what observations would certify or rule it out? We derive two tests in the same matrix representation as the original return law. One uses a second moment and an overlap. The other uses entropy and the mean cost of the proposal. Each has an explicit error bound. Neither guarantees that the observer has the required operations.

## 1. What is given

Use the [return law](../records-2026-12-22/collection/One-Proof/InsideKernel/Law.lean#L107) and the resulting finite representation $Q$ with $f(x)=\mathrm{Tr}(Q(x))$. Form a positive mark from an available word $z$. Put $`A=zz^*`$ and suppose $f(A)\ne0$. In its eigenbasis assume the normalized mark is faithful, so

$$
\rho=Q(A)/f(A)=\mathrm{diag}(p_i),\qquad p_i>0,\qquad \sum_i p_i=1.
$$

In these coordinates the physical generator is assumed diagonal. The [ordering condition](../records-2026-12-22/collection/Inside-Odds/QuietOdds.lean) rules out reversals of probability and energy order for the specified repeated histories. With a strictly ordered pair this gives $H=dI-c\log\rho$ with $c>0$. It does not determine the conversion factor $c$, the time origin, the preferred mark or which operations exist. Fix the same time calibration, ports and preparations throughout. Work in units with $\hbar=1$.

A candidate in the same physical coordinates has normalized mark $\sigma=U^\dagger\mathrm{diag}(q_j)U$, where $U$ is unitary and $q$ is strictly positive with sum one. This allows different eigenvectors. Put $K=-\log\sigma$. The proposed generator is $dI+cK$. We compare the actual and proposed generators in these fixed coordinates. A simultaneous change of basis leaves the tests unchanged.

## 2. What an observer actually measures

For a word $x$ the real part of $f(Ax)/f(A)$ is the expectation of the real part of $Q(x)$ in the mark. An operator $B=bI+\sum_l a_l Q(x_l)$ with known real coefficients has a measurable real expectation $m(B)$ if those words can be read. The repeated return $f(A^2)/f(A)^2$ yields $\mathrm{Tr}(\rho^2)$. These are [matrix identities](EchoMean.lean). A sum of many words can be expensive. A scalar score is not a promise of a single physical shot.

| Available quantities | Score | When the test can be used |
|---|---|---|
| Repeated return, proposed spectrum and mixed expectation | $\Delta=\mathrm{Tr}(\rho^2)+\sum_j q_j^2-2m(\sigma)$ | The proposed mark can be synthesized or measured. |
| Entropy and proposed mean cost | $D=m(K)-S(\rho)$ | The cost is accessible and the entropy is independently known or bounded. |

Here $S(\rho)=-\sum_i p_i\log p_i$ uses natural logarithms. The return ratios at order $k$ give $\sum_i p_i^k$. In exact arithmetic the first $n$ power sums determine the characteristic polynomial by Newton identities and hence the entropy. Numerical stability of that route is a separate issue. Only the moment identity is formalized here.

Write $w_{ij}=|U_{ji}|^2$, $x_{ij}=\log p_i-\log q_j$ and $g(x)=x+\exp(-x)-1$. Each row and column of $w$ sums to one. Expanding both scores gives

$$
\Delta=\sum_{ij} w_{ij}(p_i-q_j)^2,\qquad D=\sum_{ij}p_i w_{ij}g(x_{ij}).
$$

Since $g$ is nonnegative with its unique zero at zero, either score vanishes exactly when $p_i=q_j$ for every nonzero overlap. This is equivalent to $U\mathrm{diag}(-\log p)=\mathrm{diag}(-\log q)U$. It permits rotations within degenerate levels. Under the generator assumptions this gives identical steps at **every** time. See [the overlap proof](WeightTest.lean), [the square test](SquareRead.lean) and [the evolution](ClockRisk.lean). An inaccessible test leaves the candidate undecided.

## 3. How far can the wrong clock drift?

For $s=ct$ let $R$ be the squared Hilbert–Schmidt distance of the two evolutions acting on $\sqrt{\rho}$, after dropping their common phase.

```math
R=\|(\rho^{is}-\sigma^{is})\sqrt{\rho}\|_2^2
 =\sum_{ij}p_i w_{ij}\,4\sin^2(sx_{ij}/2).
```

This weights amplitudes by the actual mark. It does not bound every specially prepared input with the same constants. In particular it is not a worst-case channel distance. The [combined theorem](WitnessLaw.lean#L26) supplies both inequalities, each under its own access assumption.

$$
R\le 2(s^2+|s|)D,\qquad R^2\le (2+2|s|)^2 n\Delta.
$$

For the [first bound](PhaseBudget.lean), $x^2\le(2+|x|)g(x)$. For $x\ge0$ differentiate $x-2+(x+2)e^{-x}$ and use $1+x\le e^x$. For $x\le0$ use $2g(x)\ge x^2$ by the same exponential inequality and integration. The chord $h=2|\sin(sx/2)|$ satisfies $h\le2$ and $h\le|sx|$. Thus $h^2|x|\le2|s|x^2$ and $h^2\le s^2 x^2$. Multiply the first display inequality for $x^2$ by $h^2$ and cancel $x^2$ when nonzero.

For the [second bound](NoiseFloor.lean), $q\log(p/q)\le p-q$ when $p\ge q$. Split $p h$ into $(p-q)h+q h$ and use both chord bounds. For $p\le q$ apply the logarithm inequality in the other direction. Together these give

$$
p h^2\le (2+2|s|)|p-q|+2(p-q).
$$

The signed term cancels on summing with weights $w$. Weighted Cauchy–Schwarz gives the stated factor of $n$. No numerical lower bound on a positive eigenvalue enters either estimate. If a certified interval contains the true score, use its upper endpoint for a bound and its strictly positive lower endpoint to reject exact agreement. An entirely negative interval contradicts the measurement model or uncertainty budget.

## 4. A family that hides from every smaller equilibrium measurement

For $N\ge2$ bits let $n=2^N$, $P=Z^{\otimes N}$ and $g_0=(\log 3)/2$. Take the two generators $H_\pm=\pm g_0P$ in units $c=1$. Their faithful equilibrium marks are

$$
\rho_\pm=(I\mp P/2)/n.
$$

The energy lists and entropies agree. Tracing out any one bit kills the product term because $\mathrm{Tr}(Z)=0$. Every proper reduced equilibrium state is maximally mixed. The two marks differ by $-P/n$, giving $\Delta=1/n$ and $D=g_0$. The sign of the global parity expectation distinguishes them immediately if that experiment is available.

Prepare the first bit in the equal positive superposition and all others in zero. At $t=\pi/(4g_0)$ the first bit has rotated into opposite eigenstates of $Y$. A single positive-$`Y`$ test gives probabilities 1 and 0. At the same time $R=2$ for every size. Thus no bound on $R$ that depends only on $\Delta$ and fixed time, and tends to zero with $\Delta$, can hold uniformly in dimension. The entropy bound escapes this obstruction.

This example deliberately allows a full $N$-body interaction. It places no such obstruction on all bounded-range models. It also requires fresh preparations and a known phase reference. Even perfect knowledge of all proper equilibrium marginals differs from the ability to intervene. The calculation is a written proof with [independent matrix checks](compare.py) and a [transcript](results.txt). The parity family is outside the Lean theorem.

## 5. Interpretation and prior mathematics

The first score is squared Hilbert–Schmidt distance and the second is quantum relative entropy. The overlap construction is standard. See [Androulakis and John on quantum divergences and Nussbaum–Szkoła distributions](https://arxiv.org/abs/2308.02929). [Chen and coauthors](https://arxiv.org/abs/1010.2739) discuss structural assumptions connecting local Hamiltonians and marginals. [Connes and Rovelli](https://arxiv.org/abs/gr-qc/9406019) propose the thermal time hypothesis. Identifying a modular flow with physical time requires extra input here too.

The programme-specific result connects return readings to a conditional generator test and explicit bounds on its time evolution in the same finite representation. We claim no priority for the underlying distances or general techniques. The question left open is which physical mark, accessible words and ordering principle an actual observer can obtain without assuming the desired interaction. That is where uniqueness of the dynamics still has to be earned.
