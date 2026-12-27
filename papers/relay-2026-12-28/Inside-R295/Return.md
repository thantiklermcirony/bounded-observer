# Four return times from one preparation

Daniel John Murray · Bounded Observer · R295 · 27 December 2026 UTC

[Guide](README.md) · [Width threshold](Threshold.md) · [Spectral weight](Mass.md) · [Trial design](Trial.md) · [Examples](returns.py) · [Lean](Record.lean)

The earlier clock required uniform sampling over hidden levels. Now start anywhere inside one known subspace. At delays $T,3T/2,2T,3T$ ask only whether the system has returned to it. There is no assumption that the system is a clock, that the positions form a cycle, or that a particular spatial distance matters.

**Result.** With spectral width at most $2\pi$ in tick units, if the integer-time returns all vanish, at least **1.07233%** must return at $3T/2$. Even if no returns are specified in advance, at least one of the four probabilities must be at least **0.19013%**. Both bounds are sharp. We derive the exact tradeoff and the sampling proportions which make a single pooled test optimal.

## 1. Measurement assumptions

Use a common time-independent finite Hermitian generator $K=HT/\hbar$. Prepare any fixed state $\rho$ supported in the subspace of an orthogonal projector $P$. Repeat the preparation afresh for each inspection. The same projector gives the return probability

$$
 p_j=\mathrm{Tr}(P e^{-ijK}\rho e^{ijK}).
$$

It suffices that the spectral measure of $K$ in $\rho$ be supported in a closed interval of length $2\pi$. Unoccupied levels may lie elsewhere. Subtract the midpoint of that interval from $K$ to choose a phase convention. It leaves $p_j$ unchanged. If $E$ is the centered spectral value in this preparation, then

$$
 m_j=\mathbb E\cos(jE),\qquad
 |m_j|\le|\mathrm{Tr}(\rho e^{-ijK})|\le\sqrt{p_j}.
$$

The last step is Hilbert–Schmidt Cauchy–Schwarz on $\sqrt\rho$ and $P e^{-ijK}\sqrt\rho$. For a pure preparation tested against its own ray that second inequality is equality. A preparation with symmetric spectral weights has real amplitudes. These two properties will attain the bounds.

## 2. Exact conditional minimum

Suppose $p_1,p_2,p_3\le t^2$. Write

$$
 F(t)=\frac{1-5t^2+\sqrt2(1-t)^{3/2}(3t-1)}{4(1-2t)}.
$$

For $0\le t\le1/10$ the least possible $p_{3/2}$ is $[\max(0,-F(t))]^2$. For all larger caps the minimum remains zero. The first zero occurs at $t\simeq0.075691757238$, the unique root in $(0,0.1)$ of $9t^4-16t^3+38t^2-16t+1$. This follows by squaring with both sides nonnegative on the interval. The polynomial is strictly decreasing there. At $t=0$ the minimum is $(\sqrt2-1)^2/16$. At $t=0.02$, integer probabilities at most 0.04% still force at least 0.5769% at the intervening time.

### Upper bound on the signed amplitude

Put $u=\cos E$, $x=\cos(E/2)=\sqrt{(1+u)/2}$. Then $f(u)=\cos(3E/2)=(2u-1)x$. For $`-1<u<1`$,

$$
 s(u)=\frac{(1+u)/2-f(u)}{1-u^2}=\frac3{4x}+\frac1{4(1+x)} .
$$

This function is decreasing and strictly convex, as each term is decreasing convex in the increasing concave variable $x$. At $v=t/(1-t)$ use its tangent of slope $d=s'(v)$. For $b=\sqrt{(1+v)/2}$ the slope is $-(3/b^2+1/(1+b)^2)/(16b)$. The cubic

$$
 Q(u)=(1+u)/2-(1-u^2)\big(s(v)+d(u-v)\big)
$$

majorizes $f$ with equality exactly at $-1,v,1$, including the endpoints by continuity. [Lean](Record.lean) proves the factorization and majorization directly in $x$, and the resulting finite weighted moment inequality.

Expand $Q$ using $T_j(\cos E)=\cos(jE)$ as $c_0+c_1T_1+c_2T_2+c_3T_3$. Then

$$
 c_2=(s(v)-vd)/2,\quad c_0=1/2-c_2,\quad c_1=1/2-d/4,\quad c_3=d/4.
$$

The three nonconstant signs are positive, positive, negative. Thus $m_{3/2}\le c_0+(c_1+c_2-c_3)t$. The next construction evaluates this upper bound as $F(t)$.

### Equality and the transition to zero

Place probability at the three values of $u$ given below.

| Value of $u$ | Weight |
|---|---|
| $-1$ | $(1-t^2)/4$ |
| $v=t/(1-t)$ | $(1-t)^3/(2(1-2t))$ |
| $1$ | $(1-5t^2)/(4(1-2t))$ |

These nonnegative weights sum to one and give $(m_1,m_2,m_3)=(t,t,-t)$ by substitution. On their support $Q=f$, with expectation $F(t)$. In fact this calculation for the signed maximum extends to $t=1/\sqrt5$. For the probability minimum it suffices to go as far as the first zero. Split the mass at each $u<1$ equally between energies $\pm\arccos u$. Use a diagonal generator on the resulting five levels, a pure state with square roots of these weights as coefficients, and its own return projector. If $F(t)\le0$, the construction attains the forced probability. At larger caps retain the first zero construction.

## 3. If the hardest time is unknown

Let $t_0$ be the unique root in $(0,0.1)$ of

$$
 9t_0^3+47t_0^2-25t_0+1=0 .
$$

Numerically $t_0\simeq0.04360436721467$. Squaring $F(t)=-t$ gives the cubic times $(2t-1)(1+t)$. Both sides of the unsquared radical equation have the required sign throughout the interval. The cubic is strictly decreasing there. Use the preceding coefficients evaluated at $t_0$ and take weights $w$ proportional to $(c_1,1,c_2,-c_3)$ in the delay order $1,3/2,2,3$. They are approximately

$$
 (0.26684616,\ 0.42270330,\ 0.25495602,\ 0.05549451).
$$

The majorant and $F(t_0)=-t_0$ give $\sum_j w_j\sqrt{p_j}\ge t_0$. Therefore

$$
 \max_j p_j\ge\sum_j w_j p_j\ge t_0^2\simeq0.00190134084019 .
$$

The five-level example at $t=t_0$ gives $p_j=t_0^2$ at all four times. No sampling distribution on these four delays can have a higher guaranteed return probability. This is a minimax statement for sampling one delay and counting returns. It makes no claim about general joint quantum measurements.

**What equality tells the observer.** Equality in the maximum forces equality in each step, since all weights are positive. Strict contact of the cubic confines the occupied centered spectrum to $0,\pm\arccos v,\pm\pi$. The three cosine moments and normalization give the displayed weights. All four amplitudes must be real in the centered convention, because the real parts saturate their magnitude bounds. The sine moment at one balances the interior pair. The sine moment at $3/2$ then balances the endpoints. Thus all five distinct occupied energies and their weights are determined up to the choice of energy origin. Internal degeneracy and unused levels are free.

## 4. Scope and prior ideas

The same state may include inaccessible memory. A duration-dependent controller, a different initial state at different delays, loss miscounted as absence, or extra interventions require separate analysis. The measurement can reject a bandwidth model without determining which hidden mechanism produced a departure.

The approach belongs to established work on extremal moments and quantum evolution. Compare [Dette and Schorning on moment representations](https://arxiv.org/abs/1306.4872), [Thomann on orthogonal evolution](https://arxiv.org/abs/0810.1183), [Margolus on distinct states](https://arxiv.org/abs/2111.00297), and [Chau and Zeng on speed limits](https://arxiv.org/abs/2310.08813). These references provide context. No priority claim is made for the four-delay optimization or the associated certificates.
