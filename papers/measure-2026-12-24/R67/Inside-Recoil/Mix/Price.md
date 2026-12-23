# What the common motion costs

**R67 · Companion to [the kinetic interaction](README.md)**  
[Interval calculation](check.py) · [Transcript](results.txt) · [Lean inequalities](Mix.lean)

Assume the same three profiles, width $4h$, angular charge $Q>0$ and an initially independent memory. Measure only that memory. In each alternative allow a prescribed $b_j(s)$ with $|b_j|\le a$, the same magnitude at each instant across alternatives. For the first result require equal signed area $\int b_j$ across alternatives. This removes any constant offset in the inverse kinetic coefficient. It is a robustness choice.

## 1. Sharp price for shrinking clock windows

Along any sequence $h\to0$ on which error for the three equally likely labels tends to zero in this class,
$$
                       \liminf aQh^3\ \ge\ \pi/6 .
$$
Profiles with $a\le1/4$ attain this limit. The claim counts conserved charge times bounded mixing strength, excluding the cost of distributing and reading a coherent switch.

**Lower bound.** On a subsequence with bounded product write $F_K=f_K^2$. Uniformly over the laws $F_K^{-1}=1+Ks^2+O(h^4)$ on $|s|\le2h$. After removal of the common area and a scalar phase for each law the phase of alternative $j$ is $Kx_j+O(aQh^5)$ where

```math
 x_j=Q\int b_j(s)(s^2-h^2)\,ds,\qquad
 |x_j|\le aQ h^3\int_{-2}^2 |u^2-1|\,du=4aQh^3 .
```

The subtraction uses the equal areas. Here $1$ is a median of $u^2$ on $[-2,2]$. The phase remainder tends to zero uniformly regardless of register dimension.

Give the receiver a purification of its input. Under the input weights of the alternatives let $X$ have values $x_j$. Near-perfect discrimination forces both overlaps $\mathbb E e^{iX}$ and $\mathbb E e^{2iX}$ to tend to zero. Indeed on each pair the decision error tends to zero. Separating one correct decision from the other outcomes and applying Cauchy–Schwarz to the two measurement effects bounds the absolute quantum overlap by a sum of square roots of errors.

If $4aQh^3\le B<2\pi/3$ along a subsequence, $Y=\cos X$ lies in $[l,1]$ for $l=\cos B>-1/2$. Thus

```math
 Y^2\le (1+l)Y-l,\qquad
 1+2l\le5d,\qquad
 d=\max\{|\mathbb E e^{iX}|,|\mathbb E e^{2iX}|\}.
```

The second inequality uses $1-d\le2\mathbb E Y^2$, $\mathbb E Y\le d$ and $1+l\le2$. This contradicts vanishing overlaps. [Matched.finite_price](Mix.lean) checks the finite weighted inequality from these real moment bounds. This uses [R66's angular argument](../../../R66/Array/README.md) with the generator range now derived from the kinetic interaction.

**Attainment.** On each half take $w=-1$ for $`|s|<h`$ and $+1$ for $h<|s|<2h$. The three profiles are $-aw$, $aw\mathrm{sgn}(-s)$ and $aw$. Their squares agree. Evenness of $F_K$ gives zero middle phase. With an equal superposition of the three alternatives the output amplitudes are $e^{ij\phi_K}/\sqrt3$, $j=-1,0,1$, with
$$
 \phi_K=2aQ[T_K(2h)-2T_K(h)],\qquad
 T_{-1}(s)=\tanh s,\quad T_0(s)=s,\quad T_1(s)=\tan s .
$$
Setting $aQh^3=\pi/6$ gives $\phi_K=2\pi K/3+O(h^2)$. Measure in the three Fourier vectors with amplitudes $e^{2\pi i j K/3}/\sqrt3$. The loss is
$$
 1-\left(\frac{1+2\cos(\phi_K-2\pi K/3)}3\right)^2=O(h^4).
$$
Taking $Q=\lceil 2\pi/(3h^3)\rceil$ and setting $a$ accordingly respects $a\le1/4$. With adjustable strength, clip the target amplitude to the available cap. A lower limit of at least $\pi/6$ on the available product then suffices. At $h=1/32$ the largest loss is below $1.12\times10^{-5}$, with $`Q=68\,630`$.

**Cost of equal areas.** With a known constant offset and the ability to remove each baseline phase, omit the median subtraction. Now $\int_{-2}^2u^2du=16/3$ gives $\liminf aQh^3\ge\pi/8$. Taking $w=1$ in all three schedules and undoing the known flat phases attains that limit. This assumes absolute accuracy of reference rotations even as their sizes grow.

## 2. Exact orthogonality at a finite setting

Use $h=1/8$ and take $w=+1$ on $th<|s|<(t+1)h$ and $-1$ on the rest of the window. Here $0\le t\le1$. For each law define
$$
 J_K(t)=2[T_K((1+t)h)-T_K(th)]-T_K(2h).
$$
The phase is $2aQJ_K$. The flat row vanishes for all $t$. Solve $J_1(t)+J_{-1}(t)=0$. At the certified root, $J_1>0$. Choosing $Q=8192$ and $a=\pi/(3QJ_1)$ gives exactly $-2\pi/3,0,2\pi/3$ for the three phases. All laws use the same control. This is calibration against the entire proposed family, not a parameter-free prediction.

[Arb interval arithmetic](check.py) brackets a sign change between dyadic endpoints after 88 bisections and encloses $J_1$ on that box away from zero. Continuity proves existence. The switch is near $0.7461979611484$, the coupling near $0.1080685355$. At the rounded settings $t=0.746197961$, $a=0.108068535$ the calculated loss is below $1.1\times10^{-16}$ in the exact clock-crossing model. This figure includes only rounding of these two parameters. Profile fabrication, a nonideal switch, phase reference errors and incomplete crossing have separate effects.

For smooth controls, replace every sign jump and endpoint by a short common magnitude taper to zero, preserving reflection symmetry. With a total $L^1$ change $\eta$ in each $b_j$, the phase change is bounded by $Q\eta/\min F$. This gives a finite accuracy condition. A family of tapers with equal areas can be obtained by smoothing the signed profile on each half with equal positive and negative ramps of equal removed area or by a small adjustment of switch locations. The discontinuous example itself uses a definite piecewise evolution. We do not assert that an arbitrary taper preserves exact orthogonality.

## 3. What the ideal clock does not settle

Restricting the gravity momentum to one finite interval controls the internal-time square root. It does not ensure finite moments of proper volume. [Angles §6](../Angles/README.md) identifies the Fourier obstruction. [The volume clock experiment](../Volume/README.md) formulates a different reduction with a finite-energy preparation and a probability of failing to finish the crossing. The exact claims about a complete crossing above do not automatically carry over to that preparation.
