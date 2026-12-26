# What can the records name uniquely?

**Daniel John Murray · The Bounded Observer · R208 · 26 December 2026 · Research draft**

[Guide](README.md) · [Record protocol](Static.md) · [From records to a cone](Cone.md) · [A sharp example](Triangle.md)

## 1 · Recovering the accessible dynamics

Use the assumptions of [Static](Static.md). For a word $w$ let $x_w=B_{a_k}(s_k)\cdots B_{a_1}(s_1)\Omega$, and include the empty word. Their closed linear span $\mathcal H_{\rm acc}$ is invariant under the ports and their adjoints, and under all time translations, which shift all times together and fix the vacuum. It is therefore reducing. Every experimental evolution starting on this subspace stays inside it on the target factor.

If two candidates give the same probe records with matched port and clock labels, the inner products $\langle x_v,x_w\rangle$ agree by taking adjoints and reversing the first word and adjoining the second one. Thus $`x_w\mapsto x'_w`$ preserves the norm of every finite linear combination, including zero. It extends by completion to a unitary $U$ between the two accessible spaces. It maps the vacua and intertwines every port by prepending a letter. It intertwines time translations by shifting every letter. Thus the self-adjoint generators agree under $U$, including their domains, by uniqueness of the strongly continuous group generator. The ground energy is referenced to zero. This is the cyclic representation construction applied to physically inferred moments.

If these words span densely in the full Hilbert space, the whole vacuum dynamics is identified up to that unitary. If the ports and their translates also generate the local algebras region by region, the correspondence identifies the local net, by invariance of generated von Neumann algebras under unitary conjugation. Region generation is a separate assumption about which operations are available where.

## 2 · When three target probes suffice

Suppose the vacuum and single insertions $B_a(t)\Omega$ already span densely in each candidate. Two-insertion moments and lower orders identify their Gram matrix. That gives a unitary between their spaces and fixes time evolution. The remaining question is how each port acts on excited states.

For every pair of these vectors $x,y$ and port $B$, the entry $\langle x,B y\rangle$ is a moment of order at most three. Hence $U B y=B' U y$ by testing against a dense set. Boundedness extends this equality to the whole space. Thus **three active target probes at a time suffice** under the stated coverage. The number of settings, clock resources and repetitions can still be arbitrarily large. More generally if words of length at most $h$ span densely, $2h+1$ interventions suffice in this sense.

The [triangle](Triangle.md) requires three distinct ports even if every possible experiment with any pair is allowed, and satisfies the one-insertion span condition. It shows the bound can be tight.

In dimension $m$ select $m$ independent vectors. For $G_{ij}=\langle x_i,x_j\rangle$ and $K^B_{ij}=\langle x_i,Bx_j\rangle$, an orthonormal realization of $B$ has matrix $G^{-1/2}K^B G^{-1/2}$. Translations follow by the same formula with the second vector translated. If $`\|G-\widehat G\|\le\epsilon<\lambda_{\min}(G)`$, the norm of the estimated inverse square root is at most $1/\sqrt{\lambda_{\min}(G)-\epsilon}$. Near dependence can make recovery expensive even before one accounts for the inversion in Static §§5–7.

[Span.lean](Span.lean) formalizes the Hilbert-space implication using the closure of the graph of the paired spans. It assumes equal Gram matrices and the two dense spans. The record-to-moment step is a separate analytical argument.

## 3 · What is inaccessible

* Append a second system with generator $D\ge0$ in a ground state and let every port act trivially on it. No protocol built solely from those ports can determine $D$. Completeness requires independent coverage evidence.
* Even with full vacuum access, disjoint charge representations may be inaccessible to the chosen neutral algebra.
* Common energy rescaling accompanied by inverse time rescaling preserves all dimensionless probabilities. A calibrated frequency sets the reporting unit. The laboratory phase convention matters.
* This correspondence does not select a privileged set of field variables or a unique Lagrangian.

The energy assumption in Static §7 matters. Start with the strictly positive Cauchy density proportional to $1/(1+x^2)$. Perturb it by either sign of a sufficiently small real Schwartz function whose Fourier transform is smooth, even, nonzero and supported outside the tested interval and its reflection. Both integrals remain one, both densities remain positive, and their short-time transforms agree exactly. Neither measure has a lower spectral edge. This illustrates the loss of a step in the two-point inference. It does not settle the power of higher-order measurements in that class.

## 4 · Connection to particles and scattering

If the calibrated translation action and local algebras have been identified, so have the spectral measures and their multiplicities. A change of coordinates preserving those labels transports the joint spectral projections. The comparison has not fixed which masses occur before seeing the data.

Under the extra Haag–Ruelle assumptions of a local relativistic theory with an isolated massive shell, use the shell restriction $u$ of the resulting vacuum unitary $U$. On separated smooth packets the incoming and outgoing wave operators are strong limits of products of smeared translates of local operators on the vacuum. Apply $U$ to those approximants. The local operators, translations, vacuum and shell vectors are intertwined, so every finite approximation matches with the corresponding primed one. Boundedness of $U$ and density give

```math
 U W^\pm = {W'}^\pm \Gamma(u),\qquad
 \Gamma(u)(W^+)^*W^- = ({W'}^+)^*{W'}^- \Gamma(u)
```

on the specified free asymptotic space. Here $\Gamma(u)$ is the direct sum of the symmetrized tensor powers. For the underlying scattering construction see [Dybalski and Gérard, §6.2](https://arxiv.org/pdf/1308.5187#page=18). Completeness of all scattering channels is unnecessary for this implication.

This direction differs from inversion of collision data. Agreement of the richer local records can force agreement of the collision law. A shared collision law alone has not been shown to fix those records. The static procedure can infer a scattering operator without loading the answer into a coherent source. Physically realizing a prescribed collision with exactly that apparatus is a stronger demand. [Exchange](Exchange.md) addresses actual preparation under extra control assumptions.

## 5 · Why this still leaves a selection problem

A three-level system with energies $(0,1,2)$ or $(0,1,3)$ admits the very same installed contact design, the same ground preparation and the same mean probe energy bound. With ports joining the three levels, both laws are identifiable. Their correlations differ. Existence of an observer with the stipulated measurements cannot force that last energy to take either value. The target of a law-selection argument must be a further restriction excluding at least one such realization. Identifiability by itself does not do that work.
