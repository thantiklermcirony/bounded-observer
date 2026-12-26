# Fix the charges and let the rates emerge

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Dynamics](Motion.md) · [Rate interval](Band.md) · [Signal comparison](Radar.md) · [Checks](Pair.lean)

The [band proof](Band.md) can select any allowed rate ratio by changing the weights in a conserved constraint. An independent test should fix the preparation without prescribing the answer. Here we fix both charges in the independent phase model $\ell=0$ and minimize $F_b$. We obtain a unique limiting rate ratio, a bound on finite-charge deviations and an inverse formula for the relative cone factor. The assumption of constrained minimization remains consequential. Generic time evolution need not reach a minimizer.

## 1 · Eliminate momentum at fixed charges

Choose $q_i=n r_i$ where $n>0$ and $r_i>0$ are specified. Write $M_i=\int|\phi_i|^2$ and put $x_i=M_i/n$, $a_i=\tau_i r_i$. In the square identity (2) of [Band](Band.md) use separate multipliers $\omega_i=\tau_i^2 q_i/M_i$. Removing the phase ramps yields a minimum over **real nonnegative** profiles $u_i$ of masses $M_i$, with value

```math
 F_b=K-\gamma\int W+\frac n2\sum_i(x_i+a_i^2/x_i),\qquad
 K=\tfrac12\sum_i\int|\nabla u_i|_{H_i}^2. \tag{1}
```

Taking absolute values after the ramps never increases the gradient norm, by the real chain rule in coordinates diagonalizing each form. Conversely attach the ramps and momenta of [Band §3](Band.md) to any two real profiles. Their charges are exactly $q_i$. In (1), $W=u_1^2u_2^2/(1+u_1^2+u_2^2)$. No pointwise locking of intensities is imposed.

## 2 · A square identity and the prediction

The homogeneous function $h(X,Y)=XY/(X+Y)$, extended by zero at the origin, is concave. In fact its excess under addition of two nonzero arguments of totals $S,T$ and second-component fractions $p,r$ is $ST(p-r)^2/(S+T)$. Therefore $\int W\le h(M_1,M_2)$. The cost divided by $n$ is bounded below by

$$
 L(x)=\tfrac12\sum_i(x_i+a_i^2/x_i)-\gamma h(x_1,x_2).
$$

For $0\le p\le1$ define

$$
 s_1(p)=\sqrt{1-2\gamma p^2},\qquad s_2(p)=\sqrt{1-2\gamma(1-p)^2}.
$$

Use the unique interior solution

$$
 \frac{a_2}{a_1}=\frac{p}{1-p}\frac{s_2(p)}{s_1(p)}. \tag{2}
$$

The right side increases strictly from zero to infinity. Set $`x_i^*=a_i/s_i`$ and $\Lambda=a_1s_1+a_2s_2$. Direct expansion gives

$$
 L(x)-\Lambda=\sum_i\frac{(s_ix_i-a_i)^2}{2x_i}
  +\gamma\frac{(px_1-(1-p)x_2)^2}{x_1+x_2}. \tag{3}
$$

Equality holds exactly at $`x^*`$. The limiting positive rates and their ratio are

```math
 \omega_i^*=\tau_i s_i,\qquad Z_*=\frac{\omega_2^*}{\omega_1^*}
 =t f(p),\qquad t=\tau_2/\tau_1,\quad f=s_2/s_1 . \tag{4}
```

For **equal positive charges** no input weight depends on the two propagation laws. If $t>1$ then $p>1/2$ and $`Z_*>t>1`$. If $t<1$ then $`Z_*<t<1`$. At $t=1$ the limiting rates agree. Binding strengthens the relative rate difference in this preparation. Neither an individual clock at finite charge nor an arbitrary low-energy state has been assigned the limiting value.

## 3 · A finite preparation and an error bound

Let $\chi$ be the product of $\sqrt2\sin(\pi z_j)$ on the open unit cube, extended by zero. It has unit squared norm and derivative Gram matrix $\pi^2 I$. Try $`u_i(X)=\sqrt{n x_i^*/L_0^3}\,\chi(X/L_0)`$. The common shape makes the homogeneous overlap bound exact. The loss $h-W=h/(1+S)$ is at most $1/4$ per unit volume. Consequently, writing $I_n$ for the infimum,

```math
 0\le I_n/n-\Lambda\le\epsilon=
 \frac{\pi^2\sum_i x_i^*\mathrm{tr}(H_i)}{2L_0^2}+\frac{\gamma L_0^3}{4n}. \tag{5}
```

Choose $L_0=n^{1/5}$ or minimize the right side. Whenever $`\epsilon<a_1+a_2-\Lambda`$, the cost beats the two free thresholds and §4 gives attainment with stability. The difference on the right is strictly positive, so every sufficiently large $n$ works. For all minimizers put $\eta_i=\omega_i/\tau_i=a_i/x_i$. Each is at most one by [Band §2](Band.md). Equation (3) gives

$$
 \frac{a_i}{2\eta_i}(s_i-\eta_i)^2\le\epsilon,\qquad
 |\omega_i-\tau_i s_i|\le\tau_i\sqrt{2\epsilon/a_i}. \tag{6}
$$

This is a deterministic sufficient bound. Its slow $n^{-1/5}$ convergence may demand very large charges. It does not estimate the cost of building the measuring apparatus.

## 4 · Why neither charge escapes

Here are details of the compactness step, which is different from the single-constraint argument. Suppose $`I_n<n(a_1+a_2)`$. Every minimizing sequence of (1) has masses bounded away from zero and infinity by coercivity and the inverse mass terms. Pass to converging masses. Their limits are positive, and scaling each component by a factor tending to one makes its mass exactly the limiting value. This changes the cost by $o(1)$ by boundedness of the potential Hessian. We must minimize $K-\gamma\int W$ at these masses. Its infimum is negative by the strict trial and $(x_i+a_i^2/x_i)/2\ge a_i$.

**An overlapping limit.** For the real nonnegative profiles there is a translate with nonzero overlap in the weak limit. Otherwise $\sup_C\int_C u_1 u_2\to0$ on unit cubes by local compactness. On each cube interpolation gives

```math
 \int_C (u_1u_2)^2\le\|u_1u_2\|_{L^1(C)}^{1/2}
 \|u_1u_2\|_{L^3(C)}^{3/2}
 \le C_0\|u_1u_2\|_{L^1(C)}^{1/2}\|u\|_{H^1(C)}^3 .
```

Summation contradicts the positive lower overlap bound. Write $u$ for the translated weak limit and $R_j$ for the remainder. Masses, gradient and interaction split as in [Motion §3](Motion.md).

**No second concentration.** Any two real profile pairs $u,v$ can be merged into $z_i=(u_i^2+v_i^2)^{1/2}$ preserving summed masses. Each gradient cost is subadditive by Cauchy–Schwarz. The interaction is superadditive by the addition formula for $h$ and $W=h S/(1+S)$. Its gain is strictly positive wherever both components of the first profile and any component of the second are nonzero. If a translated remainder had a nonzero weak limit, translate it further by a fixed vector to overlap the positive set of the first profile. Such a displacement exists by integrating the intersection over translations of two bounded positive-measure subsets. Merge the first limit and that translated remainder sequence. Local strong convergence with a pointwise subsequence and Fatou's lemma give a strict gain bounded away from zero. Small mass corrections preserve the gain, contradicting minimality. Thus the remainder vanishes locally uniformly over translates, and its interaction tends to zero by cube interpolation.

**No diffuse missing mass.** At fixed mass limits the same gradient-minus-interaction infimum holds with upper mass bounds instead of equalities. Missing masses can be merged with arbitrarily spread profiles of arbitrarily small gradient cost. The weak limit therefore minimizes this relaxed problem, since the remainder contributes at most a vanishing attraction. If the first bound is slack the first variation in that component gives

$$
 -H_1:D^2 u_1=2\gamma f_1 u_1\ge0
$$

with positive source on a set of positive measure. Signed variations are permissible since taking absolute values preserves the costs. After a linear change of variables a nonnegative such $L^2$ function on three-space is impossible. Indeed choose a nonzero bounded compactly supported nonnegative part of the source. Its Newtonian potential has square-integrable gradient and lies in $L^6$. Comparison by testing the difference with its negative part in the homogeneous gradient space gives a lower bound by that potential, which decays only as a positive constant over radius. This contradicts $L^2$. The same applies to the second bound. Thus both masses converge strongly, and minimality then forces convergence of the gradients.

For general complex minimizing sequences use the actual masses and corresponding ramps in (1). The nonnegative velocity square and the loss in replacing a complex amplitude by its modulus tend to zero. Compactness of the moduli after translation gives tightness in $L^2$ and hence strong field convergence by local compactness. The ramp vectors converge and translation only contributes constant phases. The interaction converges, so weak lower semicontinuity and the minimum force convergence of the full gradient norms. The velocity square gives strong momentum convergence. Orbital stability follows by the exit argument of [Motion](Motion.md), correcting each charge separately. Variation under the two regular constraints gives the stated motion. The multiplier of each charge is exactly $\tau_i^2 q_i/M_i$ by the velocity equation and the equality case of the gradient bound, which has zero residual phase current.

## 5 · A comparison without prescribing a rate

For known $\gamma$ and $r=r_2/r_1$, combine (2) and (4) to remove the hidden $t$,

```math
 r Z_*=\frac{p}{1-p} f(p)^2,\qquad t=Z_*/f(p). \tag{7}
```

The first equation is strictly monotone. Recover $p$, then $C=t^2$. The map from $t$ to $`Z_*`$ is strictly increasing because both $p$ and $f$ increase. Intervals can therefore be propagated by endpoint inversion. In using finite data include (6) and all measurement errors, or test the forward prediction over candidate parameters as in [the numerical example](test.py). A single pair with unverified preparation cannot determine $t$ this way.

The [radar calculation](Radar.md) predicts changes of $C$ without using either internal rate. Equal-charge limiting rates independent of velocity on an open set therefore force identical propagation cones, by injectivity and [Band §4](Band.md). Merely finding one matched pair has no such implication. This theorem still assumes that the same individual charges can be prepared, that one has selected minimum-cost states and that phase increments can be compared. The given conservative dynamics supplies no general procedure for that selection.
