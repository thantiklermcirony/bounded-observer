# When one reader, every reader and a majority disagree

**R54 · One sender and multiple simultaneous receivers in the same region**  
[Experiment](index.html) · [Apparatus](../Device.md) · [Wave](../Wave/README.md) · [Checks](check.py) · [Output](results.txt) · [Union bound](Replicas.lean) · [Joint bound](Joint.lean)

## The question

A single quantum code can split one readable phase among many stations. Losing one station removes access to the phase. Can we also make many **complete** records directly from one field?

Yes, conditionally. Give every receiver its own 4,913 shares and its own memory. Put all receivers over the **same ball**. They couple simultaneously to one wave from a sender with a definite binary label. No receiver gets a copy of another receiver's answer. The field sees the sum of their forces, so the receivers affect each other. Their errors need not be independent.

With the strengths below and up to one billion such receivers, the probability that **every** memory contains the right sign exceeds **99.9512%**. This bound applies to a family of experiments with growing resources. At its largest it assumes 4.913 trillion receiver shares, a billion memories and an action coefficient of $10^{71}$. It supplies no estimate of how many registers could fit into an actual laboratory.

The more revealing experiment turns the signal phase away from its best value by 0.1 radians. At 1,000 receivers we get the following bounds for either input sign, including the control allowance.

| Which question do we ask of the same records? | Probability of success |
|---|---:|
| Is one specified memory correct? | 99.749% to 99.751% |
| Is every memory correct? | 8.14% to 8.26% |
| Are more than half correct? | above 99.9985% |

The last line concerns an event in the stored bits. A physical device to tally and display it would have its own cost. Choosing a smaller sender strength produces the 0.1 radian error. These are theoretical probabilities. There are no laboratory data in this calculation.

## 1. What changes as we add readers

Keep the geometry in dimensionless coordinates, pulse shapes, trajectories and four control windows in the [one-reader design](../Device.md). Let $M\ge1$ count complete receivers. Give each its own ports and fresh initial registers. Their preparation, decoding and writing operations run in parallel by summing the respective generators. The sender uses just one code. Use

```math
 \mathcal A=10^{44} M^3,\quad A_*=\frac{1}{6000\sqrt M},\quad
 B_*=\frac{6000\pi\sqrt M}{2D_0},\qquad D_0=614.5675 .
```

The sender displacement increases as $\sqrt M$ and its visibility cost for a hypothetical superposition grows linearly. Each receiver gets weaker. With $D<0$ the [transfer coefficient](../Wave/README.md), put

```math
 d=A_*B_*D=-\pi/2+e,\qquad \Gamma=G_A/6000^2<34301/36000000.
```

The [ordinary enclosure](../Wave/results.txt) gives $|e|<0.00053$ from the finite sum and remainder. The [finer one](../Wave/fine.txt) gives $`-10^{-7}<e<-7\times10^{-8}`$. For the sensitivity test replace $`B_*`$ by $6000(\pi/2-0.1)\sqrt M/|D|$. Throughout, $`B_*<16\sqrt M`$. This is a design chosen for each $M$. Holding the sources and physical background fixed while adding readers would be a different problem.

## 2. Trace the field once

Write $\alpha$ for the displacement of a single positive receiver at strength $1/6000$, so $`2\|\alpha\|^2=\Gamma`$. Let $\phi$ be its time-ordering phase plus the explicit quadratic contact phase. For a vector of logical signs $\sigma$ write $s=\sum_i\sigma_i$. The joint displacement is $s\alpha/\sqrt M$, and its self-phase is $\phi s^2/M$. This square includes every cross term.

Conjugate out the common sender displacement after the receiver pulse. The Weyl relation gives phase $tds/2$ for sender label $t=\pm1$. The sender's self-phase drops out. The initial logical signs have equal amplitudes. Taking the vacuum overlap gives the exact ideal register matrix

$$
 \rho_{\sigma,\sigma'}=2^{-M}\exp\left[
 -\frac{\Gamma(s-s')^2}{4M}
 +i\frac{\phi(s^2-s'^2)}M+i\frac{td(s-s')}2\right].
$$

Here *ideal* keeps both wave noise and induced interaction. It sets only the four control operations to their intended unitaries. Section 6 bounds the cost of restoring their field couplings.

For one logical sign, the off-diagonal has $s-s'=2$ and $s^2-s'^2=4\sum_{j\ne i}\sigma_j$. Tracing out the other signs yields visibility
$$
 V_M=\exp(-\Gamma/M)\cos(4\phi/M)^{M-1}.
$$
Write $Y_i$ for a Pauli $Y$ outcome and $Z_i=tY_i$ for the signed correctness, equal to $+1$ when right. Then $m=E Z_i=V_M\cos e$. A union bound gives
$$
 P(\text{any wrong})\le M(1-m)/2
 \le \Gamma/2+4\phi^2+Me^2/4.
$$
Use $1-\cos x\le x^2/2$, $1-e^{-x}\le x$ for $x\ge0$, and $|\phi|<0.002$ below. The [first Lean file](Replicas.lean) formalizes this bound for supplied marginal hypotheses. It gives the conservative guarantee in the [interactive view](index.html) through 1,000 readers, using the wider wave interval.

## 3. A joint probability without an independence assumption

Project onto $Y_i=t$ for every reader. For two independent sums $X,Y$ of $M$ uniform signs each, the result is

```math
 P_{\rm all}=E\,\exp[-\Gamma(X-Y)^2/(4M)]
 \cos\left[te(X-Y)/2+\phi(X^2-Y^2)/M\right].
```

The dummy independent signs index rows and columns of the matrix. The projector cancels the $-\pi/2$ term in $d$. Under $(X,Y)\mapsto(-X,-Y)$ the sine cross term averages to zero, so we can replace the cosine by the product of the two cosines.

The moments $EX^2=M$, $EX^4=3M^2-2M$ follow by counting equal index pairs. Hence $E(X-Y)^2=2M$, $E(X^2-Y^2)^2=4M(M-1)$ and the mixed moment vanishes. Using $1-\exp(-u)\cos w\le u+w^2/2$ for $u\ge0$ gives
$$
 1-P_{\rm all}\le\Gamma/2+2\phi^2(1-1/M)+Me^2/4.
$$
There is also a two-sided estimate. Drop the visibility and the self-phase cosine from the symmetrized formula and bound the absolute error by their combined loss. The remaining characteristic function gives
$$
 \left|P_{\rm all}-\cos^{2M}(e/2)\right|
 \le\Gamma/2+2\phi^2(1-1/M).
$$
This explains the 8.2% result even though the errors share a cause. The [arithmetic](check.py) uses rational Taylor bounds on the cosine and restores the gate error. The [joint Lean file](Joint.lean) checks the moments by induction and proves the one-sided implication from the joint probability formula. Its billion-reader corollary uses the wider tolerance $|e|\le1.6\times10^{-7}$ and proves success above 99.950%.

For $M\le10^9$ the sharper enclosure bounds actual failure by
$$
 34301/72000000+2(0.002)^2+10^9(10^{-7})^2/4+2\times10^{-7}<0.000488
$$
including gates. Exact tuning $D_0=|D|$ would keep this guarantee for any finite $M$. The ability to tune that accurately is an assumption. A fixed decimal eventually fails, even this one.

## 4. How much does a majority help?

To compute $E Z_i Z_j$ for $i\ne j$, flip the two corresponding signs in the trace. Opposite signs leave $s$ unchanged and contribute $1/2$. Equal signs contribute a factor $-\cos(2d)=\cos(2e)$, with twice the displacement difference and twice the angle per spectator. Thus
$$
 c=E Z_i Z_j=\frac{1+e^{-4\Gamma/M}\cos(2e)\cos(8\phi/M)^{M-2}}2 .
$$
Use the same loss inequalities as above to get
$$
 |c-\cos^2e|\le(2\Gamma+16\phi^2)/M,\qquad
 |m^2-\cos^2e|\le(2\Gamma+16\phi^2)/M .
$$
For $m>0$ an incorrect majority or a tie requires $|\bar Z-m|\ge m$. Therefore
$$
 P(\bar Z\le0)\le\frac{1-m^2+(M-1)(c-m^2)}{M m^2}
 \le\frac{1-m^2+4\Gamma+32\phi^2}{M m^2}.
$$
At $e=0.1$, $m\ge0.995[1-(\Gamma+8\phi^2)/M]$. The bound plus the aggregate control error is below 0.000015 for $M\ge1000$. This argument relies on the actual correlation law. With perfectly shared bit flips a vote could accomplish nothing.

## 5. A sharp calibration scale

For ideal gates take the residual angle modulo $2\pi$ into $[-\pi,\pi]$. If $\sqrt M e\to q$ then
$$
 P_{\rm all}\longrightarrow
 \frac{\exp[-q^2/(4(1+\Gamma+4\phi^2))]}{\sqrt{1+\Gamma+4\phi^2}}.
$$
Indeed $(X-Y)/\sqrt M,(X+Y)/\sqrt M$ tend jointly to independent centered normal variables of variance two by the central limit theorem. The integrand is bounded and continuous in those arguments and $\sqrt M e$. First integrate the sum variable to obtain an extra Gaussian factor $\exp(-\phi^2(X-Y)^2/M)$ in the limiting integral. The remaining one-dimensional Gaussian transform gives the formula.

If $\sqrt M |e|\to\infty$ the joint probability goes to zero. To see this without applying a limit theorem at increasing frequency, use an auxiliary normal $H$ of variance $2\Gamma/M$ to write
$$
 P_{\rm all}=E_H\left|E_X\exp[i\phi X^2/M+i(te+H)X/2]\right|^2.
$$
For $X=M-2j$ with weights $p_j=2^{-M}\binom Mj$, separate the geometric sequence with ratio $\exp(-ite)$. Multiply its weighted sum by $1-\exp(-ite)$ and subtract the shifted sum. Its absolute value is bounded by
$$
 2\max_j p_j + 4|\phi|(E|X|+1)/M + |H|.
$$
The first term is the total variation of the unimodal weights extended by zeros. The second and third use the phase difference between adjacent indices. The central binomial bound by Stirling's formula gives $\max p_j=O(M^{-1/2})$ and $E|X|\le\sqrt M$. Squaring and averaging gives $P_{\rm all}=O(1/[M\sin^2(e/2)])$, as claimed.

With $e=M^{-1/4}$ every named reader tends to perfect accuracy, while the chance that all are right tends to zero. Even at fixed $e=0.1$, majority success tends to one. These are different questions about the same records. To transport the exact limits through the control estimate below one can take $\mathcal A=10^{44}M^4$ so the control allowance vanishes. With $M^3$ the estimates transfer to within a uniform $2\times10^{-7}$.

## 6. Why the physical allowances do not multiply by the number of sign strings

**Receiver phase.** Apply the [gate path estimate](../Device.md) to the nominal signal itself. The radial integrals in [check.py](check.py) give $\langle S^2\rangle<1500$, $\langle|\nabla S|^2\rangle<82\times10^6$ and $(\langle|\nabla S|^2\rangle\langle|\Delta S|^2\rangle)^{1/4}<160000$. During $2\le z\le3$, $v<7$, $a^2/K^2=v^{4/3}/[18(v+2)]<1/10$, $C_0>1$ and $|g_k|\le1$. Since $\int|f|=1/8$ and $\int f^2=1024/45045$, the nominal displacement path and total phase satisfy
$$
 B\le\frac{160000(59/4000)}{8\cdot6000},\qquad
 |\phi|\le B^2/2+\frac{1024}{45045}\frac{1500+82\times10^6/10}{16\cdot6000^2}<0.002.
$$
The second term comes from the full spatial contact after substituting the signal $R$ in the action. It includes the spatial mean.

**Four windows.** For a parallel gate use $P=\sum P_i$ with $`\|P\|\le MN`$ and $N=4913$. Retain $P^2$, including all cross terms. Relative to the single-reader [control calculation](../hardware.txt), the unit displacement bound shrinks by $M^{3/2}$ and the phase bound by $M^3$. Ideal incoming field amplitudes at every control are bounded by
$$
 \left(16\sqrt{9394/2}+\sqrt{34301/2}/6000\right)\sqrt M < 1100\sqrt M .
$$
An ideal state is a sum of coherent field branches with mutually orthogonal **register** labels. Ideal register-only unitaries preserve this orthogonality. For the anti-Hermitian field generator $T=\beta c^\dagger-\bar\beta c$ in vector notation, unitary integration gives

```math
 \|(\exp(P T)-I)\psi\|\le\|P\|\,\|T\psi\|.
```

Here $T$ commutes with $P$, and coherent vectors are in the generator domain. The squared norm of $T\psi$ averages the branch norms squared by orthogonality. On a branch it is bounded in norm by $`\|\beta\|(1+2\|\gamma\|)`$ for field amplitude $\gamma$. Hence the displacement error per window is at most the original one. The phase error scales as $M^2/M^3$. Telescoping the four unitaries gives the original $2\times10^{-7}$ allowance once for **any** event. No sum over exponentially many absolute amplitudes is required.

The maximum signal perturbation now uses $16/M$ in place of $46/3$ in the single-code pressure check, and the summed control perturbation shrinks as $1/M^2$. The small change at $M=1$ fits the [pressure margins](../hardware.txt). The construction assumes exact pulse balance, reliable clocks, parallel ports, no density limit for the independent carriers, a definite sender label, and the specified Gaussian state and quadratic dynamics. [Pulse imbalance](../Balance.md) is a separate error with a different scaling. Sending an unknown quantum state, making geographically separated independent observers and deriving the carrier physics remain outside these results.
