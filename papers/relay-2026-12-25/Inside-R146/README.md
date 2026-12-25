# When does stability force a common signal cone?

**Daniel John Murray · Bounded Observer R146 · 25 December 2026 · Research draft**

[Interactive test](index.html) · [Eleven Lean statements](Stability.lean) · [Dependency report](Stability-log.txt) · [Calculations](check.py) · [Transcript](check.txt) · [Verification scope](Checks.md)

Two kinds of wave travel through one medium. Suppose the faster one can radiate a pair of slower waves while keeping its own identity. Can every one of those waves remain protected from such an energy loss?

**Conditional result [D].** Strict differences of directional energy slopes open a channel in one direction. If sufficiently many channels are available and remain kinematically closed, their slopes have to agree. With a finite Hermitian first-order wave law, checking the two orientations of six suitably chosen momentum lines in three dimensions then suffices to force one quadratic cone in all directions. Five can miss a second cone. The count concerns ideal spectral information about each line. It is not a count of laboratory shots.

We assume neither spatial isotropy nor an inner product on momentum space. We do assume additivity of energy and momentum, well-defined low-energy branches, a particular channel graph, kinematic protection and a matrix law for waves. A human observer’s limited memory supplies none of these automatically.

## 1. An energy crossing on one ray

Fix a nonzero momentum direction $u$ in a real vector space. For each label $i$ assume a gapless branch with

$$
E_i(ru)=r v_i(u)+o(r),\qquad r\downarrow0,\qquad v_i(u)>0.
$$

Require continuous energies near zero. No normalization of $u$ is needed. These are ray slopes, not magnitudes of group velocity vectors. For a candidate channel $i\to i+j+h$ allow incoming momentum $ru$ and the outgoing momenta

$$
ru/2,\qquad r(1/2+t)u,\qquad -rtu,\qquad t>0 .
$$

The partner $h$ can carry the charge needed to make the pair neutral. For an edge $i\to j$ assume the allowed configuration space includes this continuous recoil path on the finite range needed below, with the relevant charge and other selection rules respected. For a physical inference from an interaction, one must show that this branch assignment makes sense and that the matrix element and phase space permit loss. A formally allowed vertex alone is insufficient.

Write $x=v_i(u),y=v_j(u),z=v_h(-u)$. At fixed $t$ the final energy minus the initial energy, divided by $r$, tends to

$$
F(t)=(y-x)/2+t(y+z).
$$

If $x>y$, the zero in the limiting law occurs at $`t_*=(x-y)/(2(y+z))>0`$. Pick any two strictly positive parameters straddling it. At every sufficiently small $r$ their residuals still have opposite signs. Continuity gives an exact energy- and momentum-conserving split between them. All three outgoing momenta are nonzero. This avoids taking a zero-energy endpoint as an actual emitted particle. A strict sign bracket also survives sufficiently small continuous perturbations of the paths and energies.

**Protection premise.** For each tested edge there are no such strict crossings at sufficiently small momenta. This means a prohibition at the level of kinematics. A long lifetime, a zero transition amplitude, or a rate that tends to zero can all coexist with a crossing. Absence of a detected decay does not establish the premise.

It follows that $v_i(u)\le v_j(u)$ on each protected edge. Following paths gives equality on every strongly connected component. Repeat on the reverse ray. If only a one-way graph is available the ordering can be strict. The key assumption concerns actual multiparticle configurations. Mixing between internal coordinates of a quadratic Hamiltonian does not provide those configurations as physical decay processes.

**Worked case.** Insert $4/3,2/3,2/3$ as hypothetical energy slopes. Half the momentum stays with the parent, three quarters goes forward with the first emitted wave and a quarter goes backward with its partner. Both outgoing energy and momentum match the input. These numbers were suggested by the two velocities in the preceding spin study. That study propagated operator coefficients. It did not identify these coefficients with particle energies or establish an emission interaction.

The [Lean file](Stability.lean) checks momentum conservation and the intermediate value argument, propagation of inequalities on a directed graph, the positive root and a finite-error version. Its opening lemma starts the interpolation at zero partner momentum. For the positive bracket variant apply continuity between the chosen positive parameters. The passage to asymptotic slopes is written mathematics.

### Stronger premises give a stronger restriction

If the channel is available for arbitrary sufficiently small final momenta, compare the incoming $p$ with outgoing $p-q,q-a,a$ along a path from $a=0$ to a small but fixed nonzero $a$. The latter endpoint can have energy strictly above the incoming energy near zero. Whenever the zero endpoint is strictly below it an interior crossing results. Thus protection for this wider family implies $E_i(p)\le E_i(p-q)+E_j(q)$, assuming the partner is gapless and these endpoints can be approached by the available configurations. If the parent at rest is excluded use nonzero $p-q$ tending to zero and continuity. Taking $q=p$ in the limit orders the full dispersions locally. Mutual paths give a common local energy and the inequality becomes subadditivity. This is more restrictive than the ray test. It could exclude even some common dispersions with positive curvature.

## 2. From six lines to a spacetime cone

Here is the second, independent input. After isolating the gapless modes, suppose the complete leading generator on a fixed finite internal space is a real-linear Hermitian matrix pencil

$$
H(p)=\sum_{a=1}^{n}p_a H_a .
$$

A finite-range translation-invariant Hermitian lattice generator at an isolated zero-frequency multiplet supplies such a first derivative. In a basis splitting off its invertible gapped block the off-diagonal blocks start at first order, so eliminating the gapped block contributes only at second order. This argument assumes a smooth symbol near the chosen point and an actual gap to the dropped modes. A nonlocal or frequency-dependent reduction can violate the premise.

Assume the positive eigenvalues on each tested ray are exactly the slopes in the connected protected set for that ray. Include every positive eigenvalue. Reverse-direction positive eigenvalues specify the negative eigenvalues at $p$ since $H(-p)=-H(p)$. This spectral identification, including the meaning of the negative branch, is a substantive physical assumption.

Require balanced nonzero signs on each tested line, with half the eigenvalues positive and half negative. This can be checked separately or follows in $n\ge2$ if $H(p)$ is nonsingular for every nonzero $p$. In the latter case the positive count is locally constant on the connected punctured space, and negation exchanges the counts.

Choose any coordinate basis $e_a$. Test both orientations of the $n(n+1)/2$ lines

```math
e_a,\qquad e_a+e_b\quad(a<b).
```

On each such line the two distinct eigenvalues are $v(p)$ and $-v(-p)$. Write $N$ for matrix size, $`\ell(p)=\mathrm{tr}\,H(p)/N`$ for the linear drift and $G(p)=H(p)-\ell(p)I$. Balanced signs give $\ell(p)=(v(p)-v(-p))/2$ there. The spectral theorem gives

$$
G(p)^2=\left(\frac{v(p)+v(-p)}2\right)^2 I.
$$

The axis tests make each $G_a^2$ scalar. The pair tests make each $G_aG_b+G_bG_a$ scalar by subtraction. Expanding the square now proves it scalar **for every** $p$. The Lean statement [allRays](Stability.lean) proves this for any linear subspace of an associative real algebra used in place of the scalar matrices. Its hypothesis for a repeated axis follows by scaling the axis square by four. The eigenbasis lemma uses the underlying real vector space. A complex Hermitian eigenbasis gives a real basis by adjoining its multiples by $i$.

Define the real symmetric form

$$
Q_{ab}=\mathrm{tr}(G_aG_b)/N,\qquad
G_aG_b+G_bG_a=2Q_{ab} I .
$$

Then $G(p)^2=Q(p,p)I$. The form is positive semidefinite by Hermiticity. Check positive definiteness separately, or infer it from global nonsingularity and balanced signs everywhere. The six samples alone need not rule out an unsampled null direction. The nondegenerate characteristic law is

$$
(\omega-\ell(p))^2=Q(p,p).
$$

This quadratic form on frequency and momentum has one positive and $n$ negative directions. If both frequency signs must occur for every nonzero momentum also check $\ell^T Q^{-1}\ell<1$ in coordinates. Equal forward and reverse slopes would set the drift to zero. They were not assumed equal.

**What an observer would see.** Where packets follow the corresponding group velocities and all required directions can be prepared, differentiating the positive dispersion gives velocities $\ell+Qp/\sqrt{Q(p,p)}$ in the dual space. They form the boundary of an ellipsoid. This supplies the front used by the earlier [three-clock theorem in R103](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/observation-2026-12-24/Inside-R103/Cone/README.md), provided one independently justifies its common affine chart, linear trajectories, usable comparison signals and stable clock rates. With those extra assumptions the product of three forward Doppler factors divided by their three reverse factors must be one. A persistent loop mismatch challenges the combined premises. It cannot by itself diagnose which failed.

In a frame translated by the drift the squared spatial form on velocities is $Q^{-1}$. Euclidean distance after a linear change of coordinates is legitimate on that slice. Extending the same positive distance to elapsed time would miss the sign in the characteristic law. No prediction here selects three spatial dimensions, identifies a material front with the vacuum front, supplies a gravitational field equation, or gives a preferred physical rest frame.

## 3. Why five lines can fail

Use $Q_1=I$ and $Q_2$ equal to identity except for off-diagonal entries $(1,2)$ and $(2,1)$ of 0.6. Both are positive definite. They give identical speeds on the three axes and on the two sums involving axis three. On $e_1+e_2$ the centred positive frequencies are $\sqrt2$ and $\sqrt{3.2}$. A block diagonal pair of Pauli pencils with these quadratic forms is one explicit linear generator. It passes the spectral equality tests on the first five lines. The example does not claim a microscopic interaction implementing a protected graph everywhere.

More generally fewer than $n(n+1)/2$ directions leave a nonzero symmetric form $B$ with $B(p,p)=0$ on every sampled direction, by dimension. Then $I+\epsilon B$ and $I$ remain positive definite and indistinguishable there for sufficiently small nonzero $\epsilon$. Such forms are realised by taking linear combinations of anticommuting Hermitian involutions after a real square root of the form. Products of preceding Pauli Z matrices followed by one X provide any finite number. Thus this sample count is sharp for detecting arbitrary quadratic splitting by these directional spectra in the unrestricted matrix class. It need not be sharp if all matrix entries or additional symmetries are known.

## 4. Finite precision and real failures

Suppose the normalized energy mismatch at zero backward fraction differs from $(y-x)/2$ by at most $\epsilon$, a higher endpoint has a verified positive residual and the full path has no strict crossing. Then $x-y\le2\epsilon$. This is [unresolved](Stability.lean). A directed path of length $L$ adds at most $2L\epsilon$ to the spread. Matrix element uncertainty and lifetime bounds alone do not supply this residual estimate or establish the absence of a crossing.

There is a separate directly spectral check. Let $R(p)=G(p)^2-\mathrm{tr}(G(p)^2)I/N$. If $`\|R\|\le\eta`$ on the chosen lines at the specified vectors, then

```math
\|R(p)\|\le \eta\left(\sum_a p_a^2+3\sum_{a<b}|p_a p_b|\right).
```

Indeed the coefficient of $p_a p_b$ is $R(e_a+e_b)-R(e_a)-R(e_b)$. This is an operator residual bound in chosen coordinates. Equal slopes within a finite sample do not establish an exact continuum law without a quantitative remainder estimate for the first-order model.

* A disconnected or one-way graph leaves distinct slopes possible. A mass gap in the required partner, a missing polarization, a conserved quantum number, vanishing coupling or a momentum mismatch can block the inference.
* A common subadditive energy need not be quadratic. The sum of absolute coordinate values respects every triangle inequality, yet gives 8 and 4 on the two sides of the squared parallelogram test for distinct unit axes. The matrix and spectral assumptions do work.
* Decays with very small rates can leave good signals over every accessible distance. A pair of interacting modes can have different velocities. Kinematic protection is a proposed sufficient restriction, not an established property of observers or the universe.

## 5. Relation to existing work

Unequal speeds opening emission channels have precedents in [neutrino splitting](https://arxiv.org/abs/1904.10505) and [threshold analysis](https://arxiv.org/abs/hep-ph/0211466). A different argument for limiting speeds uses [renormalisation of interactions](https://arxiv.org/abs/1102.0789). The relation between a single optical cone and metric structure was studied in [premetric electrodynamics](https://arxiv.org/abs/gr-qc/0409072). Within this programme R103 already related a two-eigenvalue condition to Clifford matrices. The step tested here is the directed transition criterion followed by a finite set of spectral comparisons. No priority claim is made.

The remaining physical question is why the required modes would all have accessible pair channels and still be protected from strict kinematic openings. An independent route from the original record assumptions to these properties would change the status of the argument. Assuming the conclusion by declaring all unobserved transitions forbidden would not.
