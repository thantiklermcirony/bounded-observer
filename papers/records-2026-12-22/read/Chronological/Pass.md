[All studies](../../ORDER.md) · [Original source](../../collection/Chronological/Pass.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The error exponent of a finite reader

[Guide](README.md) · [Matching construction](Spin.md) · [Growing memory](Growth.md) · [Formal checks](Checks.md)

A pulse arrives once. Its two possible signs are equally likely. A reader has Hilbert space dimension $d\ge2$. It may choose any finite number of consecutive disjoint time intervals and sample one current quadrature in each. Its gates are linear in the current. Their generators on the reader are arbitrary Hermitian matrices and may fail to commute with one another. Known unitary controls between samples are allowed. Only the reader is measured at the end.

In the optical preparation model of [chapter 15](../Finite-Memory/Threshold.md), put $\mathcal A=R^2/(4\pi G_{\rm N}\hbar)$ and $k=\lfloor d/2\rfloor$. For fixed $d$ the best error in this class has order
$$
 \boxed{\epsilon_d(\mathcal A)=\Theta_d(\mathcal A^{-k})\quad(\mathcal A\to\infty).} \tag{1}
$$
The lower bound allows controls and gate count to change with the target. It uses the preparation budget alone. The [upper construction](Spin.md) also meets the separate outgoing optical budget. The result holds with or without that second test. It fixes a growth exponent. It leaves optimal finite constants open.

A gate is one unitary $\exp[-i H_i J(f_i)]$ on a whole smear $f_i$. A commuting coupling can accumulate that unitary up to a known reader phase with regulated access as discussed in [Pointer](../Finite-Memory/Pointer.md). We do not price that implementation here. Intermediate outcomes, discarded ancillas, resets, feedback with an external record, nonlinear functions of a whole quadrature, and reusing a sample are outside this theorem. A workspace used coherently throughout is included in $d$. No fixed upper bound on the rates of known controls is required.

## 1. Independent noise inside a correlated vacuum

Use the chiral current normalization of [Local](../Finite-Memory/Local.md). Each real smear has finite variance and support inside a common interval of length $T$. Smooth interior smears suffice, or take limits in the variance norm with disjoint interval supports. Drop zero smears. The disjoint currents strongly commute by the Weyl relations. Their joint spectral law on the coherent inputs is Gaussian with means $\pm m_i$, $m_i=\int c f_i$, and common covariance $\Sigma$. Even when the reader generators do not commute, the joint spectral theorem gives the reduced reader state by averaging the ordered sequence of rotations against this joint law.

Parseval and $`\int_{\mathbb R}(1-\cos\omega t)/t^2\,dt=\pi|\omega|`$ give

```math
 \mathrm{Var}\, J(f)=\frac{\hbar}{4\pi}\int_0^\infty\omega|\tilde f(\omega)|^2d\omega
 =\frac{\hbar}{8\pi}\iint\frac{|f(s)-f(t)|^2}{(s-t)^2}\,ds\,dt.
```

Keep pairs with one point outside the common interval $(a,b)$. The exterior integral for the other point is $1/(s-a)+1/(b-s)\ge4/T$. Thus $`\mathrm{Var}\, J(f)\ge\hbar\|f\|_2^2/(\pi T)`$. Apply this to all real linear combinations of the disjoint smears. By Cauchy–Schwarz separately on each interval,

```math
 \Sigma\succeq\mathrm{diag}(v_i),\qquad
 v_i=\hbar\|f_i\|_2^2/(\pi T),\qquad
 S=\sum_i m_i^2/v_i \le \pi T I/\hbar,\quad I=\int c^2du .
```

Represent the vector as independent noises of variances $v_i$, plus an independent correlated residual of covariance $\Sigma-\mathrm{diag}(v_i)$, plus the means. Condition on that same residual under either hypothesis. It contributes common unitaries. Any lower bound uniform in the residual holds for the original error by averaging. This argument does not factorize the vacuum.

For the five windows of [Meter](../Finite-Memory/Meter.md), $T\le5L$. The preparation satisfies $LI/\hbar\le\mathcal A/2$ because the last signal ends at least $L$ before the deadline and the final radius is at least half the initial value. Hence
$$
 S\le (5\pi/2)\mathcal A . \tag{2}
$$
For other Gaussian inputs it suffices to establish a diagonal lower covariance and a signal budget.

## 2. A continuous interpolation of the gates

Work at fixed residual and start pure. The mixed case follows by averaging pure initial states for any fixed decision. Denote the two reduced states by $A,B$. Either sign may be named $A$. Absorb the common controls and the deterministic rotations of the $A$ hypothesis into the frame. During a unit auxiliary time for gate $i$, use $H=\sqrt{v_i} H_i$ in that frame and $u=\pm 2m_i/\sqrt{v_i}$. With $\mathcal D X=-i[H,X]$ and $\mathcal L=\mathcal D^2/2$ the interpolation is
$$
 \dot A=\mathcal L A,\qquad
 \dot B=\mathcal L B+u\mathcal D B,\qquad \int u^2dt=4S .
$$
Indeed averaging a normal angle in the eigenbasis of $H$ multiplies each entry by $\exp[-(h_i-h_j)^2/2]$ and the drift adds the phase. This auxiliary time does not posit a physical Markov vacuum. The resulting equations exactly reproduce the independent part of every gate. Common rotations leave all trace expressions below invariant. Write $`\|\cdot\|_2`$ for Hilbert–Schmidt norm on matrices. Then

```math
 \int\|\mathcal D B\|_2^2dt
 =\mathrm{tr}\, B(0)^2-\mathrm{tr}\,B(T_{\rm end})^2\le1.
```

Every sum of the smallest eigenvalues of $A$ is nondecreasing. Each increment is an average of unitaries and the sum is the minimum trace against a projector of the corresponding rank.

## 3. Track which reader states are occupied

For $a>0$ define $F_a=A(A+aI)^{-1}$, $`T_a=\mathrm{tr}\, F_a`$. At fixed $a$ put $R=(A+aI)^{-1}$. The inverse derivative and derivation rule give
$$
 \dot F_a-\mathcal L F_a=aR(\mathcal D A)R(\mathcal D A)R\succeq0 .
$$
This follows by writing $F_a=I-aR$ and differentiating twice along the unitary orbit. The right side is a positive congruence since $\mathcal D A$ is Hermitian. In particular $\dot T_a\ge0$. For eigenvalues $x,y$ of $A$, each unordered pair of different indices contributes to $\dot T_b$ and $`\|\mathcal D F_a\|_2^2`$, respectively,
$$
 \frac{b(x+y+2b)(x-y)^2|H_{ij}|^2}{(x+b)^2(y+b)^2},\qquad
 \frac{2a^2(x-y)^2|H_{ij}|^2}{(x+a)^2(y+a)^2}.
$$
The formulas apply at degeneracies as well.

Suppose the spectrum lies in $[0,Q]\cup[P,1]$, $`0<Q<P`$, and put $r=Q/P$, $a=\sqrt{PQ}$. Then

```math
 \|\mathcal D F_a\|_2^2\le 8r\,\dot T_P+16r\,\dot T_Q . \tag{3}
```

For two high eigenvalues compare with $b=P$. Each factor $(x+P)/(x+a)$ is at most two and $x+y+2P\ge4P$. For two low eigenvalues use $b=Q$, $(x+Q)/(x+a)\le 2Q/a$ and $x+y+2Q\ge2Q$. For a mixed pair use $b=Q$, the high factor at most one, the low at most $2Q/a$ and $x+y+2Q\ge P$. The ratio in the last case is at most $8r$.

Use the following decreasing thresholds for ranks $j=1,\ldots,k$,

```math
 r=\frac{1}{1024d(1+S)},\qquad p_1=1,\qquad
 P_j=\frac{p_j}{1+dr},\qquad Q_j=rP_j=p_{j+1},
 \qquad a_j=\sqrt r\,P_j .
```

Rank $j$ begins when the $`j`$th largest eigenvalue is at least $p_j$. Move to the next rank the first time eigenvalue $j+1$ reaches $Q_j$, immediately if already there. During a nonempty stage, eigenvalue $j$ stays at least $p_j-(d-j)Q_j\ge P_j$ by the monotonicity of the sum from $j$ onwards. Thus (3) applies. Decreasing $P,Q$ at the jumps only increases their respective trace functions. Summing (3) telescopically therefore gives

```math
 J=\int\|\mathcal D F_{a_j}\|_2^2dt\le24dr
```

up to reaching rank $k+1$ or the terminal time, whichever comes first. No factor counting the number of gates appears.

## 4. Close the lower bound

Choose a binary optimal measurement of the conditional states. It can be a pair of complementary projectors by diagonalizing their difference. One of these has rank at most $k$. Name its hypothesis $A$ and its projector $M$. Write $\alpha=\mathrm{tr}(I-M)A$, $`\beta=\mathrm{tr}\,MB`$ at the final time.

If the construction reaches rank $k+1$, the sum of eigenvalues beyond $k$ is then at least $p_{k+1}$ and cannot decrease later. Thus $\alpha\ge p_{k+1}$. This uses a sum of eigenvalues, since the individual eigenvalue can subsequently fall.

Otherwise consider $`V=\mathrm{tr}\,F_{a_j} B`$. At jumps $V$ only increases. Within a stage, positivity in §3, skew adjointness of $\mathcal D$ and $`\|B\|_2\le1`$ give

```math
 \dot V\ge-\|\mathcal D F_{a_j}\|_2
                 (\|\mathcal D B\|_2+|u|).
```

The initial value is $1/(1+a_1)\ge1/2$. The total possible loss is at most

```math
 \sqrt J\,(1+2\sqrt S)\le\sqrt{120dr(1+S)}=\sqrt{120/1024}< 3/8 .
```

Hence $V_{\rm end}\ge1/8$. Since $a_j\ge Q_k=p_{k+1}$, we have $F_{a_j}\preceq A/p_{k+1}$. Thus $`\mathrm{tr}\, AB\ge p_{k+1}/8`$. Splitting $\sqrt A\sqrt B$ at $M+(I-M)$ and using the operator norms of both square roots at most one gives $`\mathrm{tr}\, AB\le(\sqrt\alpha+\sqrt\beta)^2\le 2(\alpha+\beta)`$. In either case
$$
 \boxed{\displaystyle
 \epsilon=\frac{\alpha+\beta}{2}\ge
 \frac1{32}\left(\frac1{1024d(1+S)+d}\right)^k .} \tag{4}
$$
The bound holds after removing the residual conditioning and pure-state assumption. Together with (2) it gives the claimed necessary power of area. The constants in (4) are deliberately loose. The [spin construction](Spin.md) reaches the exponent.

## 5. A stronger finite bound for two states

For a qubit, consider the Bloch vectors in the conditional experiment. A gate rotates about a fixed axis, with mean angles $\pm b m_i$ up to common rotations, and shrinks the perpendicular component by $v=\exp(-b^2 v_i/2)$. Acting on the reference vector $x$, the two gate maps differ by half-distance $`v|\sin(bm_i)|\,|x_\perp|`$. Its square is at most

```math
 (m_i^2/v_i)\,(1-v^2)|x_\perp|^2
```

by $e^z-1\ge z$. The last two factors are the drop in the squared length of that vector. The common contraction cannot amplify the prior distance. Add over gates and use Cauchy–Schwarz with either sign as reference. The final trace distance $D$ satisfies $`D^2\le S(1-\max\{|x_+|^2,|x_-|^2\})\le S(1-D^2)`$. Therefore
$$
 \epsilon\ge\tfrac12(1-\sqrt{S/(1+S)}).
$$
Averaging over the common Gaussian offset cannot increase the distance past this uniform bound.

The result is specific to accessible smears, unitary linear gates and a closed reader between them. The [interval calculation](LocalTest.md) and [clock analysis](Clock.md) examine restrictions that differ from these. No theorem here rules out a better scaling in a model with other channels, nonlinear couplings, or additional physical degrees of freedom.
