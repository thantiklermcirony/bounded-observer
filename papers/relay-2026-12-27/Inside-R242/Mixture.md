# A material that can be tilted without losing the signal

**Daniel John Murray · The Bounded Observer · R242 · A sharp construction**

[Guide](README.md) · [Obstruction](Compression.md) · [Gravitating test](Clock.md) · [Quantum comparison](Bridge.md) · [Checks](mixture.py)

## 1 · Change one calibration

Let $M=-dX\cdot dX^{\mathsf T}$, $C=d\psi\cdot d\psi^{\mathsf T}$, $J=dX\cdot d\psi^{\mathsf T}$ and $b=\sqrt{\det M}$. Work on a spacelike material plane $M>0$, with two signal components, $a,T>0$, and signature $+---$. Put

$$
 C_\parallel=C+J^{\mathsf T}M^{-1}J,\qquad V(C)=\sqrt{\det(TI-C)}.
$$

The projected contraction $C_\parallel$ uses the Lorentzian two-plane orthogonal to both rods. Take $TI-C_\parallel>0$. Then $TI-C>0$ too. Consider the family

$$
 \boxed{\mathcal L=-\frac a2{\rm tr}M-T b+
 \lambda[T-V(C)]+(1-\lambda)b[T-V(C_\parallel)]},\qquad 0<\lambda<1 .
$$

This choice has a precise physical price. The signal has a part that propagates independently of the material density and a part tied to the longitudinal plane. The two terms depend on the **same** signal fields. There is no second copy of the data. At zero signal the original material law stays unchanged. At unit density and $J=0$ the signal function is unchanged. Its derivative with respect to density has changed even at that preparation for nonzero signals. Measuring only the function at that setting misses this.

The kinetic coefficients in [Compression](Compression.md) are

$$
 h(b)=\lambda+(1-\lambda)b,\qquad k(b)=(1-\lambda)b,\qquad g(b)=\lambda .
$$

Consequently $c_\perp^2=\lambda$ at the reference state. The construction attains the lower bound on the calibration change at each chosen reference speed. At area $A=1/b$,

$$
 B(A)=1-\lambda+\lambda A,\qquad
 \beta(A)=c_\perp^2(A)=\lambda A/B(A),\qquad
 A\beta'(A)=\beta(1-\beta).
$$

Here and in [Clock](Clock.md), transverse speed is measured around zero signal. Its squared value equals the logarithmic derivative of the kinetic weight. The derivative of that squared speed is bounded above by $1/4$ per unit log area and is greatest when the two contributions are equal. No law here obliges an observer to operate at that point.

## 2 · A useful factorization of the energy

Up to the constant $\lambda T$, the nonlinear part is the negative sum of three positive square roots with weights

```math
 \lambda T\sqrt{\det M},\qquad
 \lambda\sqrt{\det(TI-C)},\qquad
 (1-\lambda)\sqrt{\det\begin{pmatrix}M&-J\\-J^{\mathsf T}&TI-C\end{pmatrix}} .
```

Each determinant matrix is $K_0-Dg^{-1}D^{\mathsf T}$ with $D$ the corresponding array of gradients and $K_0$ the zero or tension block. Each is positive by the branch conditions and block elimination. For a common covector $k$ vary $D$ by $w k^{\mathsf T}$. Set $l=k^2$ and $Z=Dg^{-1}k$. Then

```math
 \delta^2(-\sqrt{\det K})
 =\sqrt{\det K}\,(w^{\mathsf T} K^{-1}w)(l+Z^{\mathsf T}K^{-1}Z).
```

Indeed $K'=-(wZ^{\mathsf T}+Zw^{\mathsf T})$ and $K''=-2lww^{\mathsf T}$. The terms in $(w^{\mathsf T}K^{-1}Z)^2$ cancel when taking the second derivative. The three forms are nonnegative for null covectors. For timelike covectors their sum including $a l|w_X|^2$ is strictly positive for every nonzero polarization.

## 3 · A rest frame exists for every tilt on this branch

Choose a frame with both rods purely spatial and rotate the orthogonal longitudinal plane by a boost. Write the time and axial signal derivatives as internal vectors $t,z$. Then $C_\parallel=tt^{\mathsf T}-zz^{\mathsf T}$. If $|t|^2+|z|^2>2|t\cdot z|$, one finite boost makes $t\cdot z=0$ by choosing its doubled hyperbolic tangent appropriately. In this frame $`|t|^2<T`$ follows from $TI-C_\parallel>0$. In the null equality case $t=\pm z$ one can make the time derivative arbitrarily small by a finite boost for any fixed positive threshold. The all-zero case needs none. There is no assumption about transverse signal angles or lengths.

For a purely spatial unit covector with spatial part $n$, write $D_{\rm sp}$ for the spatial columns of $D$, and $d$ for its time column in this frame. Then

$$
 K-ZZ^{\mathsf T}=K_0-dd^{\mathsf T}
       + D_{\rm sp}(I-nn^{\mathsf T})D_{\rm sp}^{\mathsf T}\succeq0.
$$

The first term after subtraction is positive semidefinite since rod time derivatives vanish and $`|t|^2<T`$. It is **positive definite** on the signal-only block. Congruence by $K^{-1/2}$ yields $Z^{\mathsf T}K^{-1}Z\le1$ for every determinant, strictly less than one for the signal-only determinant. Thus every spatial contribution to the principal symbol is nonpositive. The standalone signal term controls every nonzero signal polarization strictly, and the canonical rod term controls every nonzero material polarization strictly.

The time and negative spatial matrices are positive definite. For the symmetric pencil $A\omega^2+2D_1\omega-C_0$ this gives the generalized symmetric eigenproblem with blocks $(-2D_1,C_0;C_0,0)$ against the positive metric $\mathrm{diag}(A,C_0)$. Frequencies are real with a complete basis. Timelike positivity excludes characteristics faster than metric light. Strict estimates are local and uniform on compact sets of strict preparations with regular frame choice. The metric principal block in harmonic gauge and the canonical clock have their ordinary wave cones, since the matter couplings use only first derivatives.

This proves a local statement for **arbitrary tilts on the specified positive branch**. It does not prove global existence, prevent caustics, or establish that evolution cannot leave the branch. A particular boosted time coordinate can give an indefinite spatial energy even in a healthy system. [Tilt](Tilt.md) distinguishes that issue from true loss of hyperbolicity in the earlier law.

## 4 · How to break the explanation

* A linear transverse speed exceeding the calibrated slope in [Compression](Compression.md) contradicts the joint unlimited strain assumptions. A smaller speed is consistent with the bound but disagrees with saturation by this mixture at the reference cell.
* A change of area should change the measured speed odds in direct proportion. Two readings test this without a known $\lambda$. Constant area hides the variation.
* In the fixed flat axial model the change to the mixed interaction erases the leading label swap. A particular higher-particle output remains. [Bridge](Bridge.md) derives its absolute coefficient and links it to the curvature test. The validity of that reduction has to be checked separately.

At $\lambda=0$ the isolated signal determinant is gone. Purely transverse signal perturbations at the vacuum have no restoring force. At $\lambda=1$ the material and signal actions separate on a fixed metric. Gravity can still couple them. Neither endpoint realizes positive transverse propagation with a nonzero material contribution to the signal weight.

[Independent numerical checks](mixture.txt) · [Reproduction notes](Checks.md)
