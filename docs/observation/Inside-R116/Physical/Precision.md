[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R116/Physical/Precision.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# How much can a nearly preserved record hide?

[Two-copy experiment](README.md) · [Calculations](../../../../papers/observation-2026-12-24/Inside-R116/Physical/precision.py) · [Results](../../../../papers/observation-2026-12-24/Inside-R116/Physical/precision.txt) · [Timing lemmas](../../../../papers/observation-2026-12-24/Inside-R116/Physical/Time.lean) · [Purity bound](../../../../papers/observation-2026-12-24/Inside-R116/Bridge.lean) · [Six directions](../Six/README.md)

Use the positive frequencies within **one traveling sign group** at a time. With access to both groups this handles an unknown common drift. Folding both groups together before testing can reject a perfectly shared tilted cone. The following comparisons all concern a fixed background.

## 1. What can be hidden by timing?

Suppose that every mode has strictly positive preparation weight. In the [two-copy calculation](README.md), the best possible recovery at a fixed delay $\kappa$ is perfect precisely when all $\cos^2(\kappa v_j)$ agree. Thus for any two modes $x,y$ each setting makes $\kappa(x-y)$ or $\kappa(x+y)$ an integer multiple of $\pi$. At three positive settings with pairwise irrational ratios two must use the same choice. The corresponding difference or sum is zero, which gives $x=y$ for nonnegative speeds. This step and the two-setting literal test are proved in [Lean](../../../../papers/observation-2026-12-24/Inside-R116/Physical/Time.lean).

**Two settings can always fool the optimal decoder test if speeds are unbounded.** At delays $a,b$ take $x-y=\pi/a$, $x+y=m\pi/b$ with an integer $m>b/a$. Both speeds are positive and distinct and both effects scalar. For a literal second exchange measurement only differences matter, so two irrationally related delays suffice and one always admits a $2\pi$ alias. With known speeds in $[0,V]$, one delay in $(0,\pi/(2V)]$ suffices for either test. An irrational control ratio is a mathematical idealization. Finite discrete sampling with tolerances can miss very fast modes.

There is a finite-duration alternative for the literal read. Choose the delay uniformly in $[0,K]$, with the same initial weights on every run. No time label is needed for this decision. Integration gives

```math
 \bar P=\sum_{j<l}p_jp_l\left(1-\frac{\sin(K(v_j-v_l))}{K(v_j-v_l)}\right)
```

with continuous value at zero. Every unequal pair contributes positively. Suppose $`p_j\ge p_*>0`$ and $`\bar P\le e<p_*^2(1-1/\pi)`$. For the extreme pair let $z=K(\max v-\min v)$. Necessarily $z<\pi$ since $\sin z/z\le1/\pi$ beyond that point. Using $1-\cos u\ge2u^2/\pi^2$ up to $\pi$ inside the average gives

```math
 \max v-\min v\le \frac{\pi}{Kp_*}\sqrt{3e/2}.
```

An exact continuous distribution is an assumption. A verified lower bound on the probability of sampling every relevant contrast would serve the same role. Unsupported modes can always be hidden.

## 2. An exact equilibrium bound

In a complete band of known dimension $d\ge2$, let $x>0$ be inverse temperature times the known energy scale. Let $Q$ be the mean swap sign on two independent restricted Gibbs copies. It equals their single-copy purity. Put $\Delta=\max v-\min v$, $r=\exp(x\Delta)$ and write the two extreme probabilities as $t,rt$. With $k=d-2$ other probabilities $p_i$, $q=1+r^2$ and $W=kq+(1+r)^2$, normalization yields
$$
 W(W Q-q)=q\big(Wt-(1+r)\big)^2+\sum_i (W p_i-q)^2.
$$
The minimum is attained by $t=(1+r)/W$ with all other probabilities $q/W$, which lie between the extremes. Every strictly positive list is a Gibbs list for suitable energies up to a common shift. Thus
$$
 \boxed{Q\ge\frac{1}{d-1+\mathrm{sech}(x\Delta)}}.
$$
The finite-sum inequality and attaining algebra are checked by **sharp_purity** and **attainable** in [Lean](../../../../papers/observation-2026-12-24/Inside-R116/Bridge.lean). A valid upper confidence limit $Q\le b$ with $1/d\le b<1/(d-1)$ gives
$$
 \boxed{\Delta\le x^{-1}\mathrm{arcosh}\left(\frac{b}{1-(d-1)b}\right)}.
$$
No finite bound follows from this upper limit alone for $b\ge1/(d-1)$. For unknown $d$ the exact two-temperature equality remains decisive, but a small difference alone is insufficient. The spectrum $(1,1+M)$ makes both purities approach one as $M$ grows, at any two fixed positive inverse temperatures.

For $N$ independent signs in $`\{-1,1\}`$ at one calibrated setting a conservative one-sided limit is the sample mean plus $\sqrt{2\log(1/\alpha)/N}$ with failure probability at most $\alpha$. This follows from the exponential moment bound for a centered variable of range two, $\mathbb E\exp[t(S-\mathbb E S)]\le\exp(t^2/2)$, since the second derivative of the log moment generating function is a tilted variance at most one. Include systematics separately and allocate the total failure probability over all settings. These bounds have no force without the preparation assumptions.

## 3. A worked distinction from the earlier wave law

The R111 example compares a unit reference with a wave $X$ in a background with two other scalar gradients. The interaction is quadratic in the three-form $d\phi\wedge dZ\wedge dX$. On the chosen launch plateau its normalized principal wave equation is
$$
 u_{tt}-u_{xx}-(1-\eta/48)(u_{yy}+u_{zz})=0,\qquad 0\le\eta\le12.
$$
To see the factor, use $ds^2=L^2(-dT^2+dx^2)+T(dy^2+dz^2)$, $\phi=\log T$, $Z=x$, $X$ constant. In coordinate volume the baseline quadratic terms are $(u_T^2-u_x^2-L^2|\nabla_\perp u|^2/T)/2$. The extra term is $\eta|\nabla_\perp u|^2/(2T^2L^2)$. Transforming to local proper coordinates gives $1-\eta/(TL^4)$ at $T=3,L=2$. The comparison assumes a reference without that extra term. It concerns a frozen launch, distinct from propagation across the evolving plateau.

Take equal weights for the two species in one traveling sector. At $\kappa=\pi/2$ even the optimal receiver has the same error as the literal second exchange measurement. The last column uses thermal weights instead in that same sector.

| Coupling | Speed gap | Flip probability | Trials for 95% chance of at least one flip | Gibbs swap mean at $x=3$ |
|---|---|---|---|---|
| 0 | 0 | 0 | Impossible | 0.500000 |
| 1 | 0.010471 | 0.00003382 | 88,581 | 0.500123 |
| 6 | 0.064586 | 0.00128543 | 2,330 | 0.504664 |
| 12 | 0.133975 | 0.00551558 | 542 | 0.519661 |

The count is the first integer $N$ with $(1-P)^N\le0.05$, assuming independent ideal pairs and zero baseline flips. With real control errors an isolated flip could come from the apparatus. These numbers are model predictions. No experiment or measured bound on $\eta$ is reported.
