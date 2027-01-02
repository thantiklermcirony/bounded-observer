# Which interaction keeps a finite observer supplied?

**Bounded Observer R584 · Conditional selection theorem and finite checks**  
[Repeated transfer](../Draft-R583/Repeat.md) · [Port control](../Draft-R583/Pool.md) · [Earlier energy bound](../Draft-R583/Edge.md) · [Calculation](pressure.py) · [Results](pressure.txt)

Imagine an instrument that gets a fresh cartridge each time it attempts to write. It pays for a clock interval, a prepared cartridge and a load. An external source pays it back when the exposed switch empties. If the reserve runs out, the instrument stops. Which interaction would let it keep going?

**There are three different answers.** The most records per unit of energy come from a particular imperfect transfer. When successful writes earn a surplus, longer life calls for a more reliable transfer. Even that choice falls short of maximum transfer probability. An exact ceiling is an ideal limit in this model. The distinction survives arbitrary feedback about past success and remaining reserves.

For the example with three ladder levels, hidden odds $r=1/2$ and two-copy work protection, the theoretical ceiling is $6/7$. At a fixed overhead of one unit, energy efficiency picks **75.97%**. At a rebate 25% above the minimum sustainable price, a numerical scan for long life picks about **82.83%**. The analytic ranking of these choices is proved below. At the break-even rebate there is a stronger implication. **Merely lasting much longer than the capacity would support without replenishment forces the predicted record frequencies.** The controller need never know or solve the optimization problem. The pricing assumptions are as important as the quantum mechanics.

## 1. Specify the resources

Use the finite qubit contact of [R583](../Draft-R583/Repeat.md). A faithful stationary state is a product across this cut, with qubit weights proportional to $(1,r)$, $`0<r<1`$, hidden state $\sigma$ and fixed angular Hamiltonian $H$. At rest no cycle of arbitrary joint pulses on the ports of $m\ge2$ independent copies and common forward waits extracts work. The eligibility test is a hard cutoff. For one waiting time $T$ an occupied switch cannot empty $D\ge2$ times in succession on the same interior, reloading after each success. Thus

```math
 B=\langle0|e^{-iTH}|1\rangle,\qquad B^D=0,\qquad
 p=\mathrm{tr}\,\sigma B^\dagger B,\qquad
 C=T\,\mathrm{tr}\,\sigma(H_{11}-H_{00}).
```

Here $H_{bb}=\langle b|H|b\rangle$ is the hidden operator for port state $`b\in\{0,1\}`$. Faithfulness converts a true zero probability to nilpotence. Zero events in a finite sample cannot certify it. The interior can have any finite size, internal correlations and population degeneracies. Define

$$
 A=m-1,\qquad d=1+r,\qquad S_j=\sum_{i=0}^{j-1}r^i,\qquad
 K=S_{D-1}/S_D,\qquad f(y)=\sin^2(y/2).
$$

In a **service round** the instrument chooses one eligible design, pays $c=h+C$ upfront and uses a fresh independent interior with an initially empty port. It flips the port, waits $T$, reads once and gets $b\ge0$ credits if empty. It may change designs on the next round. The parameters $r,D,m,T$, fixed overhead $h>0$ and rebate $b$ stay fixed. The service score counts heralded emptyings. Verifying a specified message has reached another observer would require a separate receiver test.

Energy units are $\hbar/T$. The flip changes the mean system energy by $C$ in these units when implemented ideally and with the drive off at the endpoints. We assume a supplier charges this mean deterministically. It takes the spent assembly and absorbs the fluctuations. The overhead covers the empty preparation, clock, control overhead, readout, renewal and storage costs at a common quoted rate. The rebate draws on a separate source. A physical implementation would have to establish those prices, including any energy recovered on reset, preparation of the stationary interior, memory clearing, work fluctuations, clock accuracy and the cost of selecting a new design. Single-trial work need not equal its mean. A design-dependent reset bill or a shared post-measurement interior changes the model. No energy is claimed to come from bare observation.

## 2. A sharp bound on the available transfer directions

A small first-step probability could mask a large number of weak transitions. The exact cutoff controls even the **weighted rank**. Put $R=\mathrm{supp}(B^\dagger B)$, viewed as a projection, and $`k=\mathrm{tr}\,\sigma R`$. Then

```math
 \boxed{k\le K,\qquad
 \mathrm{tr}\,\sigma\,\mathrm{supp}((B^\dagger)^j B^j)\le S_{D-j}/S_D
 \quad(0\le j\le D).}
```

Stationarity gives $\sigma B=rB\sigma$. The spaces $V_i=\ker B^i$ are invariant under $\sigma$. The map induced by $B$ from $V_{i+1}/V_i$ into $V_i/V_{i-1}$ is injective. On each eigenspace it takes weight $x$ to $rx$. Thus the weights $w_i$ of $V_i\ominus V_{i-1}$ satisfy $rw_{i+1}\le w_i$. The ratio of $w_i$ to $r^{1-i}$ is nonincreasing. Its weighted average on any tail is at most its weighted average over all $D$ places. As the $w_i$ sum to one, the tail after $j$ is bounded by the corresponding normalized geometric tail. This proves the assertions.

## 3. Exactly which interaction maximizes a finite price?

Let $\lambda\ge0$ price a success. Over **all** eligible designs the maximum return before overhead is

$$
 \boxed{\Gamma(\lambda)=\max_{0\le y\le\pi,\ 0\le a\le1/2}
 \left[4\lambda K a(1-a) f(y)- y(A+dKa)\right]
 =\max(\lambda p-C).}
$$

The two parameters on the right of the first maximum have a physical meaning. Set $W=y/T$. Use the geometric hidden weights $r^i/S_D$ for $`0\le i<D`$. The vacuum energy is zero and the full state has energy $(mD-1)W$. On each ordered pair $|1,j-1\rangle,|0,j\rangle$, $`1\le j<D`$, use

```math
 H_j=W\left[(mj-1)I+
 \begin{pmatrix} a&\sqrt{a(1-a)}\\
 \sqrt{a(1-a)}&1-a\end{pmatrix}\right].
```

Every transfer advances a hidden level and the pair splits by $W$. Direct evaluation gives $p=4K a(1-a)f(y)$ and $C=y(A+dKa)$. Across $m$ copies at total count $s$ energies stay within $[ms-m,ms]W$. The reference is constant at each count and decreases with count, proving the work condition. The case $y=0$ gives an idle design.

### Why no larger interior beats this

Use [R583, Pool sections 1–3](../Draft-R583/Pool.md) and [Repeat section 2](../Draft-R583/Repeat.md). The algebra of port histories splits into observed blocks and silent multiplicities. Within each observed block take the reduced stationary product state and drop the separate silent generator. The probabilities of repeated successes, cost and weighted ranks are block averages, since a multiplicity unitary separates during each wait. Nilpotence therefore holds in every block. All subsequent traces can be read as these weighted sums.

In each observed block a hidden eigenvalue $x$ has label $\log_r x$. A full basis vector has label equal to this plus port occupation. The generator preserves labels. Write $l_t,h_t$ for the energy extrema at label $t$, with block index implicit. Let $W$ be the maximum width over all labels and all blocks and $u=TW$. The passive ordering in every block tuple implies $l_{t+1}-h_t\ge AW$ whenever both endpoints are supplied by one hidden label $t$. Put the other $m-1$ copies at the extremes of a widest interval to obtain this inequality.

Choose singular input and output vectors of each nonzero block of $B$ between hidden weights $x$ and $rx$. Index the pairs by $i$. Their squared singular values are $z_i$ and their weights $\alpha_i$ equal $x$ times the observed block probability. Then $\sum\alpha_i=k$ and $\sum\alpha_i z_i=p$. Both vectors of each pair belong to the same full label after putting the input on the occupied port and the output on the empty port.

Split the mean increment at the intervening gaps, as in [Repeat section 3](../Draft-R583/Repeat.md). Write $X_i$ for the mean of $T(H-l_t)$ on occupied input $i$ at its full label $t$, and $Y_i$ for the mean of $T(h_t-H)$ on its empty output. Unused distances from endpoints are nonnegative. Thus

$$
 C\ge A u+\sum_i\alpha_i(X_i+rY_i).
$$

Both spectral distributions are on $[0,u]$. For either one's phase mean $M_0=\mathbb E e^{-ix}$ the transfer probability obeys $z_i\le1-|M_0|^2$. For the occupied input this follows by bounding survival using the orthogonal empty subspace. For the output run the unitary backwards and use the same singular value.

**Scalar step.** For any such distribution with mean $\bar x$,

```math
 \lambda z_i-d\bar x\le
 \max_{0\le y\le\min(u,\pi),\,0\le a\le1/2}
 \{4\lambda a(1-a) f(y)-d y a\}.
```

Maximize $\lambda(1-|M_0|^2)-d\bar x$ on the compact convex hull of $(\cos x,\sin x,x)$. A maximizing distribution must be supported at minima of $`d x+2\lambda\,\mathrm{Re}(\overline{M_0} e^{-ix})`$ by first variation towards a point mass. Its least support point must be zero since translating left preserves phase modulus and lowers cost. No minimum occurs at $x\ge2\pi$ since the same phase occurs earlier. Starting at a minimum at zero, the derivative can be negative on at most one intervening interval in one period. Thus there is at most one further minimum, possibly the interval endpoint. A second support point above $\pi$ can be reflected to $2\pi-x$ at smaller cost, and mass above $1/2$ there can be exchanged with the mass at zero. This proves the scalar step, including its support claim. Compare [Edge section 3](../Draft-R583/Edge.md) and [Hörnedal and Sönnerborn on arbitrary fidelity](https://arxiv.org/abs/2301.10063).

Average the two scalar bounds with weights $1/d,r/d$. The right side is nonnegative. Multiply by $k\le K$ and subtract $A u$. Replacing $u$ by the maximizing $y\le u$ can only improve the upper bound. This proves the displayed maximum.

## 4. Onset, uniqueness and the loss from insisting on perfection

Define $L=A/K+d/2$, $j_0=d^2/16$, and

```math
 x_0=\frac14\left(\sqrt{A/K}+\sqrt{A/K+d}\right)^2,\qquad
 \tan(y_0/2)=y_0,\quad 0<y_0<\pi,\qquad
 \lambda_0=\frac{x_0 y_0}{f(y_0)}.
```

For $y>0$ put $x=\lambda f(y)/y$. Optimizing the quadratic in $a$ gives $a=0$ at $x\le d/4$. Otherwise

$$
 a=\tfrac12(1-d/(4x)),\qquad
 \lambda p-C=Ky(x-L+j_0/x).
$$

This expression is positive exactly when $x>x_0$. The maximum of $f(y)/y$ occurs at $y_0$ because $v(y)=y\cot(y/2)$ decreases from 2 to 0 and crosses 1 there. Below $\lambda_0$ the best action is idle. At $\lambda_0$ a single nonzero pair $(y_0,a_0)$ ties with idle.

Above onset the maximizing pair is unique and satisfies $`y_0<y<\pi`$ and $`0<a<1/2`$. Indeed the positive branch is increasing up to $y_0$. Beyond it, the sign of the derivative is the sign of

$$
 v(y)-\frac{L x-2 j_0}{x^2-j_0}.
$$

The fraction decreases strictly in $x\ge x_0$, since $L>2\sqrt{j_0}$ and $x^2+j_0\ge2x\sqrt{j_0}$. Here $x$ decreases with $y$. The difference starts positive and becomes negative before leaving the positive branch, or by $y=\pi$. This gives a simple, smooth root. In consequence $\Gamma'(\lambda)=p_\lambda$ above onset by differentiating at the maximizing pair. The optimum probability tends to $K$ and the pair tends to $(\pi,1/2)$ as $\lambda$ diverges, since this is the unique maximizer of the probability on the compact parameter set.

**Rigidity.** At any positive optimum equality requires $k=K$, $u=y$ and equality for every active singular pair in both scalar steps. The scalar extremizers have the two endpoint energies with common upper probability $a$ for the input. Every nonzero singular value squared equals $t=4a(1-a)f(y)=p_\lambda/K$. Thus $B/\sqrt t$ in each observed block is a partial isometry. Its rank weight attains $K$ separately in every block. It is still nilpotent and still obeys the same weight shift. [Repeat section 1](../Draft-R583/Repeat.md) applied to this contraction gives a truncated shift with a common multiplicity on each level and geometric state. No spectral nondegeneracy across different ladders is needed.

Equality in the survival bound makes the occupied component of the evolved input parallel to itself. Its empty component is the next ladder vector times $\sqrt t$. The span of the input and its image equals the span of its two spectral components, since their phases differ. This is a reducing pair. This argument also holds in the shift basis, since one can choose the paired singular basis afresh within each hidden population. The unused occupied tops sit at label minima and the unused empty bottoms at maxima. The fixed gaps $AW$ then propagate the energies from each ladder's bottom, giving precisely the table in section 3. Rephase the hidden levels along each ladder to make the couplings positive. The remaining bottom energies and original multiplicities give an additive silent generator. As in [Repeat section 4](../Draft-R583/Repeat.md), the port off-diagonal stationarity equation forces the geometric product with a stationary silent state even across the original blocks. The only freedoms are hidden coordinates and this separate evolution.

An elementary obstruction explains the strict failure of perfect transfer to win at a finite price. At $y=\pi$ move $a=1/2$ down by $\epsilon>0$. The saving in $C$ is $\pi d K\epsilon$ while the fall in $p$ is only $4K\epsilon^2$. Any reward with bounded local slope at the ceiling loses to this trade for sufficiently small $\epsilon$. This comparison concerns smooth value assigned to emptying, with the stated linear cost.

## 5. A genuinely finite reserve

Let $M$ be storage capacity and start full. At each round a policy may use the whole past to choose the next affordable design. If it stops or cannot pay, the trial ends. Otherwise it gets a fresh binary outcome $X$ with conditional success probability $p$ for that design and updates

$$
 R'= \min(M,R-c+b X).
$$

Write $N$ for the number of paid rounds and $Z$ for the number of successes. Each round pays the overhead even on an idle design. No free pauses count as operation. Every policy has finite mean lifetime for every finite $M$. Indeed more than $M/h$ consecutive failures exhaust it, and each conditional failure probability is at least $1-K>0$. Iterating this bound on blocks gives a geometric tail. This also justifies summing bounded conditional drift estimates up to stopping, or first stopping at a deterministic horizon and passing to the limit.

### The break-even threshold

There is one price $e$ above onset solving $\Gamma(e)=h$. The increasing branch runs continuously from zero to infinity. Equivalently $e=\min_{p>0}c/p$ by the support inequality. Let $`p_*`$ be the unique probability maximizing $e p-C$, $`c_*=e p_*`$. This design minimizes gross cost per success. Higher fixed preparation overhead pushes it towards the saturated ladder in the limit $h\to\infty$.

| Rebate per success | Maximum expected rounds as $M$ grows |
|---|---|
| $`b<e`$ | $M/[h-\Gamma(b)]+O(1)$ |
| $b=e$ | $`(1+o(1))M^2/[b^2p_*(1-p_*)]`$ |
| $b>e$ | $`\Theta(\exp(\theta_*M))`$ |

The maxima here mean suprema over policies, allowing changes at every round. A fixed design realizes the leading behavior in each row.

**Below threshold.** The smallest possible mean draw is $\delta=h-\Gamma(b)>0$. Spill at the upper cap only increases the draw. Summing gives $\mathbb E N\le M/\delta$. For a fixed minimum-draw design run until unaffordable, terminal reserves are bounded by $c$. Its expected total spill is bounded independently of $M$. Indeed the cumulative spill is the running positive maximum of the unrestricted partial sums of $bX-c$, by induction starting full. Since the increments have negative mean, for small $\alpha>0$ their exponential moment at $\alpha$ is some $\rho<1$. The probability this maximum exceeds $s>0$ is at most $e^{-\alpha s}\sum_{n\ge1}\rho^n$ by a union bound. Integrate to get the spill bound, proving sharpness.

For low rebate an idle design can maximize longevity. To count records instead, $c\ge e p$ gives $(e-b)\mathbb E Z\le M$. The efficient fixed design attains $M/(e-b)+O(1)$ by the same spill argument. Prolonging operation and producing records are distinct objectives.

**At threshold.** Use deficit $D_0=M-R$ here, unrelated to the cutoff $D$. Its next value is $`(D_0+c-bX)_+`$. Put $`s^2=b^2p_*(1-p_*)`$ and $\Delta=c-bp\ge0$. For $L'\ge b$ the function $V(x)=x^2+L'x$ is nonpositive on $[-b,0]$. Clipping there increases $V$. Thus the conditional increment of $V$ is at least

$$
 (2D_0+L')\Delta+\mathbb E[(c-bX)^2\mid\text{past}].
$$

Uniformly in the design this is at least $s^2-o(1)$ as $L'\to\infty$. Otherwise some sequence would have $\Delta\to0$ with a smaller limiting second moment. The inequalities $\Gamma(b\pm \xi)\ge h-\Delta\pm \xi p$ and differentiability at $b=e$ force $`p\to p_*`$ and hence $`c\to c_*`$. The second moments then converge to $s^2$. Taking $L'=\sqrt M$ for large $M$ and using $V\le M^2+L'M$ gives the upper bound. For the fixed efficient design $\Delta=0$ and clipping only decreases the square, so the expected increment of $D_0^2$ is at most $s^2$. At stopping the deficit exceeds $`M-c_*`$. This gives the matching lower bound.

**Above threshold.** For each design set

$$
 Q_\theta=e^{\theta c}(1-p+p e^{-\theta b}).
$$

The exponential in this formula uses Euler’s number, distinct from the break-even price $e$. A design with positive mean gain has a unique strictly positive root $Q_\theta=1$ by strict convexity and the positive chance of a loss. Give other designs root zero. Let $`\theta_*`$ be the largest root. It is positive and at most $-\log(1-K)/h$.

It suffices to search the compact ladder family in section 3. Indeed write $z=1-e^{-\theta b}$ and $F(p)=-\log(1-zp)$. Maximizing $-\log Q_\theta=F(p)-\theta c$ can be done within that family. At any candidate take the tangent to the convex $F$ at its own $p$. Maximizing this tangent minus $\theta c$ is the linear problem with $\lambda=F'(p)/\theta$. The maximizing ladder does at least as well for the original objective because the tangent is a lower bound. Compactness now gives attainment at the largest positive root, and for each $`\theta>\theta_*`$ every design has $Q_\theta\ge1+\eta$ for a common $\eta>0$.

The exact exponential order is uniform even against feedback. Fix $`\theta=\theta_*`$, so every design has $Q_\theta\ge1$. Set

$$
 a_0=\theta e^{-\theta b}/2,\qquad
 W(R)=e^{-\theta R}+a_0 e^{-\theta M}R .
$$

The derivative is strictly negative up to $M+b$, the highest reserve possible before spill. Therefore spill only increases $W$. On $[0,M]$ the function lies between zero and one. With $J=c-bX$ a single paid round increases $W$ in conditional expectation by at least

$$
 e^{-\theta R}(Q_\theta-1)-a_0 e^{-\theta M}\mathbb E[J\mid\mathrm{past}]
 \ \ge\ e^{-\theta M}\big[Q_\theta-1-a_0(c-bp)\big].
$$

The bracket equals

$$
 (1-a_0/\theta)(Q_\theta-1)
 + (a_0/\theta)\mathbb E[e^{\theta J}-1-\theta J\mid\mathrm{past}].
$$

All contributions are nonnegative. With probability at least $1-K$ the round fails and $J=c\ge h$. Hence the bracket is at least
$\eta_0=(a_0/\theta)(1-K)(e^{\theta h}-1-\theta h)>0$.
Sum the conditional increments up to stopping to obtain $\mathbb E N\le e^{\theta M}/\eta_0$.

For a fixed optimal design at $`\theta_*`$ the unclipped exponential alone has zero mean change. Spill increases it by at most $`e^{-\theta_* M}`$ per round. At stopping $`R<c`$, so $`\mathbb E N\ge e^{\theta_*(M-c)}-1`$. The lower and upper bounds now differ only by constant factors for large $M$.

**A strict ranking.** Every fixed design attaining this exponent has probability $`p_*<p<K`$. At $`\theta_*`$ it maximizes $F(p)/c$ with value $`\theta_*`$. The function $F(p)/p$ is strictly increasing for $p>0$, whereas $p/c$ is maximal at $`p_*`$. Smaller probabilities therefore lose. At $`p_*`$ slightly increasing $a$ raises $p$ to first order and changes $p/c$ only to second order because its optimum is interior. The product improves. The endpoint $K$ loses by section 4 since $F'(K)$ is finite. Thus even when long life favors a more reliable design than the cheapest per success, a finite resource incentive does not select the exact transfer ceiling.

## 6. Predict a different experiment from a nearly efficient design

The instrument in service uses fresh cartridges. We can test the inferred interaction by running several loads on **one retained cartridge**. For any price $\lambda>\lambda_0$ write $t=p_\lambda/K$ and let $`s_j=\mathrm{tr}\,\sigma(B^\dagger)^jB^j`$. At an exact return optimum,

$$
 \boxed{s_j=t^j S_{D-j}/S_D,\qquad 0\le j\le D.}
$$

Each success advances one level with probability $t$ unless already at the top. The probability of starting low enough for $j$ successes is $S_{D-j}/S_D$. This prediction includes the economic optimum at $\lambda=e$. Its discrepancy can be bounded without a dimension limit.

Assume $\Gamma(\lambda)-(\lambda p-C)\le\epsilon$. For $0<\xi<\lambda-\lambda_0$ put

```math
 H_\xi=\max_{\pm}[\Gamma(\lambda\pm\xi)-\Gamma(\lambda)\mp\xi p_\lambda],
 \quad \delta=\mathrm{tr}\,\sigma |B^\dagger B-t R|,
 \quad A_j=\sum_{i=0}^{j-1}r^{-i}.
```

Here $R$ again denotes the input support projector from section 2. Then

$$
 K-k\le K\epsilon/\Gamma(\lambda),\qquad
 \delta\le(\epsilon+H_\xi)/\xi,
$$

$$
 \left|s_j-t^j S_{D-j}/S_D\right|
 \le t^j A_j(K-k)+\delta\sum_{i=1}^{j} A_i .
$$

For fixed parameters the bound is $O(\sqrt\epsilon)$ by choosing $\xi=\sqrt\epsilon$ at small enough error, since the active optimum is smooth. Large $D$ or a strong resting bias can amplify the constant. The true cutoff and work restriction are still premises.

**Trace estimate.** In section 3 each singular pair obeys

$$
 \lambda z_i-X_i-rY_i\le[\Gamma(\lambda)+Au]/K.
$$

Sum with weights $\alpha_i$ and use the gap term $-Au$. The resulting loss is at least $(1-k/K)(\Gamma(\lambda)+Au)$, giving the first bound. Repeat the pairwise inequality with $\lambda+\xi$ when $z_i\ge t$ and $\lambda-\xi$ otherwise, subtracting the corresponding change of price times $z_i$. The right side acquires at most $H_\xi/K-\xi|z_i-t|$. Summation gives the trace estimate since $\delta=\sum_i\alpha_i|z_i-t|$.

**Streak estimate.** Write $L_j=(B^\dagger)^j B^j$, $`E_j=\mathrm{tr}\,\sigma(L_j-t^jI)_+`$ and $X=B^\dagger B-tR$. Because $\sigma$ commutes with these Hermitian operators, positive-part traces are monotone under matrix order within each population. Use

$$
 L_{j+1}\le t L_j+(B^\dagger)^j X_+ B^j,\qquad
 B^j \sigma(B^\dagger)^j=r^{-j}\sigma B^j(B^\dagger)^j\le r^{-j}\sigma .
$$

Thus $E_{j+1}\le tE_j+r^{-j}\delta\le A_{j+1}\delta$ by induction. The weighted support of $L_j$ is bounded in section 2, yielding $s_j\le t^j S_{D-j}/S_D+E_j$.

For the reverse direction insert $B^\dagger B=tI-t(I-R)+X$ in $L_{j+1}$. The weighted loss into $I-R$ is at most

```math
 r^{-j}\mathrm{tr}\,\sigma (I-R) B^j(B^\dagger)^j
 \le r^{-j} t^j(1-k)+ E_j .
```

Indeed for every nonzero singular direction of $B^j$ the output population is exactly $r^j$ times the input population. Thus the weighted positive-part trace for $B^j(B^\dagger)^j-t^j I$ is $r^j E_j$. The remaining $X$ term costs at most $r^{-j}\delta$. Consequently

$$
 s_{j+1}\ge t s_j-t^{j+1}r^{-j}(1-k)-A_{j+1}\delta .
$$

Iterate from $s_0=1$ and use $1-(1-K)A_j=S_{D-j}/S_D$ to obtain the asserted lower bound.

## 7. Persistence can force the prediction without an optimization rule

Consider **any** policy, including one built without a model of the device. Sample designs according to paid attempts over many independent starts. Formally, for a design statistic $g$ write

$$
 \langle g\rangle=\frac{\mathbb E\sum_{i=1}^{N}g_i}{\mathbb E N},
 \qquad 0<\mathbb E N<\infty.
$$

Longer runs receive proportionally more weight. The prediction for $s_j$ refers to a separate retained-cartridge test on each chosen design, with the same initial preparation. Conditioning on the service rounds already known to have succeeded would bias this test.

At $\lambda=e$ the shortfall $\Delta=c-e p$ is nonnegative for every allowed action. Sum reserve changes, counting spill and terminal reserves as nonnegative costs. Affordability and the design are decided before each fresh outcome, so conditional expectation can replace each outcome by its probability. Hence

```math
 0\le\langle\Delta\rangle\le
 \frac{M}{\mathbb E N}+(b-e)\langle p\rangle
 \le \frac{M}{\mathbb E N}+K(b-e)_+ .
```

Let $\epsilon_{\rm life}$ denote the last expression. Use the same $\xi$ for every action and average section 6. Its bounds are affine in the allowed shortfall, so each holds for the averaged statistics with $\epsilon=\epsilon_{\rm life}$. In particular

```math
 \left\langle\left|s_j-(p_*/K)^j S_{D-j}/S_D\right|\right\rangle
 \le (p_*/K)^j A_j K\,\epsilon_{\rm life}/h+
 \frac{\epsilon_{\rm life}+H_\xi}{\xi}\sum_{i=1}^{j} A_i .
```

The fraction of paid attempts whose true test probability differs by at least $\eta>0$ is at most the right side divided by $\eta$. Thus at $b=e$, any sequence of policies lasting superlinearly in capacity in expectation forces these streak frequencies in the limit. Such performance is attainable by the quadratic-lifetime construction. For mean lifetime of order $M^2$ the error bound is $O(M^{-1/2})$. The conclusion also holds as $b$ approaches $e$ with $M/\mathbb E N\to0$. It concerns paid attempts pooled over starts. One exceptionally lucky surviving trajectory is insufficient evidence. In a rich environment with fixed $b>e$, long life alone need not pick the efficient rule.

## 8. Numbers, assumptions and what to measure

For $r=1/2,D=3,m=2,h=1$ the efficient ladder has $e=6.44654631$, $C=3.89731309$, $p=0.75968012$, $y=2.53270500$, $a=0.41906256$ to the displayed precision. It predicts two consecutive emptyings with probability about **0.4489**, followed by a strict cutoff at three. A true return shortfall at this price bounded by $10^{-4}$ gives a two-step error bound below $0.041$ using $\xi=0.01$. These are illustrative model numbers. Valid experimental use would require joint uncertainty bounds on the bill, odds and success frequency along with independent justification of the model. A violation could reflect a bad price model, a defective reset, a false cutoff, a different interaction or failure to optimize.

[The script](pressure.py) checks 3,596 ordered chain lists with rational arithmetic, 108 disguised generators against explicit matrices and a price grid, and 256 degenerate random models against the finite-error inequalities. It scans the lifetime exponent over 2,400 exposed designs as an illustration. A separate example picks an overhead giving $`p_*=3/4`$ and measures resources in units making $`c_*=3`$. Exact finite Markov recurrences for this fixed design give the following approach to the asymptotic limits.

| Initial capacity | Rounds / capacity, $b=2$ | Rounds / capacity squared, $b=4$ | Log rounds / capacity, $b=6$ |
|---|---|---|---|
| 12 | 0.5833 | 0.2918 | 0.4539 |
| 192 | 0.6615 | 0.3304 | 0.3719 |
| 768 | 0.6654 | 0.3326 | 0.3676 |
| Limit | 2/3 | 1/3 | $\log(3)/3$ |

Here rounds denotes expected rounds before the next payment becomes unaffordable. The last column is for the fixed efficient design. The favorable-environment optimum has a strictly larger exponent. The recurrence is $T_i=1+3T_{\min(M,i-3+b)}/4+T_{i-3}/4$ for $i\ge3$ with $T_i=0$ below three. See [the full transcript](pressure.txt).

An exact feedback control deliberately picks the wrong design whenever full at the critical rebate four. It pays the same three units but empties only half the time. This is achieved by reducing $a$ at fixed $y$ and adding a positive multiple of total count to the generator to restore the bill. Count commutes with the drift, so the emptying probabilities at that tilt stay fixed, and ordering across copy counts is preserved. Elsewhere it uses the efficient design with $p=3/4$. The recursion replaces $3/4$ by $1/2$ only at the top, and uses reward one only there to count inefficient visits. The exact arithmetic gives an inefficient fraction falling from 20.478% at capacity 12 to 0.261% at 768. Over the same range the pooled two-step test moves from 0.387727 to 0.436865 towards the forced limit $7/16$. This particular controller makes its first decision inefficient on **every** start.

The exponential-root method has precedents in risk theory, for example [optimal reinsurance and adjustment coefficients](https://arxiv.org/abs/2007.02547). Here the bank has an upper cap, no permanent-survival policy and a quantum-derived set of permissible bills. The argument is a mathematical model with numerical checks. No historical priority, hardware result, biological inevitability or derivation of the quoted prices is asserted. The indispensable extra input is **what a record earns, what renewal costs and which outcomes keep the instrument operating**. The work law alone supplies none of these.
