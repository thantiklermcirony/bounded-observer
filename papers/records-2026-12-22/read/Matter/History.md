[All studies](../../ORDER.md) · [Original source](../../collection/Matter/History.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What changed in the argument

[Overview](README.md) · [New theorem](Selection.md) · [Earlier five-label draft](Matter.md)

## Three different routes

The project's [Paper 6](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/library-2026-10-12/papers/paper6.md) derived charge assignments within a specified family of quark and lepton representations. The [20 December draft](Matter.md) started with binary labels and chose a spectrum by optimizing an observer's ability to recognize a reversed operation. It also gave a separate counting argument under an even exterior spectrum, a family floor and one-loop running.

The new route starts at the other end. It takes masses seriously. When the reference scalar settles in one direction, which previously chiral labels could possibly pair up? The mass condition does the work previously assigned to the deletion rule. The running condition can eliminate wider weights even when the particle list initially allows them. There is no assumption that the universe maximizes a score.

| Earlier input | Its role now |
|---|---|
| Binary labels | A conclusion for the net chiral weights. Other components can have wider weights. |
| An even exterior family and three or more copies of every member | One weight has signed multiplicity at least three. Pairing and the index bounds propagate the restriction. |
| Equal likelihood of each fundamental word, no pair correlations, a neutral empty word, pulse duration and a maximal return | Unused. There is no inferred sterile neutrino. |
| Erasing any direction hides reversal | Cancellation for one residual torus follows from mass pairing. Cross-block permutation symmetry transports this to all choices. |
| A particular gauge framework, four-dimensional Weyl matter and short-distance running | Still supplied. A physical reason to privilege these assumptions is needed. |

The distinction matters for the wider project. The [clock study](../Learning/Threshold.md) showed that time records can carry a dependence invisible on smaller projections. Here erasing an internal direction is tied to a change of physical symmetry. These are separate results. The clock proof cannot supply the gauge theory hypotheses.

## Why the symmetry has content

One sufficient microscopic explanation of the permutation condition is that the charges form a sum of entire $U(L)$ representations before a background distinguishes the blocks. Permutation matrices then preserve weight multiplicities. This would be a symmetry of the carrier. It need not be a symmetry of the Hamiltonian once the blocks have been distinguished. Gauge transformations within the blocks alone supply only the smaller permutation group. Choosing to treat all directions identically before separation is an extra physical step.

There is also a shorter route to the exterior representation if one **adds** a binary response premise. In an honest unitary representation of $U(L)$, require each rank-one phase generator to have only eigenvalues zero and one. All weights then lie in the binary cube. Each irreducible summand has a nonincreasing highest weight, hence one column of ones followed by zeros. By [highest weight classification](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf#page=147) this gives exactly the exterior powers, including the two endpoints. This observation is useful for the restricted extra matter in [the coupling calculation](Forces.md). The primary net-spectrum proof needs neither that representation of the full group nor the binary premise.

## Checks that break a proposed conclusion

**Remove cross-block permutation symmetry.** Start with one ordinary family and a conjugate neutral singlet. Shift $Y$ by $3(B-L)$ with the usual baryon and lepton numbers of left-handed fields. Equivalently the integer charges $6Y$ for $Q,u^c,d^c,L,e^c,N^c$ change from $(1,-4,2,-3,6,0)$ to $(7,-10,-4,-21,24,18)$. This is a valid representation of the same block group because it tensors with integer powers of the weak determinant. The ordinary Higgs Yukawa pairings, mixed and cubic anomaly cancellations, and nonabelian costs survive. Three copies still fit. The electric charges fail immediately as a model of our leptons. [Direct calculation](../../collection/Matter/counter.py) · [Results](../../collection/Matter/counter.txt). The freedom to mix with baryon minus lepton number in the presence of neutral singlets is discussed in [Paper 6, §8](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/library-2026-10-12/papers/paper6.md). This example shows why exchanging directions cannot just be called a convention.

**Fix two independent vectors.** Take six axes split $3+3$, three copies of $`\Lambda^2 V+2V^*`$, and one vector fixed in each block. This has net excess at least three, total fermion cost 18 per block, and cancelling cubic anomaly. Fixing just one leaves 30 unbalanced ordered characters per the [enumeration](../../collection/Matter/spectrum.txt). Fixing two leaves none. Indeed on $V=U\oplus1\oplus1$ with $\dim U=4$, the two copies of $U$ from $\Lambda^2 V$ pair with the two $`U^*`$. The remaining $\Lambda^2 U$ has a symmetric nondegenerate volume pairing. This gives allowed bilinears after breaking. The test does not construct a renormalizable ultraviolet origin for each bilinear.

**Drop the triple clue.** A seven-axis even exterior family on $3+4$ costs 16 for each block. With two copies the smaller block still has 32 below 33. One defining scalar adds at most one half. It passes the torus pairing test. The two-copy case is included to track the logical dependence of the count.

**Allow singleton blocks.** At five axes $2+2+1$ also has two nonabelian blocks and passes the same bounds. It retains an additional abelian direction before breaking. The theorem's block convention excludes this case. The [jet comparison](Evidence.md) is additional information about which kind of three-way interaction is seen in nature.

**Drop the weak running test.** Three families on $5+2$ cost 48 per block. The larger block has a ceiling of 55. Only the smaller block sees the failure. The observed running of the strong force alone cannot establish both hypotheses.

## Antecedents and status

Exterior representations and the familiar five-mode description are established mathematics in particle theory. See [Georgi's work on generations](https://doi.org/10.1016/0550-3213(79)90497-8), [Baez and Huerta, §§3–4](https://arxiv.org/pdf/0904.1556#page=33), [Shrock, eqs. 13–15](https://arxiv.org/pdf/0704.3464#page=3) on colour selection through running in particular supersymmetric embeddings, and [Shi and Shrock](https://arxiv.org/abs/1510.07663) on other asymptotically free chiral matter sets. The examples with rank-two antisymmetric tensors and conjugate fundamentals belong to that older class.

The contribution offered for review here is the inverse argument from the residual torus and the elimination of all other signed orbits in the stated class. No priority claim is being made. An independent reader should first attack the cross-block condition, the validity of charged bilinear masses at the elementary level and the ultraviolet domain on which both running signs were imposed.
