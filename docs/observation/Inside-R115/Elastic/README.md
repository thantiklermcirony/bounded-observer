[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Elastic/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# One metric history does not identify the source

[R115](../README.md) · [Isotropic case](../Shear/README.md) · [Controlled repetitions](../Twins/README.md) · [Direct wave test](../Weak/README.md) · [Numerical example](../../../../papers/observation-2026-12-24/Inside-R115/Elastic/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R115/Elastic/check.txt)

**Claim.** In a homogeneous diagonal spacetime, a second elastic constitutive law can give the same three scale factors at every instant while the scalar interaction is different. The alternative uses conserved comoving matter with a fixed energy as a function of strain, no explicit time dependence and no dependence on the waves. The material can satisfy strict dominant energy inequalities and have strictly positive, strictly subluminal local sound speeds. No pressure or constitutive data outside the experiment are presumed known.

The result concerns gravitational measurements and clocks that are coupled to the matched history in the same way. A chemical analysis of the material, a second controlled launch or a field-sensitive detector can distinguish the candidates.

## 1. The data an elastic material must reproduce

Take an expanding diagonal solution with $V=abc$, $q_i=\log(a_i/a_i(0))$, $s=\sum_i q_i$, $V_0=6$. On a compact regular interval each $H_i$ is positive. Start with a strictly regular barotropic medium such as
$$
 U_0(s)=c+(\mu-c)e^{-s/3},\quad c=1/4000,\quad \mu=1/1000.
$$
Here $U$ is energy per coordinate cell, $r=U/V$ and $p=-U'/V$. The constant piece can include pressureless reader rest energy. The other piece has $p=r_{\rm gas}/3$. The combined material has $r>|p|$, $r+p>0$ and $`0<dp/dr<1`$ with uniform margins on the interval. An additional common smooth clock contribution is allowed if these margins persist.

Vary the constant interaction from $\eta_0$ to $\eta_1$ with the same field launch and zero initial wave displacement. First **prescribe** the old metric to the new scalar equations. This is a calculation to construct another law. The scalar stress is diagonal and separately conserved for both solutions. Let $\Delta\rho_X,\Delta p_i$ be the differences, new minus old, in the **whole** non-material stress, including the responding scalar fields. Put
$$
 f(s)=-V\Delta\rho_X,\qquad g_i(s)=V\Delta p_i.
$$
On the target path $`q_*(s)`$, a material correction $E$ needs value $f$ and log-stretch gradient $g$. Indeed the directional pressure correction is $-\partial_{q_i} E/V$. These values are compatible because

```math
 \frac d{dt}(V\Delta\rho_X)=-V\sum_i H_i\Delta p_i,\qquad f'(s)=g(s)\cdot q_*'(s).
```

This conservation equation is exactly the condition required for a single stored energy function to have the prescribed values and gradient. It is why matching the full pressure history does not overdetermine the construction.

## 2. A local action, including transverse deformations

Use three comoving scalar labels $A^i$ with independent spacelike gradients and put
$$
 B^{ij}=a_i(0)a_j(0)\partial_\mu A^i\partial^\mu A^j,\qquad
 s=-\tfrac12\log\det B,\qquad q_i(B)=-\tfrac12\log B^{ii}
$$
with no sum in the last expression. The distinction between $s$ and $\sum q_i(B)$ off diagonal is intentional. On the homogeneous background $A^i=x^i$ and $`B_*(s)=\mathrm{diag}(e^{-2 q_{*i}(s)})`$. Labels and reference scales specify material directions. Contractions and the squared norm below use a fixed material metric in those calibrated labels.

Take a material Lagrangian $-U(B)/(6e^s)$. With a small positive constant $\epsilon$, use

```math
 \begin{aligned}
 U_{\rm ref}(B)&=U_0(s)+\tfrac\epsilon2\|B-B_*(s)\|_{\rm F}^2,\\
 E(B)&=f(s)+g(s)\cdot[q(B)-q_*(s)],\\
 U_{\rm alt}(B)&=U_{\rm ref}(B)+E(B).
 \end{aligned}
```

The functions of $s$ are built once and treated as ordinary material laws. Continue their smooth jets slightly beyond the tested interval. Only a neighborhood of the observed states is needed. The expressions make no use of a future field value when evolved.

On the path the squared term and its first derivative vanish. The differential of $E$ reduces to $g\cdot dq$ by the compatibility equation. Off-diagonal first variations vanish, so there is no hidden shear traction. Varying the lapse and diagonal scales gives $r=U/V$ and $p_i=-U_{q_i}/V$ there. Spatial homogeneity and zero spatial current of label momenta through time make the comoving label equations hold. Equivalently the material stress is separately conserved and the three gradients have full spatial rank. The two total stresses are now **identical** on the path. Consequently both sets of fields solve the coupled Einstein equations with that same metric, without an external forcing term.

## 3. Why the material can support sound

The positive squared term is important. A perfect fluid by itself has zero transverse stiffness. Small perturbations with uncontrolled sign around zero would not justify stability.

Freeze a point in the local orthonormal rest frame and take label perturbations as spatial displacements $\xi$ using the invertible background deformation gradient. The fluid kinetic form is $(r+p)|\dot\xi|^2$ and its spatial principal form for a unit direction $k$ is $(r+p)(dp/dr)(k\cdot\xi)^2$. To see this, the relative number density on a rank-one perturbation with displacement gradient $\xi\otimes k$ and velocity $v$ is $1+k\cdot\xi-|v|^2/2$ through second order. The spatial determinant is exactly linear on rank-one updates. Expanding the energy density in number density $n$ then uses $nr_n=r+p$ and $n^2r_{nn}=(r+p)dp/dr$.

The quadratic correction has no kinetic term there because the first variation of $B$ involves only spatial derivatives. Its spatial form is

```math
 \frac{\epsilon}{V}\|\delta B-B_*'(s)\delta s\|_{\rm F}^2.
```

The matrix $\delta B$ is an invertible congruence of $k\xi^T+\xi k^T$. It is nonzero for a nonzero real polarization and has rank at most two. But $`B_*'(s)`$ is negative definite because every $H_i>0$. Therefore the displayed difference cannot vanish, whether $\delta s=0$ or not. Compactness over the interval, directions and unit polarizations gives strict uniform positivity. For sufficiently small fixed $\epsilon>0$ the upper speed bound remains strictly below one by the fluid margin.

The rival correction tends to zero in $C^2$ on a compact neighborhood as $\eta_1\to\eta_0$ for a smooth regular launch, by continuous differentiability of the scalar ordinary differential equations to the required order. Strict inequalities for kinetic energy, the spatial acoustic tensor relative to the kinetic form and dominant energy therefore persist. This is a local principal-symbol result for the comoving matter. No claim is made about nonlinear stability at all amplitudes, a microscopic solid, or a global constitutive law at unvisited strains.

## 4. How far the ambiguity extends

* **Small changes in the coupling.** For fixed waves the matched history persists on any chosen compact regular interval under sufficiently small changes of $\eta$. The media need not be fitted to another launch.
* **A wide range of couplings.** At zero spatial wave excitation the given interaction drops out identically. On a compact interval where this solution stays regular, put a sufficiently small positive fraction of the fixed wave energy into a fixed nonzero mode, retaining the rest at zero wave number. Uniform smooth dependence on the compact parameter interval $0\le\eta\le12$ makes the correction small for the whole range. The same acoustic argument applies with one sufficiently small positive stiffness.
* **A common initial calibration.** At launch $W=\dot W=0$. Both scalar solutions and stresses agree through first stress derivative, so $g=O(s^2)$ and $f=O(s^3)$. The correction has zero value, gradient and Hessian at launch. For arbitrary two regular couplings and fixed waves, strict margins persist on a sufficiently short initial segment for both. In fact $\Delta(p_c-p_a)$ contains the difference of $\eta P_0^2W/a_0^2$ at order two while the $A=(C+Fq^2)/a^2$ difference starts at order three. Thus for $P_0>0$, $M_1>0$ and different couplings the correction is substantive.
* **What cannot be inferred.** The construction is specific to one path. It may use different elastic laws for two different paths. It does not show a single alternative law survives a deliberate second preparation. [That restriction has consequences](../Twins/README.md).

For smoothness in this proof use smooth passive readouts or a recording segment within a smooth branch. A switch in some other material can limit the differentiability of a constructed correction. The [isotropic construction](../Mask/README.md) treats a particular switched clock explicitly.

## Replay

Run **python -B check.py**. A first integration evolves the reference and computes the stress that a second scalar would have in the same metric. A new integration then uses tabulated constitutive data and evolves the alternative freely. Withholding the correction gives a control. Comparisons at successive resolutions test that the feedback is included and that the residual decreases. The numerical example uses diagonal deformations. The local acoustic statement above is analytic and does not assign a certified range of admissible coupling changes to the numerical interpolation.
