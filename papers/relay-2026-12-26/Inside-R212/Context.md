# A force that changes motion while leaving the stress tensor unchanged

**Daniel John Murray · The Bounded Observer · R212 · 26 December 2026 · Analytical draft**

[Guide](README.md) · [Action theorem](Dynamics.md) · [Physical inputs](Energy.md)

Five scalar fields suffice. In the example below, the speed of small disturbances, the energy density, the momentum and every stress component stay the same as a coupling varies. Meanwhile a pair of field components goes from uniform drift to circular motion. An observer who can prepare gradients and track the components can measure that coupling.

## 1 · The distinction between a common cone and fixed fronts

The [action theorem](Dynamics.md) constrains a classical density at **every** field value and gradient. The time and observer inequalities have relatives in regular hyperbolicity. [Wong, p. 14](https://arxiv.org/pdf/1011.3029#page=14) describes strict definiteness tests on a time covector and the covectors annihilating an observer, with the opposite overall sign convention. Here the semidefinite tests at a boundary are paired with specified front covectors, and a separate lower bound concerns the full canonical flux.

A single propagation speed shared by all polarizations at each background can still depend on the background. For example, [Langlois and collaborators, equations (58)–(63)](https://arxiv.org/pdf/0806.0336#page=7) obtain the common speed $c_s^2=1-2fX$ for adiabatic and entropy modes of a multi-field Dirac–Born–Infeld model on a homogeneous background. Changing the kinetic variable $X$ can move that cone. The R212 test keeps the same four matching pairs through all those changes.

The appearance of determinants has a classical precedent. With the field value frozen, a gradient integrand affine on rank-one lines is an affine combination of minors. See [Ball, Currie and Olver](https://people.maths.ox.ac.uk/ball/Papers/Ball%2C%20Currie%20%26%20Olver%201981.pdf) and [Olver and Sivaloganathan, Lemma 5 and Theorem 7](https://www-users.cse.umn.edu/~olver/e_/null.pdf#page=5). Once the coefficients vary with the field, vanishing of the principal symbol alone leaves a further question. Does the corresponding differential form have zero exterior derivative?

## 2 · What the four-form does

Choose oriented coordinates adapted to the recovered Lorentz form, with $\eta=\mathrm{diag}(1,-1,-1,-1)$. Absorb any constant change of density units into the coefficients. Write $A_\mu=\partial_\mu\phi$, call the positive target metric $H$ and the potential $U$. The surviving term adds the pullback of a target four-form $\omega$,

$$
 L=\tfrac12\eta^{\mu\nu}H(A_\mu,A_\nu)-U(\phi)+L_\omega,
 \qquad L_\omega=\omega_\phi(A_0,A_1,A_2,A_3).
$$

Adding $a\otimes p$ to $A$ inserts the same vector $a$ in every changed slot. Terms with two insertions vanish by alternation, so the rank-one second derivative is zero. Replacing one slot by $A(u)$ and summing with coefficients $\tau_\mu$ gives

$$
 D_A L_\omega[A(u)\otimes\tau]=\tau(u)L_\omega .
$$

Only the original slot contributes to each replacement. Thus **every** canonical stress component of this term vanishes, for all jets. The momentum conjugate to the field can still shift by $\omega_\phi(-,A_1,A_2,A_3)$.

Put $F=d\omega$. For a compactly supported variation $\psi$, differentiating the pullback gives the integral of $`\phi^*(\iota_\psi F)`$ plus a boundary term from $`d(\phi^*\iota_\psi\omega)`$. The latter integrates to zero. Consequently the equations, with $D$ the pulled-back Levi-Civita connection of $H$, are

$$
 H(w,\eta^{\mu\nu}D_\mu A_\nu)+dU(w)
 = F_\phi(w,A_0,A_1,A_2,A_3)
$$

for every target vector $w$. The force vanishes against each $A_\mu$, in particular against the velocity. This explains how it can redirect the motion without doing work.

With fewer than four components $\omega$ vanishes. With four it is automatically closed. On a contractible target chart a closed $\omega$ is exact and contributes only a boundary term. With five or more components $d\omega$ can be nonzero. This is the local mechanism of a Wess–Zumino coupling. Global choices of potentials, cycles and quantum phases require separate input, as illustrated by [Davighi and Gripaios, §§4–5](https://arxiv.org/abs/1803.07585) for homogeneous targets.

## 3 · An exact solution and a reversal test

Take $H$ Euclidean on the five components, $U=0$, and

```math
 \omega=\lambda \phi^5\,d\phi^1\wedge d\phi^2\wedge d\phi^3\wedge d\phi^4,
 \qquad F=\lambda\,d\phi^1\wedge\cdots\wedge d\phi^5 .
```

On a spacetime patch take $\phi=(X(t),k_1x^1,k_2x^2,k_3x^3,Y(t))$. The middle three equations hold identically since the spatial derivatives already fill those three slots of $F$. Put $K=k_1k_2k_3$ and $\Omega=\lambda K$. The remaining equations and a solution are

$$
 \ddot X=-\Omega\dot Y,\qquad \ddot Y=\Omega\dot X,\qquad
 X(t)=v\frac{\sin(\Omega t)}{\Omega},\qquad
 Y(t)=v\frac{1-\cos(\Omega t)}{\Omega}.
$$

At zero coupling the continuous limit gives $X=vt$, $Y=0$. For all couplings the matrix $H(A_\mu,A_\nu)$ is $\mathrm{diag}(v^2,k_1^2,k_2^2,k_3^2)$. Hence the full canonical stress is identical along these solutions, including energy density $(v^2+\sum_i k_i^2)/2$. The principal symbol is always the ordinary wave symbol times the identity. For nonzero gradients this is a local solution with infinite total energy if extended over all space.

Reverse one signed spatial gradient with the initial velocity and field value at the origin fixed. The deflection $Y$ reverses. For $vK\ne0$, the two readings give

$$
 \lambda=\lim_{t\downarrow0}\frac{Y_K(t)-Y_{-K}(t)}{v K t^2}.
$$

At finite $t$ the right-hand estimator equals $\lambda[\sin(\Omega t/2)/(\Omega t/2)]^2$. This gives an explicit sampling error. A single late reading can miss a whole turn.

More generally prepare equal initial spatial profiles near an event and opposite velocities $\pm a$ at it. Denote the resulting coordinate accelerations by $\ddot\phi_\pm$. In the chosen Lorentz frame all spatial, connection and potential terms agree at that event, since the velocity in the connection term occurs quadratically. Thus

$$
 \tfrac12 H(w,\ddot\phi_+-\ddot\phi_-)
 =F_\phi(w,a,A_1,A_2,A_3).
$$

With calibrated $H$, independent control of the four derivatives and component readout, basis choices recover every coefficient of $F$ pointwise. Rank below four of the background derivative makes the force vanish. Homogeneous time histories alone therefore miss this coupling entirely in their background motion. The recovery uses signed local responses and assumes those preparations are available. It leaves the freedom to add closed four-forms and supplies no empirical value for any coupling.
