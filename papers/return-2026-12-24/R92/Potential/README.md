# Can a potential keep the clock aligned with light?

Daniel John Murray · Bounded Observer programme · R92

[Overview](../README.md) · [Earlier obstruction](../../R91/Frame/README.md) · [Local example](../Rigidity/README.md) · [Data](../Sky/README.md) · [Lean](Potential.lean) · [Results](results.txt)

A potential can supply the missing clock force locally. Here is the local classification in the quadratic four-coordinate model without assuming homogeneous cosmology at the start.

## 1 · Geometry forces homogeneity

Keep the full-rank frame of R91 with central phase $\alpha$, unit three-sphere metric $\gamma$ and target cost $`h=A\,d\alpha^2+B\,\gamma`$, $A,B>0$. Suppose its order cone is the physical light cone at every event. In local field coordinates

$$
g=q^{-2} g_0,\qquad g_0=-d\alpha^2+\gamma,\qquad q>0.
$$

Allow an arbitrary smooth potential $V$ for the frame. Keep a constant coupling $\kappa>0$, a cosmological constant $\Lambda$, the canonical quadratic field term and no other sources. The trace-reversed equation is

$$
\mathrm{Ric}(g)=(\Lambda+\kappa V)g+\kappa h .
$$

Use the four-dimensional conformal Ricci formula

```math
\mathrm{Ric}(g)=\mathrm{Ric}(g_0)+2q^{-1}\mathrm{Hess}_0 q+
\left(q^{-1}\Box_0q-3q^{-2}|dq|_0^2\right)g_0 .
```

Mixed components give $\partial_i\partial_\alpha q=0$, so locally $q=F(\alpha)+P(x)$. The trace-free spatial part gives $`\mathrm{Hess}_\gamma P=\lambda(x)\gamma`$. Divergence, using $\mathrm{Ric}(\gamma)=2\gamma$, gives $d\lambda=-dP$. Add the time equation and the spatial one along a unit vector. The terms proportional to $g_0$ cancel, leaving

$$
F''+\lambda+Dq=0,\qquad D=1-\kappa(A+B)/2.
$$

The spatial derivative is $(D-1)dP=0$. Positivity of the material coupling and both costs implies $D<1$. Thus **all spatial dependence drops out**, even when the potential could depend on the spatial labels.

## 2 · All allowed local expansions

Write prime for $d/d\alpha$. We obtain $q''+Dq=0$ and a constant $E=q'^2+Dq^2$. The remaining time equation gives

```math
V=\frac{3E-\Lambda}{\kappa}+Aq^2,\qquad
a=1/q,\quad dt=a\,d\alpha,\quad H=-q',\qquad
\boxed{\ H^2=E-D/a^2.\ }
```

These equations are sufficient locally. Substitute them into both Ricci components, or use the [algebraic checks](check.py). The wave-map equation $`h\,\tau=dV`$ holds since its time component is $2Aqq'$ and the spatial components vanish. The static branch requires $D=0$ and constant $q$. Every nonconstant local branch requires a nonconstant potential on the sampled patch.

## 3 · The periodicity test

For either R91 realization the two-mode chart is $e^{i\alpha}S$, $S\in SU(2)$, possibly with an additional spectator or projective identification. In each case $(\alpha+\pi,-S)$ represents the same point. Assume $V$ is a single-valued real-analytic function on the entire connected frame target. Its lift to $\mathbb R\times SU(2)$ coincides on an open set with the analytic function above, so it coincides everywhere by continuation. In particular $q^2$ as analytically continued must be $\pi$-periodic. No global spacetime coordinates are required for this argument.

For $D<0$ a nonzero exponential combination squared cannot be periodic. At $D=0$ the square of an affine function is periodic only in the constant case. At $`0<D<1`$ a nonzero sine-cosine combination squared has least period $\pi/\sqrt D>\pi$. Therefore **even a local expanding patch is impossible under that global analytic assumption**. If the phase is unwrapped, an additional field carries a winding number, or a smooth potential agrees with the required shape only on a short interval, that step can fail. A finite determinant harmonic is analytic and does not evade it.

## 4 · A separate test when periodicity is relaxed

Even the larger family with local potentials or unwrapped clocks obeys the boxed two-power law. [The distance calculation](../Sky/README.md) uses the archived DESI DR2 BAO summaries. Under the stated redshift and shared-ruler assumptions, it excludes that bare expansion history. Supplying additional stress can change the expansion law. Supplying extra stress without a clock force still leaves the free field obstruction of R91. These are logically independent tests.

The [Lean file](Potential.lean) checks the spatial coefficient obstruction given the differentiated identities, the Ricci balances, the derivative of the conserved quantity and the positive-frequency contradiction. Curvature formulas, continuation and the trigonometric reduction remain written arguments.
