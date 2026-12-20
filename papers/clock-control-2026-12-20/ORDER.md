# Why time carries a different sign

[Illustrated account](Stability-and-the-Sky.pdf) · [Five orders](CutsAudit.md) · [Conservation](Conserve.md) · [Wave model](WAVES.md) · [Quantum test](Quanta.md) · [Sky test](DISPERSION.md)

A clock order limits which records can change a reading. A different test asks whether changing two records in opposite orders costs the same total generalized work. Either of two sets of assumptions makes a finite difference law local. Conservation fixes its form. Requiring every free curvature mode to remain bounded then singles out one sign against three and gives a strict limit on the tick.

**Scope.** We supply a distinguished tick, three other axes, a staggered registration, freely varied real inputs and a conservation rule. We do not deduce that nature uses this grid. Identifying the geometric reading with a physical source needs the [room argument](ROOMS.md) and its assumptions or an independent measurement.

## 1. Two ways to localize a reading

Use the parities, centred differences $d_i=\alpha_i(E_{e_i}-E_{-e_i})$, raw curvature $K$ and complementary loops $H$ in [the definitions](Conserve.md). A full step is $2e_i$ and $\alpha_i>0$. Take all finitely supported symmetric inputs $h$. The symmetric readings $W^{ij}$ are relative to zero, invariant in rule under even translations, and satisfy $\sum_i d_i W^{ij}=0$. An access order $g$ permits dependence only on records at displacement $z$ from the reading with $g\cdot z\le2|g_0|$. This is a support restriction on a local equation with one tick of look-ahead. A retarded solution is a separate object.

* **Route A.** Give the [five specified orders](CutsAudit.md), including two reverse orders, invariance under adding a gradient $G\xi$ with entries $d_i\xi_j+d_j\xi_i$ for compact $\xi$, and bounded calibration as in [the conservation proof](Conserve.md).
* **Route B.** Give the four forward orders $g=(6,5\sigma_1,5\sigma_2,5\sigma_3)$ with each $\sigma_i=\pm1$ and product $+1$. Each increases on a tick with at most one axial hop. Give continuous readings on every finite input slice and **reciprocity** as defined below.

For B attach to a change $v$ the work $\langle W(h),v\rangle=\sum_{x,i,j}W^{ij}(h,x)v_{ij}(x)$. The sum uses actual component positions and ordered indices, so mixed entries count twice. Require zero integrated work around every rectangle of two individual controls, at every background, with arbitrary sides. Work here refers to the space of records. Reversing physical time does not imply this condition.

Integrate from zero to $h$ along the controls, one coordinate at a time. Swapping adjacent segments leaves the integral unchanged by the rectangle test. Consecutive segments on one line combine by additivity, including backtracking. Thus the integral $S$ is well defined on every finite slice, compatible on overlaps. Varying each coordinate last proves $dS_h[v]=\langle W(h),v\rangle$. A continuously differentiable $S$ conversely implies the rectangle test. No second derivative is needed.

1. For a compact gradient, summation by parts gives $dS_h[G\xi]=-2\sum_{x,j}\xi_j\sum_i d_i W^{ij}=0$. Integrate along this line and differentiate $S(h+G\xi)=S(h)$ in every test direction. Thus $W(h+G\xi)=W(h)$.
2. If control B cannot change reading A, the work on opposite A sides of every rectangle cancels. The B sides must then have equal integrals. Shrinking the B length and using continuity shows that A cannot change B either. Consequently every possible dependence obeys $|g\cdot z|\le12$ for all four rows.

The four columns are orthogonal in the ordinary sum of products of their entries. Inverting the matrix gives $|z_0|\le2$, $|z_i|\le12/5$. This arithmetic identity assigns no physical length to an edge. Parity requires even coordinate sum. Enumerating the finite box leaves 41 offsets. Each excluded coordinate can be reset separately.

| Output type | Permitted inputs | Rank of restricted gradient | Rank of coincident loops |
|---|---:|---:|---:|
| Each diagonal | 60 | 54 | 6 |
| Each mixed | 49 | 47 | 2 |

[Exact elimination](Order.py) checks each component using [the rank routine](CutsAudit.py). The loops annihilate gradients because the differences commute. The ranks identify the whole kernel with the restricted gradients. Equal loops imply equal readings. The ranks at $(2,1,1,1)$ apply at every positive scale. Divide $h_{ij}$ by $\alpha_i\alpha_j$, $\xi_i$ by $\alpha_i$, and $K_{ij,kl}$ by $\alpha_i\alpha_j\alpha_k\alpha_l$ to reduce to unit scales. The same argument applies to route A.

[A bounded reader](Reader.md) gives a further route to two-sided support if live access, retained-state reversibility and fading under repeatable inputs are imposed. It still needs the gradient condition separately.

## 2. The entire local family

The [conservation proof](Conserve.md) uses the 21 independent variations among 24 loop slots around a column. The three exact relations force four additive functions. Bounded calibration in A or continuity in B makes them linear. Thus for real constants $p_a$,

```math
 W^{ij}=\sum_{a\notin\{i,j\}}p_a H_{ia,ja}.
```

All four generators obey B. Indeed
$$
 H_{ia,ja}=-\sum_{k,l,m,n}\epsilon_{iakl}\epsilon_{jamn}d_kd_m h_{ln}.
$$
Exchanging $(i,j)$ with $(l,n)$ changes two alternating signs. The product of two commuting skew-adjoint differences is self-adjoint. Hence $S=\langle h,W(h)\rangle/2$ works.

**The cost is observable in the model.** Delay the entire response by one tick at $p=(-1,1,1,1)$ and $\alpha=(2,1,1,1)$. It still passes all forward cuts and conservation. Vary A, the entry $h_{11}(0)$, and B, $h_{22}(4e_0)$. The coefficient from A to the delayed B reading is $-4$, the return coefficient zero. Unit changes in the order A up, B up, A down, B down give work $-4$. The undelayed law gives zero. A physical test needs independently controlled inputs and independently calibrated conjugate readings. Computing both sides from the same assumed action cannot verify reciprocity in nature.

**Why a simple minimum fails.** Every diagonal reading is independent of its own diagonal input. For distinct $i,j,k,l$, the cross coefficient between $h_{ii}(0)$ and $h_{jj}(2e_k)$ is $-p_l\alpha_k^2$. When $p_l\ne0$ the quadratic action on this plane has zero diagonal and opposite nonzero eigenvalues. Neither a convex nor a concave potential on all these controls can supply the law. For example a log partition function with linear couplings has covariance as Hessian. Constrained variations, additional fields and nonlinear controls remain open.

**Lower bound for access alone.** With at most three common linear orders of slopes $|g_i|<|g_0|$, a nonzero real common null direction exists. By the [even approximation argument](CutsAudit.md), arbitrarily large even translations $u$ have ranks arbitrarily close to zero in every order. The spatial contraction $V^{ij}=H_{i0,j0}$ has strictly positive slack in each cut since it uses only spatial differences. The mean of $V(x+u)$ and $V(x-u)$ passes all cuts, is conserved and is reciprocal since opposite translations are transposes. A distant impulse distinguishes it from a coincident law. Four is minimal in B for this localization argument before wave stability is imposed.

## 3. Bounded waves select a sign and a strict limit

**[P] Conditional theorem.** Extend the local rule to unrestricted histories. Require every source-free single real spatial Fourier mode to have bounded curvature for all integer ticks, including the homogeneous mode and the alternating corner. Allow arbitrary time dependence that solves the equation. Boundedness is mode by mode. The exact criterion is
$$
p_0p_1p_2p_3\ne0,\qquad b_i=-\frac{p_0}{p_i}\frac{\alpha_i^2}{\alpha_0^2}>0\quad(i=1,2,3),\qquad \sum_{i=1}^3 b_i<1.
$$

**Exclude degeneracies.** For any spatial $i$ use only $h_{jk}=h_{kj}$ depending on time and $x_i$, with $j,k$ the two remaining spatial indices. Substitution leaves only the mixed equation $(p_i d_0^2+p_0 d_i^2)h_{jk}=0$. If $p_i=0$, a spatially uniform cubic time history gives growing second differences. With all spatial coefficients nonzero but $p_0=0$, a nonzero spatial frequency times the tick number gives growing spatial curvature. For wrong relative sign the axial recurrence below has a negative parameter and an exponentially growing solution. Thus the selected time coefficient must have opposite sign to each spatial one. The overall sign is free.

**Reduce to curvature.** For nonsingular $P=\mathrm{diag}(p)$ put $R_{ij}=\sum_a K_{ai,aj}/p_a$ and $G_{ij}=R_{ij}-P_{ij}\sum_a R_{aa}/(2p_a)$. Expanding complementary pairs gives $W^{ij}=-\det(P)G_{ij}/(p_i p_j)$ entrywise. For a mixed entry the two complementary signs give the minus sign. For a diagonal entry the trace subtraction cancels precisely the pairs containing that index. Vacuum thus implies $R=0$ by taking the weighted trace. Expanding it as in [the wave calculation](WAVES.md) shows that $\sum_a d_a^2h/p_a$ is a symmetrized gradient. Apply $K$ to obtain $\sum_a d_a^2 K/p_a=0$.

Evaluate a spatial phase $\exp(\mathrm i\sum_i k_i x_i/2)$ at the true doubled position $x$. Each scalar curvature amplitude satisfies
$$
 u_{n+1}=(2-4q)u_n-u_{n-1},\qquad q=\sum_{i=1}^3 b_i\sin^2(k_i/2).
$$
For $`0<q<1`$, the invariant $(1-q)(u-v)^2+q(u+v)^2$ for successive real amplitudes is positive definite. Apply separately to real and imaginary parts. At zero spatial frequency $R_{ij}=0$ for spatial indices forces all spatial second time differences to vanish, so homogeneous curvature is zero. This proves sufficiency.

**Show the upper endpoint really fails.** At $k=(\pi,\pi,\pi)$ rescale $h_{ij}$ by dividing by $\sqrt{|p_i p_j|}$ and differences by $\sqrt{|p_i|}$. This reduces weighted Ricci to the one-sign-against-three form, up to an overall sign. In these variables set the time entries to zero and choose a nonzero trace-free spatial tensor transverse to $`(\alpha_i/\sqrt{|p_i|})_{i=1}^3`$. Take the difference of projections on two orthonormal perpendicular directions. Multiply by the spatial phase and the scalar recurrence. The trace and divergence vanish so this is a vacuum solution. The phase is real on the spatial tensor sites. The curvature contains $-d_0^2 h_{ij}$, a nonzero multiple of the amplitude for $q>0$. At $q=1$ the solution $n(-1)^n$ grows. At $q>1$ a root has magnitude greater than one. Here $q=\sum b_i$. [The integer example](Order.txt) at $p=(-1,3,3,3)$ and unit scales gives electric curvature of magnitude $4|n|$. Restricting initial states or rejecting that mode changes the theorem.

The first ten [Lean theorems](Signature.lean) check the scalar invariant, coercivity, growth bounds, sign implication and angular inequalities. The locality, tensor reduction and existence of the modes are written proofs with finite checks.

## 4. Can stability replace one of the four orders?

**Counterexample when auxiliary fields are allowed.** Take the stable example $L$ above with $p=(-1,1,1,1)$ and $\alpha=(2,1,1,1)$. Drop the all-positive row. Translation by $u=(10,12,12,12)$ has zero rank for each remaining order. Write $T$ for this translation. Let
$$
 A=3-T-T^{-1},\qquad F=\sum_{r\in\mathbb Z}\frac{\lambda^{|r|}}{\sqrt5}T^r,\qquad \lambda=(3-\sqrt5)/2 .
$$
The identity $\lambda^2-3\lambda+1=0$ and the central coefficient give $AF=1$. The weights sum to one. On compact changes $W=FLh$ is reciprocal, conserved and passes all three orders. It preserves a constant response on extended profiles. A unit $h_{11}$ at $u+2e_0$ gives $W^{22}(0)=-4\lambda/\sqrt5$. The dropped order assigns rank 252, well beyond 12.

To avoid requiring convergence on arbitrary vacuum histories, introduce a second tensor $s$ with action $\langle s,Lh\rangle-\langle s,ALs\rangle/2$ on compact variations. Its local equations are $W=Ls$ and $Lh=ALs$. On compact inputs choose the decaying solution $s=Fh$. In vacuum the local equations force $Ls=Lh=0$ on every formal history. Conversely $s=0$ admits every original vacuum solution. Both curvatures obey the same stability test. A [shorter shift](Shift.md) subsequently settled the finite direct question too. The [three-order classification](Strip.md) identifies its one extra coefficient among finite linear stable laws.

## 5. What an observer can identify

Three nonzero axial phase readings give $b_i=\sin^2(\omega_i/2)/\sin^2(k_i/2)$, where $\omega_i$ is angular phase per tick. With known scales this fixes three ratios of the four coefficients. Every oblique phase is then a check on the sum law. Multiplying the entire response by a constant leaves every free wave unchanged. The absolute coupling needs a source.

The example in section 4 gives three quarters for the sum. These are selected parameters. [The two radiative modes](Quanta.md) admit a conditional quantization and expose two limits on locality. [The dispersion test](DISPERSION.md) asks what one would observe if the grid were physical. A numerical grid that is refined away carries no such prediction.
