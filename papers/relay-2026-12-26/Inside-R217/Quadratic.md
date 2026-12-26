# A finite bound state need not keep metric time

**Daniel John Murray · The Bounded Observer · R217 · Analytical draft for review**

[Guide](README.md) · [Uniform binding](Binding.md) · [Readout](Budget.md) · [Exact checks](binding.py) · [Output](binding.txt)

A constant spacetime metric evaluates the squared length of $(1,b)$ by a quadratic in the velocity $b$. If a clock tracks that length with a constant calibration, its squared rate must have this form. In the self-binding example the same finite charge can support a rotating state over the whole velocity range even when no quadratic fits its phase rates. Four speeds suffice to show the failure. A phase comparison still needs an instrument and a time reference.

## 1 · Result and hypotheses

Use the two mixed classical fields of [Binding §§2–4](Binding.md). Write $G_i>0$, $w_i=b-\alpha_i$, $\delta_i=1-w_i^TG_i^{-1}w_i$, $H_i=G_i-w_iw_i^T$ and $`U=\{\delta_1>0,\delta_2>0\}`$. Assume $U$ is nonempty and take the lab at zero within it. The spatial profiles have finite energy. Charge is $Q=\sum_i\int\mathrm{Im}(\bar\phi_i\pi_i)$ and the cost at prescribed $Q=q>0$ is

```math
 F_b=\tfrac12\sum_i\int (|\pi_i+w_i\cdot\nabla\phi_i|^2+|\nabla\phi_i|_{H_i}^2)+\int V .
```

Consider $\gamma,\kappa_1,\kappa_2\ge0$, at least one positive, with

$$
 V=\tfrac12(S+|\phi_1-\phi_2|^2)-\gamma\frac{xy}{1+S}
       -\kappa_1\frac{x^2}{1+x}-\kappa_2\frac{y^2}{1+y},
 \quad x=|\phi_1|^2,\quad y=|\phi_2|^2,\quad S=x+y .
$$

For $0\le z\le1$ put

$$
 M(z)=2-2\sqrt{z(1-z)}-2\gamma z(1-z)-2\kappa_1(1-z)-2\kappa_2z,\qquad
 c=\min_z M(z)>0 .
$$

At each fixed $b$, all sufficiently large charges admit minimizing states with a common phase multiplier $\omega>0$, moving as $e^{i\omega t}\phi_i(0,X-bt)$. The threshold Fourier mode in [Binding §3](Binding.md) has both components nonzero. At fixed velocity a sufficiently broad compact envelope about that mode gains more attraction than its gradient cost, whatever the positive coefficient. The compactness proof in [Binding §4](Binding.md) then applies. Write $\Lambda(b)$ for the limiting rate as $q\to\infty$.

**Theorem.** The limit exists independently of which minimizing states are chosen. Its square is a polynomial of degree at most two throughout $U$ if and only if the two propagation cones coincide. The crucial input is that the most economical homogeneous potential uses both fields. The self-attraction strengths can differ.

## 2 · Bounds without a single-wave hypothesis

Let $V_\infty$ replace the three attractions by $\gamma xy/S,\kappa_1 x,\kappa_2 y$ with zero convention at $S=0$. Define $F_b^\infty$ accordingly and let $\Lambda=\inf_{Q>0}F_b^\infty/Q$. The potential difference is nonnegative and bounded by $\gamma/4+\kappa_1+\kappa_2$ per unit volume. Thus

$$
 \Lambda\le I_b(q)/q,\qquad \lim_{q\to\infty}I_b(q)/q=\Lambda ,
$$

where $I_b(q)=\inf_{Q=q}F_b$. For the upper limit scale a compactly supported positive-charge trial by the square root of the desired charge ratio. The extra cost per charge tends to zero. Compact trials suffice by density since $V_\infty$ is homogeneous of degree two with bounded derivative on the unit sphere.

Writing $x_1=x,x_2=y$, the amplitude variation at a minimizing state gives

$$
 I_b(q)-\omega q
 =\int\left(\gamma\frac{xy}{(1+S)^2}
 +\sum_i\kappa_i\frac{x_i^2}{(1+x_i)^2}\right)
 \le F_b-F_b^\infty \le I_b(q)-\Lambda q .
$$

Consequently $\Lambda\le\omega\le I_b(q)/q$ at every such state. No differentiability of $I_b$ is needed.

For the lower bound at arbitrary trial rate $\lambda$ complete the momentum and spatial squares in $2(F_b^\infty-\lambda Q)$. In field $i$ they are the squared norms of $\pi_i+w_i\cdot\nabla\phi_i-i\lambda\phi_i$ and $\nabla\phi_i+i\lambda H_i^{-1}w_i\phi_i$, the latter in $H_i$. The remainder is $2V_\infty-\lambda^2\sum_i x_i/\delta_i$ since $1+w_i^T H_i^{-1} w_i=1/\delta_i$. At $S>0$, $2V_\infty\ge S M(y/S)$. This gives the left inequality in

```math
 \boxed{\min_{0\le z\le1}\frac{M(z)}{(1-z)/\delta_1+z/\delta_2}
 \ \le\ \Lambda^2\ \le\
 \min\{c,M(0)\delta_1,M(1)\delta_2\}.} \tag{1}
```

For the upper bound use a common broad real envelope of constant field proportions achieving $c$, and $`\pi_i=i\sqrt c\,\phi_i`$. The real gradients produce no cross current, and their squared energy per mass tends to zero. Each remaining trial uses only one field $i$ with its own plane-wave ramp $e^{-i\lambda (H_i^{-1}w_i)\cdot X}$ and momentum $i\lambda\phi_i-w_i\cdot\nabla\phi_i$ at the proposed positive endpoint rate. Only the broad envelope gradient costs excess action. These are variational trials, with no requirement that they be exact solutions.

## 3 · Why different cones break the quadratic law

The minimum of $M$ lies strictly below both endpoint values. The decrease from the square root on moving a little inside either end dominates all finite linear corrections there. Thus when $\delta_1<\delta_2$ inequality (1) gives

$$
 \Lambda^2> c\delta_1 . \tag{2}
$$

Equality in the lower estimate would require $M(z)=c$ and $z=0$ at the same point. Compactness makes the inequality strict. The same holds with the fields exchanged.

If the ellipsoids are identical, their normalized quadratics $\delta_i$ are identical. A convenient proof changes one ellipsoid to the unit ball. Any quadratic vanishing on an open patch of its sphere vanishes on the whole sphere by real analyticity. Comparing opposite points removes the linear part, and testing the axes and normalized pairwise sums fixes the quadratic part to a multiple of the identity. Thus the two $\delta_i$ are proportional, and both have maximum one. Their centres and matrices agree. In this case $\Lambda^2=c\delta_1$. Use the minimizing proportions from $M$, a common optimal ramp and momenta as above to attain the lower bound in the broad-envelope limit.

Now suppose the cones differ. A segment from a common interior point to a point of one open ellipsoid outside the other's closure exhibits an exposed patch of one boundary inside the other. There are two cases.

- **Neither contains the other.** Both boundaries have such a patch. A polynomial $P$ agreeing with $\Lambda^2$ in $U$ would vanish on both patches by the upper bound in (1). The sphere argument forces a quadratic $P$ to be a multiple of each $\delta_i$. Since $P$ is positive inside, that would force the ellipsoids to coincide.
- **One contains the other.** Label the inside ellipsoid 1. The exposed patch gives $P=K\delta_1$. At its centre $b=\alpha_1$, (1) implies $K\le c$. There are also velocities near the patch where $\delta_1<\delta_2$. Equation (2) then forces $K>c$, a contradiction. Internal tangency changes neither step.

This proves the claim even if the absolute size of the two preassigned self-attractions is very different. The proof concerns the entire common interior. Quadratic agreement on some smaller set of velocities would require separate analysis.

## 4 · Four measurements can witness the failure

For unequal cones there must exist a line in $U$ and four distinct points on it where the limiting squared rates fail quadratic interpolation. Otherwise on each line the values at three fixed points would determine the whole restriction. On any small open box inside $U$, interpolation separately along the three axes then writes the function as a polynomial of degree at most two in each coordinate. Higher total degrees vanish because restrictions to every line have degree at most two. Overlapping boxes give one common quadratic on the connected interior, contrary to §3. Any fixed strict failure persists at sufficiently large finite charges since all choices of minimizing rates converge at each of those four points.

The nested case gives an explicit way to choose the measurements. Choose an exposed endpoint of the inner ellipsoid and parameterize its diameter by $b(t)=\alpha_1+t d$, $`-1<t<1`$, with that endpoint at $t=1$. Here $\delta_1=1-t^2$. Choose $`0<r<1`$ with $\delta_1(r)<\delta_2(r)$. For $`r<s<1`$ any quadratic $P$ along the diameter obeys

$$
 P(r)=A P(0)+B P(s)+D P(-s),\quad
 A=1-r^2/s^2,\quad B=\frac{r(r+s)}{2s^2},\quad D=\frac{r(r-s)}{2s^2}.
$$

Use $R(t)=\Lambda(b(t))^2$. Since $D<0$, the right side for the three calibration readings is at most $Ac+B M(0)(1-s^2)$. As $s$ tends to one this tends to $c(1-r^2)$, strictly below the lower bound for $R(r)$ in (1). Choose $s$ sufficiently close to one. Both endpoint measurements are still at interior velocities. No cone intersection needs to be reached.

### An explicit finite-charge check

Take no drifts, $G_1=I,G_2=4I$, $\gamma=1/4,\kappa_1=\kappa_2=1/8$ and $q=10^{10}$. This exceeds the uniform sufficient charge in [Binding (2)](Binding.md), so minimizers exist at all admissible velocities. Here $c=5/8$. Let $R_q(t)$ be **any** squared minimizing phase rate along a fixed axis. Use $r=4/5,s=199/200$.

1. At $r$, $\delta_1=9/25$ and $\delta_2=21/25$. Because $2V_\infty\ge c S+|\phi_1-\phi_2|^2$, the remainder after completing squares at $\lambda^2=29/100$ has diagonal lower coefficients $1+c-\lambda^2/\delta_i$ and off-diagonal $-1$. The diagonals are positive and their product exceeds one. The same holds for a small increase in $\lambda^2$, so $R_q(r)\ge\Lambda(r)^2>29/100$.
2. At rest choose $\phi_i=T\chi(X/L)$ and $\pi_i=i\nu\phi_i$, using the tent in [Binding §3](Binding.md), $T=L=100$ and $\nu=4/5$. The trial charge $2\nu T^2L^3(8/27)$ is below $q$, so upward amplitude scaling preserves its upper cost ratio. The support volume is $8L^3$. The homogeneous cost plus the bounded correction yields

$$
 \omega(0)\le \frac{\nu^2+c}{2\nu}
 +\frac{(5/2)(8/3)/L^2+8(\gamma/4+\kappa_1+\kappa_2)/T^2}{2\nu(8/27)} .
$$

The square of this bound is below $63/100$.
3. At either outer speed, $`0<R_q(\pm s)\le\tau(\pm s)^2<2(1-s^2)`$ by the linear threshold.

Thus one finite experiment in this model obeys

$$
 \boxed{R_q(r)-A R_q(0)-B R_q(s)-D R_q(-s)>1/20.}
$$

The absolute coefficients sum to less than $11/5$. Every quadratic fit therefore misses at least one squared rate by more than $1/44$ in these units. A protocol with uniform absolute errors below $1/44$ in squared rates preserves the positive sign of this particular residual. To reject a fitted quadratic under bounded errors using actual data, check that the measured residual exceeds the propagated error bound. Include velocity uncertainty and any calibration errors in that comparison. [Rational checks](binding.py) · [Recorded output](binding.txt).

## 5 · A whole range of single-charge exclusions

Fix any finite positive charge admitting strict minimizing states throughout $U$. Choose any such state at each velocity. For distinct non-nested cones the bound $\omega^2<\tau^2\le 2\delta_i$ follows by testing the linear threshold in each pure channel. The two exposed patches therefore exclude every quadratic by the same argument as in §3.

For nested cones take field 1 inside. Suppose $m_1=2-2\kappa_1\ge1$, as in §4. At an exposed inner patch, $a=\delta_1\downarrow0$, we claim

$$
 \liminf \omega^2/a\ \ge\ m_1.
$$

Write $B=I_b(q)-\omega q$ for the amplitude defect in §2. In $2(F_b-B)$ the total subtracted for slow self-attraction is at most $2\kappa_1x$, since $x^2/(1+x)+x^2/(1+x)^2\le x$. The remaining attractions and their defects subtract at most $C\min(S,1)y$. By coercivity and the threshold bound $`\int S\le C\sqrt a\, q`$. Hölder and the three-dimensional Sobolev inequality give

```math
 \int \min(S,1)y\le C(\sqrt a\,q)^{2/3}\|\nabla\phi_2\|_2^2 .
```

Since $H_2$ stays uniformly positive, this loss is absorbed by half the second gradient term at fixed $q$ and sufficiently small $a$. Thus $2\omega q$ dominates the quadratic energy with masses $m_1,2$, mixing $-2\mathrm{Re}(\bar\phi_1\phi_2)$, and gradient forms $H_1,H_2/2$.

Subtract $2\lambda Q$ with $\lambda^2=(m_1-\epsilon)a$, $`0<\epsilon<m_1`$, $\lambda>0$. After completing the momentum square the comparison Fourier matrix has off-diagonal $-1$ and diagonals

$$
 A=m_1-\lambda^2+2\lambda w_1\cdot k+k^TH_1 k,\qquad
 D=2-\lambda^2+2\lambda w_2\cdot k+k^TH_2 k/2.
$$

Completing the spatial square gives $A\ge\epsilon$. Also $D\ge 2-O(a)+c_0|k|^2$ for fixed $c_0>0$. Outside a fixed ball this gives $AD>1$. Inside the ball $A\ge m_1-O(\sqrt a)$, so $AD>1$ there too for sufficiently small $a$. Hence $\omega q\ge\lambda q$. Letting $\epsilon$ tend to zero proves the claim.

A quadratic would have to be $K\delta_1$. At $b=\alpha_1$ the equal-amplitude, zero-wave-number linear trial gives $K=\omega^2<\tau^2\le1$. Near the patch the claim forces $K\ge m_1\ge1$, a contradiction. This leaves nested parameters with $m_1<1$ open at fixed charge. The large-charge result in §3 covers those parameters too.

## 6 · Scope

The limiting argument needs only a coercive homogeneous comparison with an interior mixed minimum strictly below both pure values, constant-proportion trials, and convergence of the constrained rates. Removing those conditions can change the result. For instance two uncoupled fields in nested cones can minimize by using one field only. A single scalar limiting rate could then follow just the inner metric. At zero attraction the threshold need not be attained. At $c\le0$ the coercive estimates used here no longer apply.

The tests use the same lab time convention at all velocities. A common rescaling preserves the quadratic question and rescales the numerical margins. Independent recalibration at each velocity could erase the effect. Comparing actual phases would require sensing, phase tracking, preparation and location control. These are predictions for the specified matter equations. They leave open a metric background with composition-dependent clocks, alternative dynamics and the need to identify any physical system implementing the model.
