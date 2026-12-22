[All studies](../../ORDER.md) · [Original source](../../collection/Initial-Data/Context.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Why the initial flux condition leads to Lovelock's theorem

[Chapter guide](README.md) · [Earlier spatial test](../Inside-Experiment/Sideways.md) · [Earlier divergence argument](../Inside-Experiment/Directions.md)

**The key change of question.** Allow the mixed spacetime curvature data available on an initial slice. Ask for the energy **and all three momentum components** measured by its normal observer. For a smooth local metric law, demanding that these four answers be insensitive to second normal derivatives in every frame is a way of imposing the classical differential identity behind Lovelock's theorem. The physical question is why these answers should be obtainable from those data.

## 1. What the Cauchy data determine

Use a four-dimensional Lorentzian metric and a symmetric, twice continuously differentiable tensor $E^{ij}(g,R)$ constructed covariantly from the metric and Riemann tensor alone. Work on a connected, Lorentz-invariant open domain of algebraic curvatures at fixed metric. The field equation identifies $E$ with total stress. A unit timelike normal covector $n$ fixes the normal flux $n_i E^{ij}$, whose components in an adapted frame give the energy and momentum up to sign conventions.

The induced metric, extrinsic curvature and their spatial derivatives determine $R_{ijkl}$ and $R_{nijk}$ for tangential indices by Gauss and Codazzi. They leave the six entries $R_{ninj}$ to evolution. This split is geometric. It does not force a specific law for matter. See [Gourgoulhon, §3.4.1](https://arxiv.org/pdf/gr-qc/0703035#page=47) for the projection formulas.

At a point choose coordinates in which the metric has zero first derivatives. Vary the second derivatives by
$$
 \delta g_{ab,cd}=H_{ab}n_c n_d,\qquad H_{ab}=H_{ba}.
$$
This changes only the electric block $R_{ninj}$, by the spatial part of $H$ times a nonzero convention-dependent factor. It spans all six changes. In coordinates adapted to $n$, the perturbation can be made proportional to the square of the time coordinate, preserving the metric and its first derivatives everywhere along the initial slice.

## 2. Polarization and the open-domain argument

Let $A^{ij,ab,cd}$ be the derivative of $E^{ij}$ with respect to $g_{ab,cd}$, with each input pair symmetrized. If normal flux is independent of the electric block, then
$$
 n_i n_c n_d A^{ij,ab,cd}=0
$$
for every $j,a,b$. This homogeneous cubic vanishes identically if it vanishes on an open cone of timelike covectors. Equivalently the symmetrization of $A$ over $i,c,d$ vanishes. In the coordinates above,

```math
 \nabla_i E^{ij}= A^{ij,ab,cd}\, g_{ab,cdi}=0.
```

The lower-order terms vanish at the point because the connection and first derivatives are zero and curvature depends quadratically on first derivatives. The reverse implication follows by independently varying the symmetric third derivatives of the metric. The equivalence is local in the space of curvature values.

The cyclic derivative identity and its converse are established mathematics. [Navarro and Navarro, Lemma 1.9 and footnote 2](https://arxiv.org/pdf/1005.2386#page=5) explicitly attribute the converse to [Lovelock (1970)](https://link.springer.com/article/10.1007/BF01817753). The statement about all normal directions above expresses that same symmetry in terms of which readings can change.

To see why an open domain suffices, differentiate the symmetry once more. The Hessian with respect to metric second derivatives lies pointwise in the algebraic space $\mathrm{Div}^2$ of [Navarro, equation (3.0.8) and Theorem 3.5](https://arxiv.org/pdf/1306.4354#page=13). That space is zero in dimension four. This step needs the tensor to be a function of curvature, which supplies the other index symmetries. No Taylor expansion about flat space is required. Thus $E$ is affine in curvature on the connected domain. Its affine extension is Lorentz-equivariant since the transformed and original expressions agree on an open set. The only terms are then $`a\,\mathrm{Ric}+b\,\mathrm{Scal}\,g+c\,g`$ with constant coefficients, by contraction of curvature indices. The contracted Bianchi identity forces $b=-a/2$, giving

```math
 E_{ij}=a\,G_{ij}+c\,g_{ij}.
```

The possibility $a=0$ must be excluded by a nonconstant response. Neither the sign nor the magnitude of the coupling is fixed here. This is the four-dimensional case of [Lovelock's classification](https://arxiv.org/pdf/1306.4354#page=20).

**Finite direction check.** In one orthonormal coframe take normals proportional to $(1,\epsilon i,\epsilon j,\epsilon k)$ with nonnegative integers $i+j+k\le3$ and $0<\epsilon<1/3$. All 20 directions are timelike. At fixed curvature the cubic reduces on these points to a polynomial of total degree at most three in $i,j,k$. The products $\binom{i}{a}\binom{j}{b}\binom{k}{c}$ with $a+b+c\le3$ form a basis whose evaluation matrix, ordered by total degree, is triangular with unit diagonal. Hence those 20 directional tests suffice. Each test concerns **all six independent electric changes at each curvature in the domain**. Twenty individual observations cannot establish the premise. Small angular separations also make numerical inference sensitive to noise.

## 3. Why measuring only density changes the answer

Take the algebraic competitor $`F_{ab}=G_{ac}G^c{}_b`$. The density $F(n,n)$ is the squared Lorentz norm of the covector $G(n,\cdot)$. By the Einstein tensor's geometric projection identities, every observer can compute this scalar from spatial and mixed curvature alone. But $F_{0i}$ contains $\sum_j G_{0j}G_{ji}$ in an adapted orthonormal frame. Holding the spatial and mixed curvature fixed, changing $R_{0i0j}$ by $D_{ij}$ varies $G_{ij}$ by $`\delta_{ij}\mathrm{tr}\, D-D_{ij}`$, up to sign. This map is invertible in three spatial dimensions. Thus the flux can vary when the vector of $G_{0j}$ is nonzero. This quadratic example lacks a general divergence identity and supplies no conserved matter model. It directly tests the logical difference between the two information requirements.

## 4. Scope and priority

* [Cartan's 1922 paper](https://www.numdam.org/item/JMPA_1922_9_1__141_0.pdf#page=2) treated linearity in second metric derivatives and conservation as hypotheses. [Fernandes and colleagues, §1.1](https://arxiv.org/pdf/2202.13908#page=4) review the related Weyl and Cartan results and Lovelock's treatment of nonlinear dependence.
* [Hojman, Kuchař and Teitelboim (1976)](https://www.sciencedirect.com/science/article/abs/pii/0003491676901123) recovered Einsteinian dynamics under assumptions on canonical representations of hypersurface deformations with the spatial metric and its conjugate momentum. That argument uses additional structure on the evolution generators.
* [Jacobson, §§2–4](https://arxiv.org/pdf/1108.1496#page=3) explains how a differential identity eliminates second time derivatives from constraints, and how tensor matter can change which combinations of field equations are constraints. A consistent initial value formulation alone does not guarantee that the four metric projections used above are themselves those constraints.

The step requiring independent justification is the availability of the variations. If only actual solutions are admitted, the admissible data must permit the required changes at fixed initial record on a full open set. A symmetry reduction, a fixed equation of state or a set of isolated numerical solutions need not supply them. Finite memory alone does not establish these hypotheses. This note claims no new general classification of gravity.
