# What does one binary read cost?

[Free-field result](../../R58/Reach/README.md) · [Three-dimensional laboratory](../Volume.md) · [Exact numerical checks](check.py) · [Output](results.txt) · [Lean algebra](Cost.lean) · [Compiler log](Lean-log.txt)

A bit can persist while an observer loses the ability to distinguish its two values. Two questions matter. How much information reaches the region? How abruptly can a detector there change its answer? For one free scalar, a single terminal read and a specified **worst-input field disturbance**, the answer to the second question is an exact angular slope constraint on the experiment left by the first.

## 1. Result

Use a unit coordinate torus, initial free slice $T\ge1$, commutator scale $\eta>0$, momentum density $\Pi=t\phi_t$, $H=\log(t/T)>0$, and longitudinal width $w\to0$. The mean field evolves as $Q+HP$ with $P=\int\Pi$. Compare two fixed normal states, with $P$ laws $\mu_\pm$. No previous records, geometry readings, or auxiliary signal fields are supplied. In the longitudinal problem take

```math
 c=\lim_{t\to\infty}\frac{\log(1/w)}{tH^2},\qquad
 \nu_\pm=\mu_\pm*\mathcal N(0,\eta c/(2\pi))\quad(c<\infty).
```

At $c=0$ take $\nu_\pm=\mu_\pm$. For the homogeneous three-dimensional box use the cases $c=0,\infty$ under the hypotheses of [Volume](../Volume.md). Take subsequences for any limits needed here.

Use a common region $D_t$ and common positive kinetic weight $a_t$. Here the subscript labels the read time. In the normal-energy convention $a_t$ is the reciprocal of the scale factor denoted $a$ in Volume. With coordinate measure $dx$ (or $d^3x$), define
$$
 W_t=\int_{D_t}a_t^{-1}dx,\qquad
 L_t=\frac{H}{\eta}\sqrt{2tW_t\overline K_t},\qquad L=\lim L_t.
$$
Here $\overline K_t$ is the permitted squared momentum disturbance in §2. Use $`0<W_t<\infty`$ and the profile condition in §4. For finite $c$ in the cases stated, the limiting supremum of binary probability contrast is

```math
 \boxed{\quad C_L=\sup_{\substack{\theta:\mathbb R\to[0,\pi/2]\\
              \mathrm{Lip}\,\theta\le L}}
 \left|\int\sin^2\theta\,d(\nu_+-\nu_-)\right|.\quad} \tag{1}
```

At $L=0$ it is zero. At $L=\infty$ take the supremum over all finite slopes, giving total variation by regularity of finite measures and Lipschitz approximation of continuous compactly supported angles. At $c=\infty$ the contrast is zero even without a cost limit. Equal-prior success is $(1+C_L)/2$.

This sharpens the earlier programme estimate in *Local-Record / Recoil*. That path bound used both position and momentum disturbances and determined the scaling. Here the budget is uniform over inputs. A small local momentum correction removes the need for a position cost, and a two-channel rotation attains the exact limiting class.

## 2. Which cost?

Represent a local operation by an isometry $V:\mathcal H\to\mathcal H\otimes\mathcal K$ whose components belong to the equal-time local algebra on $D_t$. The second factor includes the apparatus output and any discarded indices. A binary projection $R$ on that factor gives $`E=V^*(1\otimes R)V`$. Let

```math
 \mathscr C(x)=(\Pi(x)\otimes1)V-V\Pi(x),\qquad
 K_t(V)=\sup_{\|\psi\|=1}\frac1{2t}\int_{D_t}a_t(x)\|\mathscr C(x)\psi\|^2dx .
```

Require this commutator distribution to be represented by a bounded map into the indicated weighted vector $L^2$, supported in $D_t$, with no singular boundary part. Require strong absolute continuity and the corresponding integrated commutator derivative on conjugating $V$ by uniform field translations. Charge $K_t(V)\le\overline K_t$. Tensoring with a spectator leaves this operator norm unchanged. We can also charge a nonnegative position-gradient commutator term that vanishes when $V$ commutes with the field. The same optimum follows.

| Budget convention | Weight $a_t$ | $W_t$ | Required budget for fixed slope $L$ |
|---|---|---|---|
| Area time, longitudinal interval | $1$ | $w$ | $\eta^2 L^2/(2twH^2)$ |
| Normal energy, longitudinal interval of proper length $\ell$ | $e^{-A}$ | $\ell$ | $\eta^2 L^2/(2t\ell H^2)$ |
| Normal energy, homogeneous three-dimensional box of physical volume $V_0$ | $e^{-A}$ | $V_0/t$ | $\eta^2 L^2/(2V_0 H^2)$ |

In $ds^2=e^{2A}(-dt^2+dx^2)+t(dy^2+dz^2)$ the normal kinetic integral is $\int t e^A(e^{-A}\phi_t)^2d^3x/2=\int e^{-A}\Pi^2d^3x/(2t)$. The reduced interval covers the entire transverse section. The actual box has coordinate sides $\ell_1 e^{-A},\ell_2/\sqrt t,\ell_3/\sqrt t$ and $V_0=\ell_1\ell_2\ell_3$. The lapse enters once. These are alternative conventions for the same kick.

For example with $w=e^{-\alpha t}$ and $\alpha>0$, bounded longitudinal area-time disturbance forces zero contrast. In a fixed physical box with $c=0$, any fixed positive normal allowance asymptotically permits the unrestricted contrast. The falling threshold alone cannot help when $c=\infty$.

This cost measures disturbance of one scalar. It omits preparing the apparatus, collecting spatial data, storing the result and changing the metric. For operations with feedback or energy extraction it need not equal net work. For the real rotations of §4 the statewise cost equals mean added free energy when the difference is defined. In a finite regulator expand $`\sum_j\|\Pi V_j\psi\|^2`$ using $\Pi V_j=V_j\Pi+[\Pi,V_j]$. The mixed term cancels since $\sum_j V_j[\Pi,V_j]=0$ by differentiating $\sum_j V_j^2=1$ for commuting real position functions. Position terms are unchanged. The same difference holds on taking a common finite energy-difference limit where it exists. No assumption of finite absolute vacuum energy is required for the commutator definition.

## 3. Upper bound for all admissible instruments

**Angle speed.** Let $W(s)$ translate final $\phi$ uniformly by $Hs$ with $\Pi$ unchanged. The conjugated isometry $`V_s=(W(s)^*\otimes1)VW(s)`$ obeys, on every unit vector,

```math
 \|\partial_s V_s\psi\|
 \le\frac{H}{\eta}\left\|\int_{D_t}\mathscr C(x)W(s)\psi\,dx\right\|
 \le\frac H\eta\sqrt{2tW_tK_t(V)}\le L_t.
```

The middle estimate is weighted Cauchy–Schwarz. Project the output onto the two orthogonal answers and take their norms. The resulting map to $(\sqrt{1-p_s},\sqrt{p_s})$ contracts distances by the reverse triangle inequality on each component. Its path on the unit quadrant has length at most $L_t|s|$. Therefore
$$
 |\arcsin\sqrt{p_s}-\arcsin\sqrt{p_0}|\le L_t|s|. \tag{2}
$$

**From final position to initial momentum.** The fixed zero-mode Weyl translation $Z(s)$ shifting initial $P$ by $s$ shifts the final pair by $(Hs,s)$. The extra momentum shift has an arbitrarily small local representative at late times. Choose a smooth mean-zero $\chi_t(x)$ equal to one on the longitudinal interval, bounded with support of length $O(w)$ by using a neighboring compensating bump. Extend it across the full transverse section. Let $D(s)$ shift final $(\phi,\Pi)$ by $(0,s\chi_t)$. For $`y=\sqrt t\,\phi`$ the shifts are $(0,s\chi_t/\sqrt t)$ in $(y,y')$. There is no zero mode or transverse excitation. By the uniform inverse oscillator estimates of [Reach §3](../../R58/Reach/README.md), the squared displacement norm pulled to $T$ is at most
$$
 C\frac{s^2}t\sum_{n\ne0}\frac{|\widehat\chi_t(n)|^2}{2\pi |n|}=O(s^2 w/t).
$$
For Volume, pull the displacements at $T$ back once more through its fixed finite writer. That map is bounded by Volume §2, so the bound changes only by a constant and $Z(s)$ remains fixed on the launch representation. Thus $D(s)\to1$ strongly for fixed $s$. In Reach the same holds after swapping the escaping longitudinal oscillator with the auxiliary vacuum, since the swap preserves displacement norm. Locality gives the exact identity

```math
 Z(s)^* E Z(s)=D(s)^* W(s)^* E W(s)D(s)
```

because the two translations agree on the entire region. The probabilities on the right change by $o(1)$ if $D(s)$ is dropped on any **fixed** vector, also after swapping. This uses strong convergence and bounded effects, with no operator-norm convergence of the Weyl shifts.

**Pass to the limit before averaging the auxiliary.** The free-field upper bound in Reach gives weak subsequential limits of swapped effects of the form $f(X)$, where $`X=P+\sqrt{c/\pi}\,Q_*`$, $0\le f\le1$, and $`Q_*`$ is an auxiliary position. In the three-dimensional $c=0$ case take $X=P$ without a swap. For that case the contrast upper bound of Volume alone suffices. States related by any unitary commuting with $P$ have the same $P$ law, hence equal expectations on every weak limit. By polarization the limit commutes with all these unitaries, so it is a function of $P$ by the bicommutant theorem.

The initial translation commutes with the longitudinal swap and shifts $X$ by $s$. Apply (2) on every fixed vector, including vectors with arbitrary auxiliary state when using the swap. By the preceding correction and continuity, (2) holds in the limit with probabilities $\langle f(X+s)\rangle,\langle f(X)\rangle$.

The spectrum of $X$ has Lebesgue measure class with a spectator multiplicity, by the Schrödinger representation. For any two Lebesgue points $x,x+s$ of $f$, choose test vectors whose $X$ laws are uniform on successively shorter intervals around $x$. It follows that $\arcsin\sqrt f$ is $L$-Lipschitz on the full-measure set of Lebesgue points and extends continuously for finite $L$. Only now average against the vacuum auxiliary in the actual two fixed states. The swap changes those states by $o(1)$ in trace norm, and $`\mathrm{Var}\,Q_*=\eta/2`$. This gives (1) as an upper bound, including when the noise is nonzero.

## 4. Attainment with a binary rotation

Choose the unit-integral profile and read variable
$$
 g_t=\frac{a_t^{-1}\mathbf1_{D_t}}{W_t},\qquad X_t=\phi(g_t)/H .
$$
Assume $w\int g_t^2dx=O(1)$ in the longitudinal problem, automatic for bounded weight ratios on the interval. Then the position test of Reach still converges in law to $\nu_\pm$. Indeed the error in a Fourier coefficient below $1/w$ is $O(nw)$ by positivity and localization. The weighted squared tail above $1/w$ is $O(w\int g_t^2)$ by Parseval. The total squared error after scaling is $O(1/(tH^2))$. Rectangular profiles lie in the local algebra by approximation from inside in $L^2$ at each fixed time. For the three-dimensional homogeneous case take a spatially constant weight on each box, as in both physical conventions above, and use the uniform box convergence in Volume. Attainment for arbitrary concentrating weights in three dimensions is not asserted.

Take the two components
$$
 V_0=\cos\theta(X_t),\qquad V_1=\sin\theta(X_t).
$$
These are the first column of a controlled rotation. The commutator column is

```math
 -\frac{i\eta}{H}g_t(x)\,(-\sin\theta,\cos\theta)(X_t)\,\theta'(X_t).
```

For Lipschitz $\theta$ this follows by bounded difference quotients in the translated spectral calculus. The spectral measure class of $X_t$ is Lebesgue since it is translated by every real number through the strongly continuous uniform shifts. In detail, translation covariance makes null projections translation invariant as a class. Integrating translated probabilities over the translation parameter yields Lebesgue measure, so a Lebesgue-null set has zero probability at every shift by continuity, and conversely. Thus almost-everywhere derivatives suffice. The exact cost follows from $\int a_t g_t^2=1/W_t$ and $`\|\theta'\|_\infty=\mathrm{Lip}\,\theta`$,

```math
 K_t(V)=\frac{\eta^2(\mathrm{Lip}\,\theta)^2}{2tH^2W_t}.
```

This profile minimizes $\int a_t g^2$ under $\int g=1$ by Cauchy–Schwarz. For $`0<L<\infty`$ use $\min(1,L_t/L)\theta$, which converges uniformly to $\theta$. Constant angles suffice at $L=0$ and any fixed finite slope fits eventually at $L=\infty$. The resulting answer probabilities converge to the proposed integrals. This is a terminal algebraic construction. Spatially separated components still require a causal implementation.

## 5. A closed optimum for displaced Gaussians

After centering, let the limiting densities $p_\pm$ be Gaussian with means $\pm d/2$ and common effective standard deviation $\sigma>0$, $d>0$. For $x>0$, $p_+(x)-p_-(x)>0$. Pair the two points $x,-x$ in (1). Writing $u=\theta(x)$ and $v=\theta(-x)$ gives
$$
 |\sin^2u-\sin^2v|=|\sin(u+v)\sin(u-v)|
 \le\sin(\min(2Lx,\pi/2)).
$$
The clipped ramp $\theta(x)=\max(0,\min(\pi/2,\pi/4+Lx))$ attains every pair simultaneously. Hence

```math
 C_L=\int_0^\infty [p_+(x)-p_-(x)]\,\sin(\min(2Lx,\pi/2))\,dx.
```

In particular $C_L/L\to d$ as $L\downarrow0$ by dominated convergence. Every finite slope loses some contrast compared with the unrestricted decision.

For $d=0.5$ the table gives optimal equal-prior success rounded to three decimals. These are model inputs.

| $L$ | $\sigma=0.10$ | $\sigma=0.20$ |
|---:|---:|---:|
| 0 | 0.500 | 0.500 |
| 1 | 0.735 | 0.721 |
| 2 | 0.889 | 0.825 |
| 4 | 0.972 | 0.874 |
| 8 | 0.989 | 0.889 |
| Unlimited | 0.994 | 0.894 |

Run `python check.py` for rational enclosures. In units $z=x/\sigma$, the difference of standard normal densities shifted by $\pm d/(2\sigma)$ and its first two derivatives are bounded in magnitude by $1,1,2$ respectively from the elementary Gaussian formulas. With $k=2L\sigma$, the capped sine is $C^1$ with derivative Lipschitz constant $k^2$. The product derivative thus has Lipschitz constant at most $2+2k+k^2$. For the unrestricted case use $1$ as the decision factor and $k=0$. The composite midpoint error on $[0,10]$ with spacing $1/n$ is at most $10(2+2k+k^2)/(24n^2)$ by integrating the first-order Taylor remainder. The tail is at most $e^{-7.5^2/2}/7.5<10^{-13}$. The check uses Machin's identity for $\pi$, alternating series and outward-rounded integer arithmetic.

[Six Lean statements](Cost.lean) verify the scalar contrast identity, paired upper bound, centered equality, rotation norm, profile penalty identity and proper-volume cancellation. The operator, asymptotic and integration arguments are written proofs.

