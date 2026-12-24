[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R125/Selection/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# When two readable records select one input axis

**Daniel John Murray · Bounded Observer R125 · Ongoing research · 25 December 2026**

[Research map](../README.md) · [Reconstruction and exact tradeoffs](Calibration.md) · [Numerical checks](../../../../papers/records-2026-12-25/Inside-R125/Selection/check.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R125/Selection/check.txt) · [Lean](../../../../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean) · [Axioms](../../../../papers/records-2026-12-25/Inside-R125/Selection/Selection-log.txt)

Imagine asking several people which bit they can read from one device. Let them use different detectors. Even let them choose a detector after learning which question is being asked. Do the records force one common question?

**There is a sharp threshold for a two-state input.** If each proposed sharp bit is readable with success strictly above **85.3553…%** by at least two separate recipients, one projective measurement on the input, followed by copying its one classical answer, can meet **all those success guarantees at once**. The two recipients can differ from question to question. The bound is exact at the level of these guarantees. Matching all the other statistics of the apparatus is a harder requirement.

At the threshold itself, two quantum recipients can each read every axis on a whole great circle with that same reliability. No single copied bit can do so. At perfect reliability the input axis that survives is unique up to exchange of the two labels. Below perfection there is a calculable range of ambiguity.

## 1. What counts as the same experiment?

Take a logical qubit inside one degenerate energy sector. A direction $n$ of unit length specifies the sharp bit with preparations
$$
 \rho_{\pm,n}=(I\pm n\cdot\sigma)/2 ,
$$
chosen with equal probabilities. Directions $n,-n$ are the same question with opposite labels. A fixed quantum channel $\Lambda$ takes the input to finite registers $B_1,\ldots,B_m$. These are disjoint tensor factors. Each reader uses just one, with a local two-outcome measurement. It may depend on $n$. Readers need no common calibration of their local observables. We do need one calibrated logical input space and a consistent meaning of the tests.

The preparation of the apparatus, including any thermal state, reference, shared randomness and entanglement between its parts, is independent of the chosen sign and axis. The writing channel is fixed before the question is revealed to the readers. There is no side route from the preparation to an answer. Classical flags, losses and abstentions have to be included in the scoring channel. There is no selection of favorable trials.

For marginal $\Lambda_i$, put

```math
 \tau_i=\Lambda_i(I/2),\qquad D_i(n)=\Lambda_i(n\cdot\sigma/2),
 \qquad c_i(n)=\|D_i(n)\|_1 .
```

A signed local answer is a Hermitian contraction $O$. Its success is $(1+\mathrm{tr}[O D_i(n)])/2$. Taking the sign of $D_i(n)$ attains $(1+c_i(n))/2$. We call $c$ the contrast. Nothing requires that actual readers attain the optimum. Upper bounds on all local decoders apply to restricted readers as well. Constructions here assume the ideal degenerate operations and prepared blank memory are available. No zero-work preparation or thermal reset is implied.

## 2. Sharp selection theorem

Consider any collection of targets $n_j$ and contrast guarantees $c_j$ satisfying

```math
 1/\sqrt2<c_j\le1.
```

Every $j$ must have two distinct eligible readers with $c_i(n_j)\ge c_j$. Arbitrary further requirements of this form on other readers can be included. Then the **exact feasibility criterion** when the channel may be designed is the existence of a single unit vector $u$ such that
$$
 \boxed{\quad |u\cdot n_j|\ge c_j \quad\text{for every }j .\quad} \tag{1}
$$
Sufficiency follows by measuring $u\cdot\sigma$, copying the sign to every register and choosing each public label convention by the sign of $u\cdot n_j$. Necessity applies to any one channel satisfying the specified tests. If requirements are given for individually named readers, the statement uses the common guarantee demanded of the two or more names for each target. A higher guarantee made by only one reader is outside (1).

In particular take $c_j$ to be the **second largest** local contrast for question $n_j$, whenever that value exceeds the threshold. The same copied input bit dominates every such redundant score. The theorem does not claim that the original device measured that bit internally. Section 5 gives a restriction on its actual channel.

### Step A. A local score matrix, even for incompatible local tests

Prepare the normalized maximally entangled state of the input with a qubit reference and apply $\Lambda$ to the input half. Purify the resulting state to $|\Omega\rangle$, retaining all unused systems. Let $S(n)=(n\cdot\sigma)^T$ on the reference, with transpose in the preparation basis. Use the real inner product $`\mathrm{Re}\,\langle x|y\rangle`$ on the complex vector space. Let $P_i$ be orthogonal projection onto the real subspace of vectors $O_i|\Omega\rangle$ for all Hermitian operators on register $i$. Define a real symmetric matrix by

```math
 n^T Q_i n=\|P_i S(n)|\Omega\rangle\|^2 .
```

This is quadratic in the **input** vector, even if the optimal local measurement changes discontinuously. The reference identity gives $\langle S(n)O_i\rangle=\mathrm{tr}[D_i(n)O_i]$. For contractions, $`\|O_i|\Omega\rangle\|\le1`$. Hence
$$
 c_i(n)^2\le n^T Q_i n\le1 .
$$
The upper bound also holds for the squared normalized correlation of any Hermitian $O_i$, using its root mean square on $|\Omega\rangle$. If the projected vector is nonzero the optimum is attained by choosing the corresponding operator and normalizing the vector. Thus the squared optimum equals the quadratic form. This auxiliary optimization permits large eigenvalues. It is a proof device, not a proposed binary detector.

If $n\perp m$ and $i\ne j$, then
$$
 n^T Q_i n + m^T Q_j m \le 1 . \tag{2}
$$
Indeed the Hermitian products $S(n)O_i$ and $S(m)O_j$ anticommute because the reference Pauli operators anticommute and the two local operators commute. Applied to $|\Omega\rangle$ they give real-orthogonal vectors. Their norms are those of the local test vectors. Normalize both, apply the two-vector Bessel inequality to $|\Omega\rangle$ and take the separate optimizing operators. A zero projection contributes zero. No independence between the records was used.

### Step B. Two readers answering any number of questions

Fix two readers $i,j$ and set $Q=(Q_i+Q_j)/2$. The top two eigenvalues $m\ge l$ of $Q$ obey $m+l\le1$ by applying (2) to orthogonal eigenvectors in both orders. Let $u$ be a top unit eigenvector. For $x=|n\cdot u|^2$,
$$
 \min(c_i(n),c_j(n))^2\le n^TQn\le mx+l(1-x)\le\max(1/2,x).
$$
The last bound follows from $l\le m$, $m+l\le1$, $l\ge0$. Above half in squared contrast, $m>1/2$ and $u$ is unique as a line for this matrix. Equation (1) follows on the entire collection served by this pair. We have not asked either recipient to measure several incompatible observables together.

### Step C. Different readers for different questions

First consider up to three requested directions. If their reader sets permit choosing a distinct recipient for each, perform those particular measurements together on the separate outputs. Pulled back through the channel this is a single input measurement. For a finite outcome label $s$ its effects have the form

```math
 G_s=p_s(I+r_s\cdot\sigma),\quad p_s\ge0,\quad
 \sum p_s=1,\quad \sum p_s r_s=0,\quad \|r_s\|\le1 .
```

A signed answer $a_s\in[-1,1]$ has contrast $\sum p_s a_s(r_s\cdot n)$. Its square is bounded by $n^TQn$ for $Q=\sum p_s r_s r_s^T$ by Cauchy–Schwarz. This matrix has trace at most one, so Step B's spectral argument applies again.

Otherwise, with at least two eligible recipients per direction, the only obstruction for a triple is that their union contains just two recipients. In that case Step B applies directly. Thus every triple, pair and singleton has a suitable common line. This step relies on a single collection of disjoint elementary registers. Three overlapping coalitions are not necessarily three such registers.

### Step D. Why triples settle an arbitrary collection

Choose one target as anchor and orient every other target to have positive dot product with it. This is unambiguous. Any two targets oriented toward a common local witness make angles strictly below $45^\circ$ with it and hence have positive dot product with each other. Applying this to triples including the anchor proves that the chosen orientations are pairwise acute. In any other feasible triple the signs relative to its witness must therefore all agree, and we can orient that witness accordingly.

For a finite list take the nearest point $v$ to the origin in the convex hull of the rescaled targets $x_j=n_j/c_j$ with these orientations. The anchor strictly separates the hull from zero. Minimality implies $`v\cdot x_j\ge\|v\|^2`$. Every positively weighted term in a convex representation of $v$ must attain equality. These points lie in a plane, so at most three suffice to represent $v$. Their common witness has dot product at least one with all three rescaled targets and hence with $v$. Thus $`\|v\|\ge1`$ and $`u=v/\|v\|`$ works for all targets. The closed sets of feasible axes lie on a compact sphere, so finite intersection extends this to an arbitrary collection. Empty collections are trivial.

The proof is also an algorithm. For a finite list the optimal common scaled margin is $`\|v\|`$. No unit witness can have a larger minimum signed dot product with the rescaled targets since $v$ is their convex combination. The maximizing orientation is unique by equality in Cauchy–Schwarz. Other axes can meet lower demands. This is a reconstruction of a sufficient input basis from calibrated constraints, distinct from identifying the microscopic mechanism.

## 3. What goes wrong at the threshold?

Use the qubit isometry
$$
 |0\rangle\mapsto|00\rangle,\qquad
 |1\rangle\mapsto(|01\rangle+|10\rangle)/\sqrt2.
$$
For either output, both equatorial Pauli components shrink by $1/\sqrt2$. Each reader can achieve success $(1+1/\sqrt2)/2$ on every equatorial axis by choosing the appropriate local detector. Every proposed common projective input has some equatorial direction perpendicular to it and scores chance there. This is the familiar economical [phase-covariant cloner](https://arxiv.org/abs/quant-ph/0412201). Its role here is to certify the precise strict boundary of the two-recipient selection statement. The threshold is uniform over networks where a guarantee may be made by just two readers. We do not assert optimality of the same threshold for every stronger network requirement.

A single recipient alone can store the full qubit and read every sharp bit perfectly once told the question. With two high-reliability recipients the ambiguity is bounded even when the active pair varies. For a common success floor $p$ above threshold every candidate axis lies within angle $\arccos(2p-1)$ of the common line. Two candidate lines can be separated by as much as twice this angle, attained by two targets straddling a copied axis. At 99% success the separation is **22.956682 degrees**. This concerns target questions. The actual axes of two calibrated output detectors are much closer, as shown in [Calibration](Calibration.md).

## 4. A calibrated detector need not know the input basis

Given tomography of a fragment channel, the matrix $Q_i$ in Step A needs no explicit purification. For each input coordinate $k$ solve

```math
 \tfrac12(\tau_i L_k+L_k\tau_i)=D_i(e_k),\qquad
 (Q_i)_{kl}=\mathrm{Re}\,\mathrm{tr}(D_i(e_k)L_l).
```

Set the solution to zero on the null-null block of $\tau_i$. In its eigenbasis the other entries are $2D_{ab}/(\tau_a+\tau_b)$. Positivity of $\tau_i\pm D_i(n)$ ensures the needed support. These are the projection normal equations from Step A, equivalently symmetric logarithmic derivatives at the maximally mixed input. For a unit direction, the combination $L(n)$ is itself a contraction. Indeed in each of its eigenvectors with positive $\tau_i$ weight the eigenvalue is the ratio of the $D_i(n)$ expectation to that weight, bounded in modulus by one. The null block is zero. Consequently
$$
 c_i(n)^2\le n^TQ_i n\le c_i(n).
$$
The middle quantity is especially convenient for a fixed pair. Its average matrix selects a unique axis whenever the high-score hypothesis holds. These equations presume calibrated input preparation and known measurement operators on the fragment. An uncalibrated consensus alone cannot supply that information.

## 5. The channel itself loses access to transverse information

A shared decision guarantee might be reproducible by a classical bit while the actual output retains additional quantum information. There is a quantitative limit. If some direction $n$ has two disjoint readers at contrast $c$, **each individual output channel** obeys

```math
 \|\Lambda_i-\Lambda_i\circ\Delta_n\|_\diamond
 \le \sqrt{1-c^2},\qquad
 \Delta_n(\rho)=\sum_{\pm}\Pi_{\pm,n}\rho\Pi_{\pm,n}. \tag{3}
```

The norm here is the full diamond norm, without the factor one half. The same statement holds for a coalition leaving one such reader outside. The $n$ used in (3) is an actual tested direction. A common line reconstructed by (1) need not itself have received the same score.

For each output in question choose a good reader in its complement. Purify the channel and denote the two branch vectors by $\psi_\pm$. Split that external reader coherently into binary outcomes of its sign test. Let $p_s,q_s$ be the two conditional laws. For the off-diagonal image $`C=\Lambda_i(|+_n\rangle\langle-_n|)`$, tracing the external reader removes cross-outcome terms. Each remaining term has trace norm at most the product of its two vector norms by trace-norm duality. Thus

```math
 \|C\|_1\le\sum_s\sqrt{p_s q_s}\le\sqrt{1-c^2}.
```

For the last inequality apply Cauchy–Schwarz to the difference and sum of the square roots in total variation, which is at least the test contrast. Finally the diamond norm on the left of (3) equals $`\|C\|_1`$. For any operator on input and ancilla, its off-diagonal part has trace norm at most the original, by taking half the difference from conjugation by the sign operator. That part has trace norm equal to the sum of the trace norms of its two off-diagonal blocks. Applying the map and the triangle inequality gives the upper bound. A maximally entangled input attains it.

**More copies cannot improve (3) without extra assumptions.** In the chosen basis let

```math
 \begin{aligned}
 |0\rangle&\mapsto |0\rangle_A(\sqrt{1-e}|0^m\rangle+\sqrt e|1^m\rangle),\\
 |1\rangle&\mapsto |1\rangle_A(\sqrt e|0^m\rangle+\sqrt{1-e}|1^m\rangle).
 \end{aligned}
```

Every additional bit has sign contrast $1-2e$ for $0\le e\le1/2$. Their errors in that test are fully correlated. Register $A$ retains off-diagonal amplitude $2\sqrt{e(1-e)}$, saturating (3) for any positive $m$. The full isometry still preserves the entire qubit. In the exact $c=1$ case every individual output factors through the same dephasing and can be generated from that bit alone. This establishes an operational form of basis selection without postulating statistical independence of many copies.

## 6. Scope, sources and reproducibility

The broader problem of preferred records has substantial precedents. [Ollivier, Poulin and Zurek](https://arxiv.org/abs/quant-ph/0307229) study redundant environmental information. [Brandão, Piani and Horodecki](https://arxiv.org/abs/1310.8640) establish general common-measurement approximations for many fragments. [Ollivier](https://arxiv.org/abs/2202.06832) treats imperfect and overlapping records. Related complementary information bounds using quantum Fisher information appear in [Faist and coauthors](https://arxiv.org/abs/2207.13707). The question isolated here concerns exact feasibility of high balanced qubit scores with two independent access routes per target, including varying pairs and incompatible later choices. No priority claim is made.

The model assumes quantum mechanics, an identifiable two-dimensional input and the physical disjointness of outputs. The argument allows mixed environments and coherent alternatives. It neither singles out a basis in the absence of a functioning recording process nor explains an individual experienced outcome. No laboratory data are reported.

Run **python -B check.py** with Python 3.12 and NumPy to reproduce [the checks](../../../../papers/records-2026-12-25/Inside-R125/Selection/check.txt). Run **lean -j4 -DwarningAsError=true Selection.lean** with the project mathlib toolchain. [Lean](../../../../papers/records-2026-12-25/Inside-R125/Selection/Selection.lean) covers the real projection and two-vector estimates, scalar spectral cap, joint moment bounds, orientation inequality, the finite three-to-all convex theorem, and selected detector bounds. The physical reduction, reader assignment, spectral decomposition, compactness passage, channel norm and examples are written arguments.
