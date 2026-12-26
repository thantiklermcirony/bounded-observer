# Can a localized record move?

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Rate interval](Band.md) · [Fixed charges](Pair.md) · [Mixed fields](Limit.md)

We extend the two-field example in R215 by allowing both wave operators to carry their own directional information. No boost transformation is used. We look for motion in which the spatial pattern translates at constant velocity and each internal pair of real components rotates steadily. We ask which rates can coexist in a finite-energy, spatially localized pair. This is a classical analysis on flat translation space with three spatial labels and one common time parameter.

## 1 · The supplied dynamics

Write the pairs as complex fields $\phi_1=u,\phi_2=v$. Multiplication by $i$ rotates a pair through a quarter turn. For $x=|u|^2,y=|v|^2,S=x+y$ take

$$
 W=\frac{xy}{1+S},\quad V=\frac S2+\frac\ell2|u-v|^2-\gamma W,\qquad 0<\gamma<1/2,\qquad \ell=0,1 .
$$

For each field supply a positive definite matrix $G_i$ on spatial covectors and a drift vector $\alpha_i$. Assume the lab velocity is strictly inside both cones. Equivalently $G_i-\alpha_i\alpha_i^T>0$. Take

$$
 D_i=\partial_t+\alpha_i\cdot\nabla,\quad \pi_i=D_i\phi_i,\quad
 D_i\pi_i-G_i:D^2_x\phi_i+\nabla_{\phi_i}V=0 .
$$

The last gradient is the real two-component gradient. The constant kinetic forms, internal norms, coordinate volume, common mass unit and potential are assumptions. The specialization $\alpha_i=0$, $G_1=I,G_2=4I$ is R215. The present calculation allows unequal, nonconcentric and nonproportional cones, with no spatial ruler shared in advance. Ordinary coordinate norms in estimates do not calibrate a measurement.

Write real inner products as dots, use $`|\nabla\phi|_G^2`$ for the sum over the two real components, and integrate over the whole spatial chart. The energy, momentum and internal rotation charges are

```math
\begin{aligned}
 E&=\frac12\sum_i\int (|\pi_i|^2+|\nabla\phi_i|_{G_i}^2-2\pi_i\cdot(\alpha_i\cdot\nabla\phi_i))+\int V,\\
 P_j&=-\sum_i\int\pi_i\cdot\partial_j\phi_i,\qquad
 Q_i=\int (i\phi_i)\cdot\pi_i .
\end{aligned}
```

Each $Q_i$ is conserved at $\ell=0$. At $\ell=1$ only their sum is used since $\dot Q_1=\int\mathrm{Im}(\bar u v)=-\dot Q_2$. For $E$ differentiate, integrate the gradient term by parts and use $\partial_t\phi_i=\pi_i-\alpha_i\cdot\nabla\phi_i$, giving cancellation by the equation. For $P_j$ the drift terms integrate to zero and the remaining terms are spatial derivatives of the squared velocities, gradients and potential. The charge formulas follow by skew symmetry.

All these operations extend from smooth data to $H^1\times L^2$ by continuity. Indeed the Hessian of $W$ is bounded by degree counting in the differentiated rational functions. The force vanishes at the origin and is globally Lipschitz, mapping $L^2$ to $L^2$. The free propagators are ordinary wave propagators in linearly changed spatial coordinates with a translation. The energy estimate with an $L^1_tL^2_x$ source, and integration in time for the field norm, give a contraction on short intervals and continuation on all finite intervals. This also gives finite-time continuous dependence.

## 2 · The moving cost

For a velocity $b$ in both open cones put

$$
 w_i=b-\alpha_i,\quad \tau_i^2=1-w_i^T G_i^{-1}w_i>0,\quad
 H_i=G_i-w_i w_i^T,\quad F_b=E-b\cdot P .
$$

Both $H_i$ are positive definite. The factor $\tau_i$ is just a name for a positive square root at this stage. Completing squares gives

```math
 F_b=\frac12\sum_i\int (|\pi_i+w_i\cdot\nabla\phi_i|^2+|\nabla\phi_i|_{H_i}^2)+\int V .
```

Hence $F_b$ controls the energy norm squared at fixed $b$, since $V\ge(1/2-\gamma/4) S$. Choose weights $l_i>0$ and $Q=l_1 Q_1+l_2 Q_2$. Use $l_1=l_2=1$ with mixing. Without mixing the two signs may be changed independently by conjugating the fields. Write $F_2=F_b+\gamma\int W$, the purely quadratic part, and define

$$
 \tau=\inf_{Q>0} F_2/Q,\qquad I(q)=\inf_{Q=q} F_b,\quad q>0 .
$$

The first infimum is strictly positive by coercivity and finite by trial. Thus $c q\le I(q)\le\tau q$ for some $c>0$. Conjugation of the pair extends the infimum evenly to negative charge. At zero charge the infimum is zero.

## 3 · Binding implies a compact family

**Claim.** If $I(q)<\tau q$, every minimizing sequence has a strongly convergent subsequence after common spatial translations. The family of minimizers is orbitally stable in the energy space.

To see the role of charge, take any profile and momentum with $Q=1$ and scale both by $\sqrt q$. The cost becomes

$$
 q F_2-\gamma\int \frac{q^2xy}{1+q S}.
$$

This is concave in $q\ge0$ since $(q^2/(1+qS))''=2/(1+qS)^3$. The infimum of concave functions is concave. Thus $I$ is continuous and increasing with secant slopes at least $c$ (compare with a right endpoint tending to infinity). At a binding charge the ratio decreases strictly under enlargement. Indeed along a minimizing sequence $\int W$ is bounded below away from zero. The uniform $H^1$ bound gives $\int_{S>L}W\le C/L^2$ by Sobolev. For $\theta>1$ the gain against multiplying the cost by $\theta$ under amplitude scaling by $\sqrt\theta$ is

$$
 \gamma\theta(\theta-1)\int W/(1+\theta S).
$$

It stays positive uniformly by taking $L$ large first. Hence $I(\theta q)<\theta I(q)$. For every $`0<p<q`$ either $I(p)=\tau p$ or strict scaling applies at $p$. Both yield $I(p)/p>I(q)/q$. Consequently $`I(q)<I(p)+I(q-p)`$.

There is a nonzero weak limit after translations and passage to a subsequence. Otherwise the largest field mass on a unit cube tends to zero by local compactness. Interpolation on cubes gives $`\int|\Phi|^{10/3}\le C\sup_K\|\Phi\|_{L^2(K)}^{4/3}\|\Phi\|_{H^1}^2`$ with $\Phi=(u,v)$. Interpolating with bounded $L^6$ would give vanishing $L^4$ and contradict the overlap bound.

Let the weak limit have charge $p$. Quadratic integrals split between the limit and remainder with errors tending to zero. So does the interaction since the bounded Hessian gives $|W(U+R)-W(U)-W(R)|\le C|U||R|$, controlled by local strong $L^2$ convergence and the small tail of the limit. Strict subadditivity excludes $`0<p<q`$. Monotonicity excludes $p>q$ and $p<0$. A nonzero weak limit of charge zero still costs strictly positive energy, so that case is excluded too. The limit therefore has charge $q$ and the remainder cost vanishes. Coercivity proves strong convergence.

At a proposed exit from a fixed neighbourhood for data approaching the minimizing set, conserved costs and charges tend to $I(q)$ and $q$. Rescale the exit states by $\sqrt{q/q_j}\to1$ to restore the exact charge. Coercivity and continuity on bounded sets show that the rescaled states form a minimizing sequence, contradicting exit. This proves stability of the set. It allows translation, phase drift and changes between nearby profiles.

## 4 · The resulting motion

The constraint is regular by amplitude scaling. The Euler equation for $F_b-\omega Q$ gives

$$
 \pi_i+w_i\cdot\nabla\phi_i=i\omega l_i\phi_i,\qquad
 \phi_i(t,X)=e^{i\omega l_i t}\phi_i(0,X-bt).
$$

For the second assertion, the Hamiltonian vector field of $F_b-\omega Q$ vanishes there. The generators of $P$ and $Q$ translate and rotate both the fields and their momenta, with these symmetries commuting and preserving the energy. Equivalently insert the displayed motion in the original equations. The resulting profile equations are the spatial variations. The translation and phase derivatives hold weakly, which suffices by uniqueness.

Differentiating the amplitude trial at the constrained optimum gives

$$
 \omega q=I(q)-\gamma\int W/(1+S).
$$

The trial is an upper support for $I$ and agrees at $q$. Its slope there is at least $c$ by the positive lower bound on secant slopes to the right. Both fields are nonzero by binding. Thus $`0<c\le\omega<I(q)/q<\tau`$.

For a comoving sampler the oriented local reading is $(i\phi_i)\cdot(\partial_t+b\cdot\nabla)\phi_i=\omega l_i|\phi_i|^2$. Each integrated share stays positive. At fixed parameters and binding charge, compactness supplies a uniform finite moving region containing a positive share of both, up to placement. Continuity gives the same sign on nearby states after recentering. This is weaker than an accurate clock with controlled drift. A phase needs a reference or a transducer. All rotation-invariant observables of a single steady common phase at a comoving point are stationary. The [radar analysis](Radar.md) specifies additional operations used to compare time.

The variational method follows the energy and charge approach to solitary waves. See [Coleman on Q-balls](https://doi.org/10.1016/0550-3213(85)90286-X) and [Benci and Fortunato on minimization](https://arxiv.org/abs/1111.1888). The effects of different principal forms and charge constraints are worked out here.
