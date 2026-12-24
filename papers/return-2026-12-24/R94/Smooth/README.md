# The ambiguity survives smooth interactions

[Overview](../README.md) · [Discrete version](../Witness/README.md) · [R93 marginal example](../../R93/Shape/README.md) · [Symbolic and numerical checks](check.py) · [Results](results.txt)

Here are two different smooth squared amplitudes for a scalar emitting two photons. At leading order they have the same decay rate, the same single-photon spectrum and the same complete distribution of recoil. Their joint spectra differ. The ambiguity persists in analytic models, without a detector grid or discrete energy levels.

## Construct two local form factors

Use units of the parent mass. Take $`0<m<1`$, $u=(1-m^2)/2$, $x,y$ the photon energies, $t=2(x+y-u)$ the squared pair mass and $v=4xy-t$. Both $t$ and $v$ are nonnegative over the [allowed energy domain](../../R93/Shape/README.md), bounded by $t=0$ and $v=0$. The three-body measure is proportional to $`dx\,dy`$. Write

$$
H=t^4 v^4,\qquad
D=\partial_x\partial_y(\partial_x-\partial_y)^2 H,\qquad
A=D/t^2.
$$

The difference derivative kills $t$. Only two other derivatives can reduce its power. Thus $A$ is polynomial, including at $t=0$, and is symmetric in the two photons. It is polynomial also in $t,v$, since these give $x+y$ and $xy$. The [replay](results.txt) reduces the expression to this form.

For either sign take the scalar two-photon contact amplitude of [R93](../../R93/Escape/README.md), multiplied by the real dimensionless form factor $1\pm\epsilon A$. The resulting weights are

$$
W_\pm=t^2(1\pm\epsilon A)^2,\qquad W_+-W_-=4\epsilon D.
$$

They are nonnegative and exchange symmetric. A scalar multiplier preserves transversality. In the parent rest frame the dimensionless energies are Lorentz scalars formed by contracting each photon momentum with the parent momentum and dividing by the parent mass squared, with the appropriate metric sign. Polynomial factors correspond to finite momentum powers available in an effective derivative expansion. These are chosen on-shell examples. We have no ultraviolet completion or claim that loop corrections respect the equality.

## Three projections disappear

All derivatives of $H$ through order three vanish on the boundary. Integrate $D$ at fixed $x$ between the physically allowed $y$ limits. The $y$ derivative integrates to zero because its primitive vanishes at both ends. The argument at fixed $y$ is identical. For fixed total $x+y$, $\partial_x-\partial_y$ differentiates along the line in the parameter $x$. The same boundary argument kills that projection too.

Hence the weights have equal normalization $Z$ and all three projections agree. With matched isotropic orientations, masses and counts the [homogeneous evolution](../History/README.md) cannot distinguish them, even if measured with exact precision at every epoch. All moments of the individual spectrum agree, including both edges. The total rate agrees under the same overall coupling.

Nevertheless, integrating by parts four times gives

```math
\langle x^2 y^2\rangle_+-\langle x^2 y^2\rangle_-=
-\frac{32\epsilon}{Z}\int H\,dx\,dy ,
```

because the fourth-order operator applied to $x^2y^2$ is $-8$. The integral is strictly positive. The same reasoning annihilates every polynomial of total degree below four. In particular the ordinary covariance can agree even as a fourth-order statistic separates the two. This supplies a continuous analogue of the [finite example](../Witness/README.md).

## Numerical scale

For illustration set $\epsilon^2=\int t^2/\int t^2 A^2$ with both integrals over the allowed region. This balances the two positive terms in the common normalization and maximizes the absolute normalized difference for this ansatz. At $m=1/4$ the difference is about 0.435% of the plus-law fourth moment. This is a computed contrast, without a measured source or detector error model.

The [symbolic check](check.py) verifies the division, symmetry, vanishing boundary primitives and moment identity. Two quadrature orders test the individual and total projections and the nonzero mixed moment at four mass fractions.
