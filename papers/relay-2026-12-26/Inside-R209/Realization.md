# Which mass lists are possible, and how many building blocks are required?

**Daniel John Murray · The Bounded Observer · R209 · Research draft**

[Guide](README.md) · [Necessary inequalities](Channels.md) · [Gauge theory comparison](Flux.md) · [Finite checks](fusion.py) · [Output](fusion.txt)

Take a specified compact metrizable internal group $K$. Write $m_\lambda$ for a finite nonnegative number for each irreducible complex representation. Consider the three requirements

$$
 m_1=0,\qquad m_{\bar\lambda}=m_\lambda,\qquad
 m_\nu\le m_\lambda+m_\eta
 \quad\text{whenever }\nu\prec\lambda\otimes\eta.
$$

**Converse theorem.** Every such list occurs as the exact threshold list of a local quantum field theory in four spacetime dimensions with a unique translation-invariant vacuum and the whole future cone as its joint translation support. One can realize the same list both with and without atoms of positive mass. Here we prescribe the observed subgroup of symmetries. The full symmetry group can be larger.

This proves an exact limitation on selection. For a fixed list of labels these three tests exhaust what the assumptions of [Channels](Channels.md) require of the numbers alone. Stronger assumptions about interactions, field content, scales, available operations or gravity may change the answer.

## 1 · Realization with sharp masses

Use independent real free scalar multiplets in their vacuum Fock representation. Include a neutral massless field. For each nontrivial conjugate pair, including a self-conjugate singleton, take the realification of one representative at the assigned mass. Its orthogonal action complexifies to the representation and its conjugate, with a harmless duplication in the self-conjugate case. The direct sum is faithful because the irreducibles separate points. There are at most countably many by separability of the square integrable functions on $K$ and character orthogonality.

Use the usual local Weyl algebras of the fields smeared with real compactly supported smooth tests. Covariance and local commutation follow from invariance of the positive shell measure and causal support of the Klein–Gordon commutator for each mass. The one-particle construction uses $d^3p/(2\sqrt{|p|^2+m^2})$, locally integrable also at zero mass. Spacetime test functions span densely on the shell by Fourier uniqueness. Exponential vectors then give vacuum cyclicity globally. Only vacuum has exactly zero four-momentum. The massless field gives every future total momentum in the closed support by adding two null momenta. For infinitely many multiplets take the incomplete tensor product based at the vacua, equivalently the symmetric Fock space over the one-particle direct sum. Finite products generate the net. Strong continuity follows from the dense finite tensor vectors.

An elementary excitation supplies the desired upper bound in each nontrivial label. For the converse consider any finite configuration. The mass of a sum of future momenta is at least the sum of their masses. For two terms this follows by going to a rest frame, or by continuity from strictly timelike momenta. Every representation in the symmetric product occurs in the full tensor product. By induction on the number of tensor factors its assigned cost is no greater than the sum of the elementary costs. Thus no configuration in label $\lambda$ has mass below $m_\lambda$. The spectral lower bound passes to the Hilbert sum and its closure. This gives equality for every threshold.

The construction uses familiar free fields. [Doplicher and Piacitelli](https://arxiv.org/abs/hep-th/0204230) construct theories with prescribed compact gauge groups under different requirements. We are specifying the **cost of the lowest support** in each accessible transformation class. We do not require this class to be a gauge charge of the fixed-point observable net. No phase-space compactness for an arbitrary infinite list is claimed.

## 2 · Same supports, no sharp massive particles

Replace each positive-mass multiplet by a generalized free field with a continuous probability density on $[m_\lambda,m_\lambda+1]$ positive in the interior. Integrate the one-particle scalar measures over this interval. Every threshold remains an infimum, and the lower bound argument is unchanged. Local commutation follows by integrating the same causal commutators. Spacetime tests are again total since the four-momentum resolves the mass parameter almost everywhere. The displayed interval width is an arbitrary positive choice in fixed units.

No one-particle positive-mass surface has nonzero spectral projection now. Neither does any finite product. With a continuous mass variable, holding spatial momenta and all other masses fixed makes the total squared mass strictly increasing in that positive mass variable. In a product of massless fields alone, fixing all but one momentum leaves a positive total mass level on a surface of Lebesgue measure zero, by varying the last radial momentum at fixed direction. Taking the countable Hilbert sum preserves the conclusion.

Thus the lowest support of a symmetry class can be sharply defined without a sharp particle. Even exact support data in every class cannot choose between the two constructions. Their spectral weights differ. [A finite-room test](Capacity.md) shows exactly which additional conditions exclude the continuous example.

## 3 · A sharp particle requirement under one extra hypothesis

Now assume that $K$ is finite and every nontrivial cost is positive. For nontrivial $\nu$ let

```math
 b_\nu=\min\{m_\lambda+m_\eta:\lambda,\eta\ne1,\ \nu\prec\lambda\otimes\eta\},
```

using infinity for an empty list. Call $\nu$ necessary for an additive particle description if $`m_\nu<b_\nu`$.

Assume the spectrum in each class is the closure of spectra of configurations of particles whose momenta add and whose internal labels combine by tensor product, including any neutral soft radiation. Require a finite list of nontrivially labelled particle types, with sharp elementary masses, available singly. This is a strong completeness premise. In particular, stable bound states must be counted in that list if they cannot be represented by separated constituents.

**Minimum list theorem.** Every necessary $\nu$ must occur as a particle label at mass exactly $m_\nu$. Conversely the necessary labels alone, plus the neutral soft field, suffice to realize *all* thresholds. Count irreducible labels, pairing conjugates if the counting convention groups particles and antiparticles.

For the lower bound take any configuration contributing to $\nu$. Discard neutral factors. If there are two or more nontrivial factors, split off the last and resolve the preceding factors into irreducibles. For any path yielding $\nu$, if the intermediate label is nontrivial, the mass is at least $b_\nu$. If the intermediate label is trivial, the final factor must already carry $\nu$ and the preceding nontrivial factors cost at least the least positive cost in addition. With only one nontrivial factor it must itself have label $\nu$. Finiteness now gives a uniform positive excess above the threshold in the absence of an elementary $\nu$ of the correct mass. Passing to spectral closures cannot remove this excess. This argument concerns **costs**, so the presence of neutral particles of arbitrarily small energy is harmless.

For sufficiency proceed in order of increasing cost. If $\nu$ is unnecessary it has a decomposition attaining $b_\nu=m_\nu$ into two strictly cheaper nontrivial labels. Recurse to a finite tree of necessary leaves. Use §1 with only the necessary multiplets. Products of independent momentum packets can realize any tensor constituent, including those antisymmetric in some internal factors. For repeated bosonic multiplets take disjoint small momentum supports near rest. Symmetrization embeds the tensor product with one factor in each orthogonal packet, and all packet energies approach their rest costs. The [Lean proof](Fusion.lean) checks the least-list result for finite abstract fusion rules with arbitrary neutral soft costs. The lower bound of §1 applies as before. This construction remains faithful since every irreducible is reached.

For a finite abelian charge group with zero-cost charges, their set $Z$ is a subgroup by symmetry and subadditivity. The two inequalities in opposite directions give $m(q+z)=m(q)$ for $z\in Z$. Apply the positive-cost statement to the quotient if only quotient labels are counted. Lifting to a realization of the full list requires zero-cost generators as well. No such quotient reduction is assumed for arbitrary nonabelian labels here.

## 4 · A consequence that reaches beyond counting

For a cyclic charge with $m(1)=1$ and $m(-q)=m(q)$, a theory whose only charged building blocks have unit charge of either sign predicts $m(q)=\min(q,N-q)$ under the additive premise. Strict lowering excludes this elementary list. It can arise from binding, from independent particles or from failure of the particle decomposition. Observing a lower threshold alone cannot decide between those explanations.

[The finite calculation](fusion.py) tests the recursive construction, including ties, and a nonabelian example. [The flux comparison](Flux.md) applies the same addition logic to a separate confining gauge theory observable. It keeps the physical assumptions for the two examples distinct.
