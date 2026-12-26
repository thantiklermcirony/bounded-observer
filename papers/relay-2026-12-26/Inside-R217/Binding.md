# A record can travel on one field's binding energy

**Daniel John Murray · The Bounded Observer · R217 · Analytical draft for review**

[Guide](README.md) · [Readable shares](Budget.md) · [Clock law](Quadratic.md) · [Exact arithmetic](binding.py) · [Output](binding.txt)

## 1 · Which assumption carried the earlier result?

In the mixed example of R216 the only attractive energy came from overlap between two fields. If both fields can also bind through their own intensities, arbitrarily small positive self-attraction suffices to keep the charge needed for a bound state uniformly finite over the entire common velocity range. This holds for arbitrary relative displacements, shapes and orientations of the two velocity ellipsoids. With nested ellipsoids even the inner field alone can supply all the attraction.

Here is a sharper classification for the family below, assuming at least one attraction coefficient is positive.

- **Equal cones.** A fixed finite charge suffices.
- **Different cones.** A fixed finite charge suffices exactly when every field with a boundary patch strictly inside the other velocity ellipsoid has positive self-attraction.

By *a fixed charge suffices* we mean that, at each strictly admissible velocity, the same finite charge permits a strict gap below the unbound cost and an orbitally stable set of constrained minimizers. The necessity argument excludes even attainment of the infimum at bounded charge near the obstructing patch. The preparation may depend on velocity. Neither the lab energy nor the size or sensitivity of a reader is held fixed.

The construction allows the second field's contribution to a record to shrink. [The readout question](Budget.md) therefore adds a condition of independent physical interest.

## 2 · The model and the charge constraint

Use two classical complex fields $\phi_1,\phi_2$ on three spatial coordinates $X$ with one lab time. Equivalently each field is a real pair with internal rotation $i$. Give each field a constant positive definite form $G_i$ on spatial covectors and a drift $\alpha_i$. The open velocity ellipsoids are

```math
 E_i=\{b:\delta_i(b)>0\},\qquad
 \delta_i=1-w_i^TG_i^{-1}w_i,\quad w_i=b-\alpha_i,\quad
 H_i=G_i-w_iw_i^T .
```

Choose lab velocity zero in $U=E_1\cap E_2$. Each $H_i$ is positive definite on $U$. There is no common spatial metric assumption. Put $x=|\phi_1|^2$, $y=|\phi_2|^2$, $S=x+y$ and use

$$
 V=\frac{S+|\phi_1-\phi_2|^2}{2}-N,\qquad
 N=\gamma\frac{xy}{1+S}+\kappa_1\frac{x^2}{1+x}+\kappa_2\frac{y^2}{1+y}.
$$

Assume $\gamma,\kappa_i\ge0$. Require

$$
 c=\min_{0\le z\le1}
 \big[2-2\sqrt{z(1-z)}-2\gamma z(1-z)-2\kappa_1(1-z)-2\kappa_2z\big]>0 .
$$

Indeed $V\ge cS/2$ follows by aligning phases and replacing each denominator by its quadratic part. At $\kappa_1=\kappa_2=\kappa$, $c=1-\gamma/2-2\kappa$. The mixed R216 law is $\kappa_1=\kappa_2=0$ with $0<\gamma<1/2$.

Let $D_i=\partial_t+\alpha_i\cdot\nabla$, $\pi_i=D_i\phi_i$ and impose $D_i\pi_i-G_i:D_X^2\phi_i+\nabla_{\phi_i}V=0$ using real internal gradients. With integrals over all of space, define

```math
\begin{aligned}
 Q &=\mathrm{Im}\sum_i\int\overline{\phi_i}\pi_i,\qquad
 P_j=-\mathrm{Re}\sum_i\int\overline{\pi_i}\partial_j\phi_i,\\
 F_b&=\tfrac12\sum_i\int\big(|\pi_i+w_i\cdot\nabla\phi_i|^2+
                 |\nabla\phi_i|_{H_i}^2\big)+\int V=F_0-b\cdot P .
\end{aligned}
```

The internal charge $Q$ is conserved since the two mixing torques cancel and $N$ is independently phase invariant. Differentiating $P$ and $F_0$ gives zero by the equations and spatial integration by parts. The identities extend by density to the energy space $H^1\times L^2$. For clarity, the Hessian of $N$ in the real field variables is bounded by direct differentiation. Its gradient is globally Lipschitz and vanishes at zero. In drift-corrected spatial coordinates each free propagator is a linear change of the ordinary wave propagator. The inhomogeneous energy estimate and time integration of the field velocities give local contraction, continuation to all finite times and continuity on bounded time intervals. For each fixed interior $b$, $F_b$ controls the squared energy norm by ellipticity and $V\ge cS/2$.

Write $F_2=F_b+\int N$ for the full quadratic cost and define

$$
 \tau=\inf_{Q>0}F_2/Q,\qquad I_b(q)=\inf_{Q=q}F_b .
$$

Here $q>0$ and $\tau$ depends on $b$. Both quadratic and full costs dominate a positive constant times $|Q|$ at fixed $b$. Scaling amplitudes gives $I_b(q)\le\tau q$. We call $I_b(q)<\tau q$ strict binding.

## 3 · A single construction even at intersecting fronts

Use the Fourier convention $\nabla\mapsto ik$. Completing the momentum square in $2(F_2-\lambda Q)$ leaves the squared norms of $\pi_i+w_i\cdot\nabla\phi_i-i\lambda\phi_i$ and a real symmetric matrix acting on the field Fourier amplitudes. Its off-diagonal entries are $-1$ and its diagonal entries are

```math
 A_i=2-\lambda^2+2\lambda w_i\cdot k+k^T H_i k
 =2-\lambda^2/\delta_i+|k+\lambda H_i^{-1}w_i|_{H_i}^2.
```

At $\lambda=\tau$ the matrix is positive semidefinite everywhere. Otherwise a Fourier packet near a negative value with the momentum square zero gives negative action, impossible by the definition of $\tau$. Its smaller eigenvalue vanishes at a finite $`k_*`$ because of growth at infinity and continuity in $\lambda$. Strict positivity would allow increasing $\tau$. Also $\tau<\sqrt{2\delta_i}$ for each $i$, since at that trial value one diagonal reaches zero with determinant $-1$.

At $`k_*`$ write a unit kernel vector as $(\sqrt{p_1},\sqrt{p_2})$, with $p_i>0$ and $\sum p_i=1$. This is possible because the coupling is negative off the diagonal. Set

$$
 H=\sum_i p_i H_i,\quad w=\sum_i p_i w_i,\quad
 m=2-2\sqrt{p_1p_2}\in[1,2].
$$

At this fixed vector the scalar symbol is nonnegative everywhere and zero at $`k_*`$. Minimizing that quadratic in $k$ gives

```math
 k_*=-\tau H^{-1}w,\qquad
 \tau^2(1+w^TH^{-1}w)=m . \tag{1}
```

Choose $`\chi(z)=\prod_{j=1}^3(1-|z_j|)_+`$, with squared integral $8/27$, fourth-power integral $8/125$ and squared-gradient integral $8/3$. Let $L>0$ and take

```math
 \phi_i=\sqrt{p_i}\,e^{ik_*\cdot X}\chi(H^{-1/2}X/L),\qquad
 \pi_i=i\tau\phi_i-w_i\cdot\nabla\phi_i .
```

Divide integrals by $J=L^3\sqrt{\det H}$. The carrier cost vanishes by the kernel equation. The real envelope removes mixed terms linear in its gradient, so by (1)

```math
 \frac{F_2-\tau Q}{J}=\frac4{3L^2},\qquad
 \frac QJ=\frac8{27}(\tau-w\cdot k_*)=\frac{8m}{27\tau}.
```

In particular the charge is positive. The apparent divergence of $1/\tau$ cancels in the charge itself. The determinant lemma gives

```math
 Q=\frac8{27} L^3\sqrt{m\det(H+ww^T)},\qquad
 0<H+ww^T=\sum p_iG_i-\sum p_i(w_i-w)(w_i-w)^T\le G_1+G_2 .
```

Thus $Q\le(8/27)L^3\sqrt{2\det(G_1+G_2)}$. This estimate is uniform over the entire open intersection, including sequences approaching two fronts at the same time. It never chooses one ellipsoid's normal as a preferred axis.

**Both fields bind.** If $\kappa=\min\kappa_i>0$ then $N\ge\kappa\chi^4/4$ on the trial, since $\sum p_i^2\ge1/2$ and each denominator is at most two. Choose $L=10/\sqrt\kappa$. Then

$$
 \frac{F_b-\tau Q}{J}\le-\frac{\kappa}{375},\qquad
 \frac{F_b}{Q}\le\tau\left(1-\frac{9\kappa}{2000}\right).
$$

Scaling all fields and momenta by the same factor at least one cannot increase $F_b/Q$, by the explicit nonlinear terms. Therefore the **single charge**

```math
 q_*=\frac{8000}{27}\sqrt{2\det(G_1+G_2)}\,\kappa^{-3/2} \tag{2}
```

suffices at all velocities. This is a sufficient bound in the given volume convention. It is finite for every fixed positive $\kappa$, and diverges as that parameter tends to zero.

**Only the field of the inner ellipsoid binds.** Suppose $E_1\subseteq E_2$ and $\kappa_1>0$. At the free kernel the two diagonal entries are $\sqrt{p_2/p_1},\sqrt{p_1/p_2}$. If $p_1\le p_2$ then $A_2\le1$. Put $`d_i=\sqrt{k_*^TG_i k_*}`$ and $`q_i'=\tau-w_i\cdot k_*`$. Since $A_i=2+d_i^2-(q_i')^2$ and $q_i'>-d_i$, one has $q_2'>d_2$. Ellipsoid inclusion orders the support values in direction $`-k_*`$, giving

```math
 d_1-q_1'=d_1-\alpha_1\cdot k_*+b\cdot k_*-\tau
 \le d_2-q_2'<0 .
```

Hence $A_1<2$, which forces $p_1>1/5$. This bound also holds when $p_1>p_2$. Consequently $N\ge\kappa_1\chi^4/30$ since $p_1^2/(1+p_1)\ge1/30$. The choice $L=40/\sqrt{\kappa_1}$ gives $(F_b-\tau Q)/J\le-\kappa_1/1000$. Use the same determinant bound and upward rescaling. The argument includes internal tangency. Interchanging labels covers the other nesting order.

**Only the overlap binds, equal cones.** Now $p_1=p_2=1/2$ and $N\ge\gamma\chi^4/8$. For $\gamma>0$, $L=20/\sqrt\gamma$ suffices. If all attraction coefficients vanish there is no strict gap at any charge.

## 4 · From trial fields to actual moving solutions

Fix $b$ and write $I=I_b$. Scaling a state with $Q=1$ by $\sqrt q$ gives quadratic cost $qF_2$ minus a sum of integrals proportional to $q^2 A/(1+qD)$ with $(A,D)=(xy,S),(x^2,x),(y^2,y)$. Each integrand has second derivative $2A/(1+qD)^3\ge0$. The infimum of the resulting concave functions is concave. Extend $I$ to zero by zero and to negative charges evenly by conjugation. On the positive axis it is continuous, and its secant slopes are bounded below by a positive constant by comparing to a right endpoint tending to infinity and using coercivity.

Suppose $I(q)<\tau q$. Along a minimizing sequence $\int N$ stays bounded below away from zero. Uniform $H^1$ bounds give $\int_{S>R} N\le C/R^2$ by the three-dimensional Sobolev inequality. For $\theta>1$, common amplitude scaling by $\sqrt\theta$ gains relative to $\theta F_b$ the sum of the original attractive densities multiplied individually by $\theta(\theta-1)/(1+\theta D)$. The gain stays positive uniformly on the sequence by fixing $R$ large first. Hence $I(\theta q)<\theta I(q)$. For $`0<p<q`$, either $I(p)=\tau p$ or this same strict scaling applies at $p$. In both cases $I(p)/p>I(q)/q$. This proves strict subadditivity at $q$.

After translations there is a nonzero weak limit along a subsequence. Otherwise the largest field mass on any unit cube tends to zero by local compactness. On cubes, interpolation and the local Sobolev inequality give

```math
 \int|\Phi|^{10/3}\le C\sup_K\|\Phi\|_{L^2(K)}^{4/3}\|\Phi\|_{H^1}^2,\qquad \Phi=(\phi_1,\phi_2).
```

Interpolation with bounded $L^6$ would give vanishing $L^4$, impossible since $N\le C|\Phi|^4$. Quadratic quantities split between the weak limit and the remainder up to vanishing errors. The interaction splits too, since the bounded Hessian yields $|N(A+B)-N(A)-N(B)|\le C|A||B|$. Use local strong $L^2$ convergence of the remainder and the small tail of the fixed limit.

If the weak limit has charge $p$, strict subadditivity excludes $`0<p<q`$. Strict increase and evenness exclude $p<0$ and $p>q$. At $p=0$ the nonzero limit still costs strictly positive energy, leaving too little for the remainder. Hence $p=q$ and the remainder cost vanishes. Coercivity gives strong convergence modulo common translation. The set of minimizers is orbitally stable. Indeed states at a proposed exit from a fixed neighbourhood for data approaching this set have charges tending to $q$ and costs tending to $I(q)$ by conservation. Rescaling by factors tending to one restores the charge, changes the states by a vanishing amount, and makes a minimizing sequence. Compactness contradicts exit.

The regular charge constraint gives a multiplier $\omega$ for $F_b-\omega Q$. Momentum variation gives $\pi_i+w_i\cdot\nabla\phi_i=i\omega\phi_i$. The spatial variation is the equation for the profile of the solution $\phi_i(t,X)=e^{i\omega t}\phi_i(0,X-bt)$ by substitution. A missing field would force the other to vanish by the linear mixing term. The common rate is positive because amplitude scaling gives a concave upper support for $I$ with slope $\omega$ at $q$, and its slope is at least the positive lower bound on right secants. Both fields are present at each fixed velocity. Their relative contributions need not have a uniform lower bound.

## 5 · Why an exposed field needs some attraction of its own

Suppose a patch of the first boundary lies strictly inside $E_2$, and $\kappa_1=0$. Put $a=\delta_1\downarrow0$ near a compact subpatch. We show that any positive-charge state with $F_b\le\tau q$ has $q\ge C a^{-1/2}$ for small $a$, with $C>0$ independent of velocity there. This weaker version of the R216 growth argument works for the entire coercive range of the remaining coefficients.

Make a fixed spatial change setting $G_1=I$, then rotate to $`w_1=\sqrt{1-a}\,e_1`$. The fixed volume factor is absorbed in constants. Write $u=\phi_1,v=\phi_2$, and $G=F_2-\tau Q$. At the threshold the matrix from §3 has entries $A=A_1,D=A_2$. The second spatial form is uniformly positive. We give the Fourier estimate

```math
 \|v\|_6^2\le C G . \tag{3}
```

For $|k|\le 1/(40\sqrt a)$, the low region, $A\ge1.9$ for sufficiently small $a$ since $\tau<\sqrt{2a}$. Also $D\ge 2-O(a)+c_0|k|^2$ for some $c_0>0$ everywhere by completing half its gradient square. Thus the low matrix controls $(1+|k|^2)|\widehat v|^2$ there by completing the square in $\widehat u$.

On the complementary high region let $m_0=A-1/D$. The full quadratic excess controls

$$
 \int_{\rm high} (m_0|\widehat u|^2+D|\widehat v-D^{-1}\widehat u|^2).
$$

Here $D^{-1}=O(a)$ and its second derivatives are $O(a^2)$ by differentiating the inverse quadratic. At a zero $`k_*`$ of $m_0$, necessarily high,

```math
 2-\tau^2/a+|k_*-k_0|_{H_1}^2=O(a),\qquad
 k_0=-\tau H_1^{-1}w_1,\quad H_1=\mathrm{diag}(a,1,1).
```

Both terms are nonnegative, so $`\sqrt a\,|k_0|\to\sqrt2`$ and $`|k_*-k_0|=O(1)`$. On the ball of radius $1/(2\sqrt a)$ around $k_0$ the Hessian of $m_0$ dominates $H_1$. This ball lies in the high region for small $a$. Taylor expansion about its minimum $`k_*`$ gives $`m_0\ge c_1|k-k_*|_{H_1}^2`$ there. Elsewhere on the high region $`|k-k_0|_{H_1}^2\ge1/4`$, absorbing $D^{-1}=O(a)$ and the $O(\sqrt a)$ shift in the $H_1$ norm. The same lower bound holds there after decreasing $c_1$.

The low part of $v$ and the high remainder with transform $\widehat v-D^{-1}\widehat u$ now satisfy (3) separately by the usual Sobolev inequality. For $z$ with transform $`\mathbf{1}_{\rm high}D^{-1}\widehat u`$, remove the phase $`e^{ik_*\cdot X}`$ and use $`X_1=\sqrt a\,s`$ in the same inequality. This yields

```math
 \|z\|_6^2\le C a^{-1/3}\int_{\rm high}|k-k_*|_{H_1}^2 D^{-2}|\widehat u|^2
 \le C a^{5/3} G .
```

Together these prove (3).

Finally $`M=\int S\le 2\tau q/c\le C\sqrt a\,q`$ by coercivity, and $N\le(\gamma+\kappa_2)\min(S,1)|v|^2$ because the first field cannot bind alone. By Hölder and (3),

```math
 G\le\int N\le C M^{2/3}\|v\|_6^2\le C a^{1/3} q^{2/3} G .
```

The quadratic excess $G$ is positive for every nonzero state since the symbol is positive definite except at a single wavevector in this regime. Cancelling proves the charge obstruction.

For unequal ellipsoids, either one is contained in the other or each has a patch inside the other. This follows by following segments from a common interior point to points outside the other closure. Thus §3 and §5 exhaust the possibilities. Section 5 excludes all attained minima at bounded charge near a patch with no self-attraction. It does not exclude every transient or driven signal.

## 6 · What the counterexample leaves intact

At $\kappa_1=\kappa_2=0$ and $\gamma>0$ the attraction requires overlap. Equation (2) does not have a finite limit as the new coefficients vanish. The uniform construction therefore coexists with the R216 obstruction for the original law. The [clock calculation](Quadratic.md) asks a different question. Even when one conserved charge suffices to carry a record, is its rate compatible with a single metric?

The argument uses an energy and charge minimization method in the tradition of [Coleman's Q-balls](https://doi.org/10.1016/0550-3213(85)90286-X) and [Benci and Fortunato's minimization approach](https://arxiv.org/abs/1111.1888). The common-envelope construction, hypotheses and limits are given explicitly here.
