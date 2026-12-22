[All studies](../../ORDER.md) · [Original source](../../collection/Reading-Law/Budget.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The least expansion compatible with a sustained flux

**Bounded Observer • 21 December 2026 • Research derivation for independent review**  
[Guide](README.md) · [The geometric estimate](Band.md) · [Attaining data and competitors](Examples.md) · [Checks](Checks.md)

## 1. What is being minimized

The last [calculation](../Sourced-Room/Minimum.md) minimized the integral of matter energy over a finite ball of readings. Here the comparison is different. Fix the intensity of the source, the material clock calibration and the density of labels. Put **one local ceiling** on matter energy. Ask for the least possible upper bound on the magnitude of expansion or contraction anywhere on a complete initial slice. Minimizing this particular expense is an extra choice. No observer axiom requires Nature to do so.

We take the following classical branch from [the earlier work](../Sourced-Room/Target.md).

* An oriented complete, connected, smooth, noncompact spatial three-manifold $(M,h)$ without boundary. We give the argument for one end and finite first Betti number. A slice diffeomorphic to $\mathbb R^3$ suffices. $K$ denotes extrinsic curvature, $`\theta=\mathrm{tr}\,K`$ with positive expansion, and $`H_*=\sup|\theta|/3`$. Use $8\pi G_{\rm Newton}=1$ and zero cosmological constant.
* Three scalar position fields forming a regular oriented map $\phi$ to a three-dimensional material manifold with positive kinetic metric $G$. The proper Jacobian equals $J=a^3>0$. A separate canonical scalar clock has spatially constant value and normal rate $w>0$ initially.
* One Abelian field with closed ordinary magnetic two-form and the shifted field $\widehat B$ of [the covariant law](../Sourced-Room/Dynamics.md). The material two-form $L$ satisfies $`dL=g\,d{\rm vol}_G`$. Consequently $`\mathrm{div}_h\widehat B=s=gJ`$, where $s\ne0$ is constant. This is not an external magnetic charge.
* The local normal energy density $\rho$ obeys $\rho\le\rho_{\rm cap}<\infty$. It is the sum of $w^2/2$, $`|d\phi|_{h,G}^2/2`$, $|\widehat B|^2/2$ and nonnegative terms $\rho_+$, including shifted triplet momenta and electric displacement. We may set $\rho_+=0$ for the constructions. Momentum and Hamiltonian constraints hold. We do not demand a fixed spatial metric, preferred centre, isotropy, constant expansion or a preassigned $G$.

Define

```math
 \rho_0=(3a^2+w^2)/2,\quad
 T=2(\rho_{\rm cap}-\rho_0),\quad
 t_0=\sqrt{3/2}\,|s|,\qquad t_*=\min(T,t_0).
```

By the arithmetic and geometric means of the three squared stretches, $|d\phi|^2\ge3a^2$. Thus $|\widehat B|^2\le T$. If $T\le0$ there is no such source. Below assume $T>0$. Changing the sign of the shifted field if necessary, use $B$ with $`\mathrm{div}\,B=|s|`$.

## 2. Result

Across this class the infimum is attained and equals

```math
 \boxed{\displaystyle
 \inf H_*^2=\frac{\rho_0}{3}+
       \frac{t_*}{6}+\frac{s^2}{4t_*}.} \tag{1}
```

In the generous-budget regime $T\ge t_0$ the increment is $|s|/\sqrt6$. Tighter local energy ceilings force *more* expansion or contraction. The construction attaining (1) has a hyperbolic material geometry and hyperbolic spatial slice. Their length scales differ by $a$. The lower bound allows nonhomogeneous competitors with neither geometry prescribed. Global uniqueness requires more than this inequality.

The argument uses a geometric separator result from [Munteanu and Wang, §2](https://arxiv.org/pdf/2607.06508#page=3). The new application here keeps the variable scalar curvature inside a quadratic form. [Band](Band.md) supplies that step and the finite-size version. This is a mathematical claim under review, not an empirical determination of a cosmic expansion rate.

## 3. Why no competitor can do better

Let $\mathcal R$ denote spatial scalar curvature. The Hamiltonian constraint gives the pointwise identity

```math
 \mathcal R=2\rho_0+|B|^2-6H_*^2+E,\qquad
 E=|d\phi|^2-3a^2+2\rho_++|K_{\rm TF}|^2+
      6H_*^2-\tfrac23\theta^2\ge0 .
```

We can assume $`H_*`$ finite. For any compactly supported real smooth function $v$, put $c=2\gamma$ with $0<\gamma<3$ and choose $\beta\ge1$. Integration by parts of $B\cdot\nabla(v^2)$ gives the exact decomposition

```math
\begin{aligned}
 \int_M (c|\nabla v|^2+\mathcal R v^2)
  &=\int_M|\sqrt c\,\nabla v+\beta Bv|^2\\
  &\quad+\int_M\big[E+(\beta^2-1)(T-|B|^2)\big]v^2
     +\Lambda\int_M v^2,\\
 \Lambda&=2\rho_0-6H_*^2+\beta\sqrt c\,|s|-(\beta^2-1)T .
\end{aligned} \tag{2}
```

All integrals use the physical spatial volume. This step keeps the positive cost $|B|^2$ and its enforced divergence in the same expression. Treating them as unrelated estimates loses sharpness.

If $\Lambda>0$, (2) bounds the first Dirichlet eigenvalue of $-c\Delta_h+\mathcal R$ below by $\Lambda$ in every compact band. [The separator estimate](Band.md) rules this out on the complete end carrying this bounded, constant-divergence field. Thus $\Lambda\le0$ for all these parameters. Let $c$ increase to 6 and maximize over $\beta\ge1$. The optimizer is $\max(1,t_0/T)$. Equivalently

```math
 6 H_*^2\ge 2\rho_0+\min_{0<t\le T}
                  \left(t+\frac{3s^2}{2t}\right).
```

The minimum occurs at $`t_*`$. For example, in the loose regime the difference from the minimum is $(t-t_0)^2/t$. The [explicit data](Examples.md) prove sharpness without a limiting choice of $T$.

## 4. Rigidity that follows directly

Use $c=6$ in the identity (2), which remains a valid algebraic identity at that endpoint. Suppose equality holds in (1). Then the nonnegative defect

```math
 D=E+(\beta_*^2-1)(T-|B|^2)
```

has infimum zero outside every compact set. Otherwise (2) has a strictly positive lower bound on test functions supported far out. The same contradiction works with $c$ slightly below 6 by continuity of the displayed coefficients and boundedness of $B$. It follows that along a common sequence escaping to infinity the local stretches tend to $a$, the extra energies and extrinsic shear vanish, and $`|\theta|\to3H_*`$. In the tight regime $`T<t_0`$ the field also approaches the cap. These are joint statements since the defect is a sum of nonnegative quantities. A conclusion at every point would require additional reasoning.

If the data are spatially homogeneous so that these invariants are constant, $E=0$ everywhere. In that case $|B|^2=t$ is also constant and the same bound can be run with the actual $t$ and any $\beta>0$, since no estimate of its variation is needed. Optimizing gives $`6H_*^2\ge 2\rho_0+t+3s^2/(2t)`$, hence $`t=t_*`$. The label map is then a local homothety $`\phi^*G=a^2h`$. This is the first place where actual physical and material distances become proportional by deduction. [Homogeneous geometry](Rigidity.md) treats the remaining shape question.

## 5. Which old conclusion changes?

Bounded local energy by itself requires enough boundary area per unit of label volume under the stated uniform source. It does not force constant negative sectional curvature. Nor does (1) imply the optimum is realized. It calculates a precise tradeoff and gives tests for any claim of saturation. Even the optimizing homogeneous example has a preferred flux direction. Isotropy of sectional curvature does not imply isotropy of all the matter or of its subsequent evolution.
