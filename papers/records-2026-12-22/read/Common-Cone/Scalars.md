[All studies](../../ORDER.md) · [Original source](../../collection/Common-Cone/Scalars.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a common light cone fixes for coupled scalar fields

[Guide](README.md) · [Earlier flux argument](../Record-Law/Selection.md) · [Material coordinates](../Material-Time/Reduction.md) · [Remaining freedom in the potential](../Material-Time/Selection.md)

**Conditional classification in three spatial dimensions.** Allow any finite number of real scalar fields, with arbitrary smooth couplings between their momenta and first spatial gradients. Require the ordinary matter flux identity on an open set. Also require every propagating polarization about every background in that set to have the metric light speed, with a complete set of characteristic modes. On the regular branch the kinetic term must be a nonlinear sigma model. The remaining first-derivative freedom is the pullback of a four-form on field space. Spatial reflection symmetry with all fields transforming as true scalars removes that term.

The cone assumption is substantial. It concerns the entire principal part of the first-gradient theory throughout the tested open set. Measurements of wave speeds at a single vacuum, a bound against faster-than-light propagation, or agreement of just the fastest mode are weaker requirements.

## 1. Set up the test before imposing a material gauge

At a point use an oriented orthonormal spatial frame, unit lapse and zero shift. Let $A=1,\ldots,n$ label the fields. Write $q_A=P_A/\sqrt{\det h}$ for the canonical momentum per proper spatial volume and $k_i^A$ for the spatial derivatives of $\phi^A$. The matter constraint density is $`\sqrt{\det h}\,F(\phi,q,k)`$. The function $F$ is smooth and invariant under simultaneous proper spatial rotations. No decomposition into individual field energies is assumed. The spatial momentum per volume is $q_A k_i^A$.

Suppose the material and gravitational constraints have a separate additive representative, and the units give the matter flux identity
$$
 \sum_A F_{q_A} F_{k_i^A}=\sum_A q_A k_i^A
 \qquad (i=1,2,3).
 \tag{1}
$$
Indeed the terms with a derivative of a lapse in the bracket of two matter constraints give precisely the left side, since $\delta C[N]/\delta P_A=N F_{q_A}$ and the spatial divergence in $\delta C[N]/\delta\phi^A$ differentiates $N F_{k_i^A}$ in this frame. The field-value derivatives cancel on antisymmetrizing the lapses. We take (1) as an input for coupled matter. The special preparation argument of [Record Law](../Record-Law/Selection.md) used further assumptions about separate reference fields. [Data](Data.md) and [Separation](Separation.md) give a new route to (1) on a regular coupled apparatus patch. Extension to a vacuum where the clock or rods degenerate needs an additional argument or premise.

On each connected open set of momenta and gradients under consideration at fixed $\phi$, assume there is a regular point with invertible $F_{qq}$. A tested neighbourhood of zero gradients supplies such a point automatically under the cone test below. The result is local in field space. We do not seek a classification of theories with additional primary constraints on an entirely singular branch.

For the precise cone test let $e$ be any unit spatial direction. Put
$$
 A_0=F_{qq},\qquad B_e=F_{q k_i}e_i,\qquad C_e=F_{k_i k_j}e_i e_j .
$$
These are field-index matrices. In a plane wave the independent first-order perturbations are $r=\partial_e\delta\phi$ and $\delta q$. The frozen canonical equations $\dot\phi=F_q$, $\dot q=\partial_i F_{k_i}-F_\phi$ have longitudinal principal matrix

```math
 \partial_t\binom r{\delta q}
 =M_e\,\partial_e\binom r{\delta q}+\text{lower order},
 \qquad
 M_e=\begin{pmatrix}B_e&A_0\\ C_e&B_e^\top\end{pmatrix}.
 \tag{2}
```

The transverse gradients are fixed by the scalar gradient constraint. They supply no extra polarizations in this test. Require $M_e$ to be diagonalizable with all eigenvalues in $`\{-1,1\}`$. In particular $M_e^2=I$. At $k=0$ rotational invariance implies $B_e=0$, so $A_0 C_e=I$. This proves the regularity assertion at zero gradients. The same argument applies if the spatial gradients span just a line. Choose $e$ perpendicular to it and rotate by $\pi$ around the line. With full reflection symmetry it also works at spatial rank two by reflecting the normal to the plane. In each case a symmetry fixes the data and reverses $e$, forcing $B_e=0$.

The test concerns a local matter principal symbol. In a minimally coupled Einstein system with the stipulated metric dependence, the stress contains at most first derivatives of matter and the regular second-order scalar equations contain at most first derivatives of the metric. In a wave gauge the second-order principal parts thus separate. Applying (2) to the already reduced negative square root of [Material Time](../Material-Time/Reduction.md) would address a different problem.

## 2. The flux law before the cone test

Where $F_{qq}$ is nonsingular, solve $v^A=F_{q_A}$ locally for $q$ at fixed $\phi,k$ and put
$$
 L(\phi,v,k)=q_Av^A-F,\qquad L_{v^A}=q_A,\qquad L_{k_i^A}=-F_{k_i^A}.
$$
Write $X^A_0=v^A,\ X^A_i=k_i^A$ for the four derivatives in this frame. Equation (1) is exactly
$$
 \sum_A\left(X^A_i\frac{\partial}{\partial X^A_0}
       +X^A_0\frac{\partial}{\partial X^A_i}\right)L=0 .
 \tag{3}
$$
These are the simultaneous infinitesimal Lorentz boosts on all the gradients. Their commutators generate spatial rotations. Integrating along group paths gives invariance under the connected Lorentz transformations that can be followed within the patch. Conversely every such invariant $L$ with nonsingular velocity Hessian gives a solution of (1) by inverse Legendre transformation. This is the general regular local answer to the flux law. For earlier Hamiltonian work on the one-field version see [Deser and Sarıoğlu, equation (14)](https://arxiv.org/pdf/hep-th/9712067#page=6).

The flux condition alone allows singular examples. For one field $F=q\sqrt{1+|k|^2}$ has $F_q F_{k_i}=q k_i$ and $F_{qq}=0$. Its longitudinal matrix at $k=0$ has zero speeds, violating the cone requirement.

Some care about invariants is useful. At full spacetime rank, choose four independent rows of $X$. Their Lorentz Gram products determine that basis up to a Lorentz transformation, and their products with the other rows determine the remaining rows. The connected group also preserves orientation and time orientation. At lower rank a basis of four rows may be unavailable, and on a degenerate span the Gram matrix can even lose rank. A single nonzero null gradient and the zero gradient have the same Gram product. Moreover, a smooth function equal to $\exp(-1/z)$ for future timelike gradients with $z=v^2-|k|^2>0$ and zero elsewhere solves (3) while distinguishing the two timelike sheets. One can add a sufficiently small multiple to a regular quadratic Lagrangian locally. We make no global smooth Gram-coordinate assumption.

**Flux leaves other cones possible.** For one field let $Y=(v^2-|k|^2)/2$ and $L=Y+\alpha Y^2$ with $\alpha>0$. This regular small-data theory satisfies (3). At $k=0$ the squared wave speed is
$$
 c^2=\frac{1+\alpha v^2}{1+3\alpha v^2}.
$$
It is exactly one at zero load and smaller at nonzero homogeneous load. Even equality of every Taylor coefficient at zero would leave room for a smooth correction flat there. This is why the next step uses an open set.

## 3. All polarizations constrain the entire Hessian

Use the sign matrix $m^{\mu\nu}=\mathrm{diag}(1,-1,-1,-1)$, the negative of the inverse metric in the spacetime convention $(-+++)$. Let
$$
 H_{A\mu,B\nu}=L_{X^A_\mu X^B_\nu},\qquad
 G=L_{vv},\quad
 D_e=L_{k_i k_j}e_i e_j,\quad
 E_e=(L_{v k_i}+L_{v k_i}^{\top})e_i/2 .
$$
On a regular branch $G=A_0^{-1}$. The scalar equations have principal matrix polynomial $G\lambda^2+2E_e\lambda+D_e$ on covectors $(\lambda,e)$. Replacing $\delta q$ in (2) by $\partial_t\delta\phi=B_e r+A_0\delta q$ is an invertible change at principal order. The resulting matrix is

```math
 \widetilde M_e=\begin{pmatrix}
 0&I\\ -G^{-1}D_e&-2G^{-1}E_e
 \end{pmatrix}.
```

The top row of $\widetilde M_e^2=I$ gives $D_e=-G$ and $E_e=0$. Varying $e$ and polarizing yields

```math
 \boxed{\displaystyle
 \tfrac12(H_{A\mu,B\nu}+H_{A\nu,B\mu})=G_{AB}\,m^{\mu\nu}.}
 \tag{4}
```

So far $G$ could depend on every derivative. It is the integrability of a Hessian that excludes this.

Fix $\rho$ and choose $\mu\ne\rho$, with no summation over these two indices. Let $T_{ABC}=\partial_{X^C_\rho}G_{AB}$. Differentiating the equal-index part of (4), commuting partial derivatives and then using its mixed-index part gives

```math
 \begin{aligned}
 m^{\mu\mu}T_{ABC}
 &=L_{X^A_\mu X^B_\mu X^C_\rho}
 =-L_{X^A_\mu X^B_\rho X^C_\mu}
 =-m^{\mu\mu}T_{ACB}.
 \end{aligned}
```

Thus $T$ is symmetric in its first two indices and antisymmetric in its last two. These relations give
$$
 T_{ABC}=T_{BAC}=-T_{BCA}=-T_{CBA}=T_{CAB}=T_{ACB}=-T_{ABC}.
$$
All such derivatives vanish, so $G=G(\phi)$. In particular $F_{qq}=G(\phi)^{-1}$ is locally constant in $(q,k)$ at every regular point. On a connected tested fibre the component containing any regular point is also closed relative to that fibre. Indeed its limiting Hessian is the same invertible matrix and a small regular neighbourhood of a limit point joins the component. Consequently this branch cannot run into a singular kinetic Hessian inside that fibre.

### Why a repeated determinant is insufficient

For two fields $u,w$ take

```math
 L=m^{\mu\nu}\partial_\mu u\,\partial_\nu w+\alpha Y_u^2,\qquad
 Y_u=\tfrac12 m^{\mu\nu}\partial_\mu u\,\partial_\nu u .
```

The velocity Hessian has determinant $-1$. With $s=m(\xi,\xi)$ and $d=m(du,\xi)$ the principal symbol is

```math
 \begin{pmatrix}2\alpha(Y_u s+d^2)&s\\s&0\end{pmatrix}.
```

Its determinant is $-s^2$. At a null covector with $\alpha d\ne0$ only one independent polarization remains for a double root. The companion matrix has a Jordan block. This regular Lorentz-invariant example violates (4) while its characteristic determinant has precisely the desired zeros.

On the positive branch one can weaken the test. If $G>0$ and $-D_e>0$, the positive matrix $\mathrm{diag}(-D_e,G)$ symmetrizes $\widetilde M_e$. Diagonalizability follows. In a regular connected patch containing $k=0$ with $G>0$, requiring all characteristic roots to be $\pm1$ already implies $-D_e>0$. At zero gradient $E_e=0$ by isotropy and the symmetric matrix $-G^{-1/2}D_e G^{-1/2}$ has only eigenvalue one. Its positivity then persists by continuity since a zero eigenvalue would give a zero characteristic speed. For related distinctions among hyperbolicity, energy conditions and causality for maps see [Wong, sections 2 and 4](https://arxiv.org/abs/1011.3029).

## 4. Integrate what the principal symbol cannot see

Subtract the determined quadratic part,
$$
 N=L-\tfrac12G_{AB}(\phi)m^{\mu\nu}X^A_\mu X^B_\nu .
$$
Equation (4) says $N_{A\mu,B\nu}=-N_{A\nu,B\mu}$ in derivative-index notation. By symmetry of the Hessian it is also antisymmetric under interchange of the two field indices alone. Differentiate repeatedly. Since the slots of each total differential commute, the same antisymmetry holds for **any pair** of spacetime indices and for any pair of field indices of every derivative of order at least two. Hence $D_X^rN=0$ for $r>\min(4,n)$.

Taylor's formula on a small open ball now terminates exactly. There is no use of analyticity. Even when the ball omits the origin, expanding its polynomial in the original $X$ coordinates gives coefficients alternating separately in the row and column indices. This follows directly by contracting the unused slots at the centre of expansion. In particular the homogeneous pieces are linear combinations of minors of $X$. This step is related to the [first-gradient null-Lagrangian classification of Ball, Currie and Olver](https://people.maths.ox.ac.uk/ball/Papers/Ball%2C%20Currie%20%26%20Olver%201981.pdf#page=15), with $\phi$ held fixed. Field-dependent coefficients will require a further check below.

The polynomial obeys (3) on an open ball, so the polynomial identity holds in all $X$. The generators preserve degree. Each coefficient for a given alternating set of field indices must therefore be an invariant alternating spacetime tensor. In degree one a rotation-invariant vector has only a temporal component, removed by a boost. In degree two the temporal-spatial and purely spatial parts are both three-vectors under proper rotations, so both vanish. Degree three is dual to degree one using the invariant oriented volume tensor. Degree four allows a multiple of that volume tensor. The remaining scalar term is written $-V(\phi)$. Thus
$$
 \boxed{\displaystyle
 L=\tfrac12 G_{AB}(\phi)\big(v^Av^B-k_i^Ak_i^B\big)-V(\phi)
 +\frac{1}{4!}\mathcal B_{ABCD}(\phi)
     \epsilon^{\mu\nu\rho\sigma}X^A_\mu X^B_\nu X^C_\rho X^D_\sigma .}
 \tag{5}
$$
Use $\epsilon^{0123}=1$ in the oriented orthonormal frame. The coefficients are smooth in the fields. The argument used no inverse of a gradient matrix and holds at rank-deficient backgrounds in the open set, including zero derivatives. Testing only a rank-deficient submanifold of backgrounds would not authorize these differentiations.

## 5. Return to the Hamiltonian and check the converse

Define the momentum shift
$$
 b_A=\frac{1}{3!}\mathcal B_{ABCD}\epsilon^{ijk}k_i^B k_j^C k_k^D .
$$
The last term in (5) is $b_Av^A$, so $q_A=G_{AB}v^B+b_A$. The complete answer for the original energy is
$$
 \boxed{\displaystyle
 F=\tfrac12 (q-b)^\top G^{-1}(q-b)
       +\tfrac12 G_{AB} k_i^A k_i^B+V .}
 \tag{6}
$$
The local formulas agree on overlapping regular charts by polynomial uniqueness on open sets. For the converse, $F_q=v$ and
$$
 v^A F_{k_i^A}=
 v^AG_{AB}k_i^B-v^A v^B\partial_{k_i^A}b_B=q_A k_i^A .
$$
Indeed the derivative of $b_B$ is antisymmetric in $A,B$, and $b_Ak_i^A=0$ by repetition of a spatial gradient in the alternating product. The four-form Hessian has zero symmetrized spacetime part. The principal symbol is exactly $`G\,m(\xi,\xi)`$ with $n$ independent polarizations at each null covector. Positivity of the kinetic Hamiltonian is equivalent to positive definiteness of $G$ and requires a sign assumption in addition to the cone. A general positive $G(\phi)$ is a field-space metric and can have nonzero curvature. A constant Euclidean metric for every field is a further choice.

## 6. Which four-forms change the apparatus?

In general coordinates the last term in the action is $`\int\phi^*\mathcal B`$ for the field-space four-form $\mathcal B$. It needs an orientation and has zero direct metric variation. If all fields are genuine spatial scalars and the density must be invariant under reflections too, the $b_Av^A$ term changes sign and its coefficient vanishes. Proper rotations alone allow it. A parity transformation acting nontrivially on field space would need its own invariance test.

For a compactly supported variation $Z=\delta\phi$ the bulk variation is

```math
 \delta\int\phi^*\mathcal B=\int\phi^*(\iota_Z d\mathcal B).
```

This follows by differentiating the pullback and integrating the exact part of the Lie derivative. Thus the possible force contains only first derivatives. Its contraction with any spacetime derivative of $\phi$ vanishes by alternation, as required for consistency with zero direct metric stress.

* With fewer than four fields this term is identically absent.
* With four fields $d\mathcal B=0$ identically. Locally $\mathcal B=d\mathcal A$ and the term is a boundary variation. On a closed spatial slice it induces the local momentum translation generated by $`\int_\Sigma\phi^*\mathcal A`$. Global exactness is a separate question for nontrivial target topology.
* With at least five fields it can produce a real bulk force. For example $\mathcal B=f(\phi^5)d\phi^1\wedge\cdots\wedge d\phi^4$ gives an equation for the fifth field containing $f'(\phi^5)$ times the oriented four-gradient determinant. This is nonzero for a suitable rank-four background. The force vanishes if the spacetime gradient rank is below four. The momentum shift can already be nonzero at spatial rank three.

There is a direct example in [Material Time, Reduction §6](../Material-Time/Reduction.md). With $X=(S/\sqrt2,\mathbf R)$ the label-volume detector uses

```math
 \mathcal B=-\lambda W(X,\Phi)\,
 dX^0\wedge dX^1\wedge dX^2\wedge dX^3 .
```

Dependence on an additional active field such as $T$ can make $d\mathcal B$ nonzero. The detector then shifts canonical momenta and exchanges force with the labels while leaving the principal cone unchanged. A proper-volume detector instead modifies the potential. The common-cone condition allows both constructions under the stated orientation choice. It also leaves the [higher-power potential family](../Material-Time/Selection.md) available. The result restricts derivative interactions in this scalar sector without selecting a unique detector, potential, number of fields or quantum dynamics.
