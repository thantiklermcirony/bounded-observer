# When does independent corroboration change what is possible?

**Daniel John Murray · Bounded Observer R536 · Conditional paper theorem**  
[Examples and checks](many.py) · [Transcript](many.txt) · [Formal arithmetic](Copies.lean)

Suppose several instruments carry records of the same unknown age. Can a finite number of them, read together, tell which side of an event they are on with a finite total number of expected mistakes over all ages? In the model below there is an exact answer. It depends on the rate at which distant records lose their resemblance. A count of instruments alone gives no answer.

## 1. The assumptions

A state $\rho_n$ is available at each integer offset $n$ from the event. These are trace-one positive trace-class operators on a common separable Hilbert space, possibly mixed. Put

```math
 F(\rho,\sigma)=\|\sqrt\rho\sqrt\sigma\|_1.
```

This is root fidelity. Assume only that $F(\rho_n,\rho_{n+j})=c_j$ depends on the lag $j$ for $j>0$. A common unitary orbit suffices. The states and step can be given without coordinates for a background space.

There are $k$ conditionally independent, identical preparations $\rho_n^{\otimes k}$ for each age. A joint effect $0\le X\le I$ can be chosen once. Its output one reports $n\ge0$. It cannot depend on the unknown $n$. Count the sum $E_k(X)$ of its error probabilities over all integer ages, each tested separately. Write $`E_k^*=\inf_X E_k(X)`$. This is the cost of [Spectra](Spectra.md), now for mixed states and parallel preparations. Access to the joint measurement, the event, and conditional independence are inputs. No cloning operation on an unknown quantum state is assumed.

**Theorem.** There exists a finite $k$ with $`E_k^*<\infty`$ if and only if there are constants $C<\infty$, $\alpha>0$ such that

$$
 c_j\le C j^{-\alpha}\qquad(j\ge1).
$$

More precisely, for each $k$,

```math
 \sup_{j\ge1} j\big(1-\sqrt{1-c_j^{2k}}\big)
 \ \le\ E_k^*\ \le\ \sum_{j\ge1} j c_j^k.
```

The infimum is attained when finite. The bounds need not give the smallest successful $k$.

## 2. Proof

For normalized states $A,B$ and one effect $X$ let $a=\mathrm{Tr}(AX)$ and $b=\mathrm{Tr}(B(I-X))$. Split $\sqrt A\sqrt B$ by inserting $X+(I-X)$. The trace norm triangle inequality and the Hilbert–Schmidt product bound give

$$
 F(A,B)\le\sqrt{a(1-b)}+\sqrt{(1-a)b}
 \le \sqrt{(a+b)(2-a-b)}
$$

by ordinary Cauchy–Schwarz. Hence $a+b\ge1-\sqrt{1-F(A,B)^2}\ge F(A,B)^2/2$. Root fidelity multiplies over tensor products by the singular-value product rule. For a fixed lag $j$, the $j$ disjoint pairs $(i-j,i)$ for $`0\le i<j`$ cross the event. Adding their bounds gives the lower inequality. Thus $`c_j\le(2E_k^*/j)^{1/(2k)}`$ whenever the cost is finite.

For a finite window sum the negative-age product states into $A$ and the nonnegative ones into $B$. The minimum error is

```math
 \tfrac12\big(\mathrm{Tr}(A+B)-\|A-B\|_1\big)
 \ \le\ \mathrm{Tr}\,\sqrt A\sqrt B\ \le\ F(A,B),
```

extending the definition homogeneously to unnormalized operators. The equality with the minimum follows by projecting onto the positive part of $B-A$. For the first inequality let $T=\sqrt A-\sqrt B$ and $D=\mathrm{sign}(T)$. Then

```math
 \|A-B\|_1\ge\mathrm{Tr}\,D(A-B)
 =\mathrm{Tr}|T|(\sqrt A+\sqrt B)\ge\mathrm{Tr}\,T^2 .
```

Use $A-B=\sqrt A T+T\sqrt B$ and evaluate the last trace in an eigenbasis of $T$. The sum of the two nonnegative expectations dominates their absolute difference on each eigenvector. This proves the inequality directly. For related wider testing bounds see [Audenaert et al.](https://arxiv.org/abs/quant-ph/0610027).

Factor $`A=LL^*`$ where $L$ is the block row of the individual square roots on the negative side, and $`B=RR^*`$ on the other. Polar decomposition gives $`F(A,B)=\|L^* R\|_1`$ because the extra partial isometries preserve the nonzero singular values. The trace norm is at most the sum of the trace norms of its blocks. Each block contributes $c_j^k$ and at most $j$ blocks have lag $j$. This proves the upper bound on every finite window. If the series is finite, compactness of effects in weak operator topology gives one effect attaining the limit of the nested window minima. Indeed traces against trace-class inputs are continuous there on the bounded set of effects by finite rank approximation. The same compactness proves attainment of any finite infimum here.

When $c_j\le C j^{-\alpha}$ the series converges as soon as $\alpha k>2$. This proves the converse. In a window $`-N\le n<N`$ use $\min(j,2N-j)$ in place of $j$ on both sides for $1\le j<2N$. The [numerics](many.txt) include 45 tests with noncommuting mixed inputs. [Copies.lean](Copies.lean) verifies the weaker scalar pair estimate, the sum across the cut, the finite budget implication and the recurrence contradiction. The trace arguments and limit are on paper.

## 3. Exact threshold examples and asymptotics for pure states

Suppose $\psi_n=U^n\psi$ and write $a_j=\langle\psi,U^j\psi\rangle$, so $c_j=|a_j|$. The spectrum of the parallel launch under the tensor product step has moments $a_j^k$. If the polynomial bound holds, every $c_j<1$. Indeed equality would imply a phase return, repeated at all multiples of $j$. For large $k$, $\sum_{j>0} c_j^k$ is finite and tends to zero by dominated convergence. Thus the density $f_k$ of the spectral measure exists and converges uniformly to one by the absolutely convergent Fourier series. For $\alpha k>1$ the weighted sum $D(f_k)=2\sum_{j>0}j c_j^{2k}$ is finite, with $D$ as in [Optimal](Optimal.md). For all sufficiently large $k$, $f_k$ is bounded away from zero. The square root then also has finite energy.

Unless all the overlaps vanish, let $r=\max_{j>0}c_j>0$ and $`J=\{j:c_j=r\}`$. This maximum is attained at finitely many lags. With $S_k$ the minimum under global monotonicity on the cyclic space, we have

```math
 E_k^*\sim S_k\sim \tfrac12\sum_{j>0}j c_j^{2k}
 \sim \tfrac12\Big(\sum_{j\in J}j\Big)r^{2k}
 \qquad(k\to\infty).
```

Indeed in the chord integral $D(\sqrt{f_k})$ the squared denominator from taking square roots tends uniformly to four. By the pointwise comparison in [Optimal](Optimal.md), the ratio of the Jensen–Shannon density to the squared difference of square roots tends uniformly to one near $(1,1)$ off the diagonal. This gives the first two equivalents. For the last, divide by $r^{2k}$ and dominate by the corresponding summable sequence at one sufficiently large $k$. When every overlap vanishes the ages are orthogonal and both errors are zero already.

**An exact three-record threshold.** Set $u=2^{-1/4}$, $B=(u^{-1}-1)/4$. Use multiplication by $z$ in $L^2(fm)$ and launch the constant one, with

$$
 f(e^{i\theta})=1+2\sum_{m=1}^\infty B u^m\cos(2^m\theta).
$$

The series is uniformly absolutely convergent and $1/2\le f\le3/2$. For $k$ independent launches the nonzero positive-lag moments are $(Bu^m)^k$ at $2^m$. The same bounds on $f_k$ hold. On this interval taking a square root is bi-Lipschitz, so $D(\sqrt{f_k})$ is finite exactly when $D(f_k)$ is. The latter is

$$
 2B^{2k}\sum_{m\ge1}(2u^{2k})^m.
$$

At one record the terms grow, at two they are constant and at three they decay geometrically. By the spectral criterion this holds for **both** the unrestricted and the globally monotone reader. Replacing $u$ by $2^{-1/(2(h-1))}$ and adjusting $B$ gives first success at any chosen integer $h\ge2$. Three has no universal significance.

**Divergence can hide for a very long time.** The pair lower bound is finite for any one separation. In the two-record case the sum of the first 64 terms of the density energy is only about $0.000641$, even though the full sum diverges. The last of those terms is at delay $2^{64}$. Small observed error over a finite window is weak evidence of permanence.

**Failure even without exact recurrence.** In the same construction take coefficients $b_m=1/(8m^2)$ instead of $Bu^m$. Since $2\sum b_m<1/2$, the density stays positive and bounded. The overlaps tend to zero but $2^m b_m^{2k}$ is unbounded for every finite $k$. No finite number of records succeeds.

## 4. What agreement does and does not add

A physical channel turning one existing record into several reports can never improve the unrestricted optimum if that channel is independent of the unknown age. Pull any proposed joint measurement back through the adjoint channel to obtain an effect with exactly the same probabilities on the original. If one report retains the original record, equality follows by reading it. Perfectly correlated reports may be valuable for access or resilience, but the mere count of reports cannot buy the independence used in the theorem.

In one finite whole with a repeated reversible step, arbitrarily late near-returns give large $c_j$ infinitely often. The lower bound then rules out a finite total for any fixed finite number of parallel observers. This links the result directly to [the recurrence proof](Period.md). A finite-lived observer, a changed cost, a fresh environment or a signal that genuinely travels to new degrees of freedom changes the question. A world allowing an arbitrary number of useful independent preparations and the controls to compare them is itself a physical assumption. The next test is to put their preparation and their memory in the same closed dynamics.
