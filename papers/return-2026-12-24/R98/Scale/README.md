# When two records determine their own scale

[Map](../README.md) · [Return law](../Foundation/README.md) · [Orientation](../Orientation/README.md) · [Lean](Scale.lean) · [Reports](Lean-log.txt) · [Calculation](check.py) · [Replay](results.txt)

**The problem.** A weak source viewed with a sensitive detector can look exactly like a strong source viewed with a weak detector. Rotating one register in every possible way need not separate them. Can two independently prepared registers determine even the purity of the source when their interaction is unknown?

**Result.** Yes, under testable rank and reversibility conditions and an explicit model of composition. A single unknown interaction used once per experiment suffices for the scale if its reversibility is supplied. Using it at most twice also permits reconstructing its action and testing its volume change. No numerical calibration of a state, measurement, local gate or joint gate is used in the reconstruction.

This belongs to the setting of [gate set tomography](https://arxiv.org/abs/2009.07301), [system identification](https://arxiv.org/abs/1104.0583) and [separation of preparation and measurement errors via uncorrelated preparations](https://arxiv.org/abs/1910.07511). The focus here is a finite rank test with local marginal readout and a formula for the absolute inner product. No priority claim is being made.

## 1 · Experimental contract

* A single record is a quantum system of dimension at most $d\ge2$, represented with the [specified outcome rule](../Foundation/README.md). Each control is a fixed completely positive trace-preserving map. Histories must not secretly alter the subsequent tests. No selection on a successful readout is allowed in these tables. Lost events are outcomes.
* Use $m=d^2$ preparation procedures and $m$ binary tests. Each can be a sequence built from the same apparatus. The two slots implement identical copies. Any two of these preparations can be run **independently**, giving the tensor product state. Either slot can be read with the same local tests. Local controls can be chosen independently and act as products. The joint space has dimension $d^2$. There is no unrecorded memory outside these spaces that modifies the channels.
* A fixed two-slot map $W$ is available. Its entries are unknown. The protocol uses both orders of preparation choices and separate trials for the two output marginals. Independent preparations do not require copying a quantum state of unknown identity.

These are structural hypotheses. They are stronger than the assertion that observers have finite records. [Measured short-delay data](../Residual/README.md) show exactly why one should challenge the fixed-record premise.

## 2 · A coordinate system made of frequencies

Measure $H_{ij}$, the probability that test $i$ is positive on preparation $j$. Assume $H$ invertible. This both saturates the dimension bound and makes the preparations and effects bases of the real Hermitian space. Use linear combinations of the preparations as coordinates. The trace is the row of ones. For a control $g$ let $H_g$ be the table with $g$ inserted. Its matrix is exactly
$$
R_g=H^{-1}H_g .
$$
For example, the coefficients of any state with test probabilities $p$ are $H^{-1}p$. Negative coordinates in this basis are allowed. Physical mixed states remain positive in a physical realization. Any two realizations fitting the data have the same operational matrices, with the physical bases related by a single trace-preserving linear isomorphism.

**A test of reversibility.** For a fixed completely positive trace-preserving map on a finite square system, $|\det R|=1$ forces unitary conjugation. Indeed the determinant on the affine trace-one plane equals that of the full map by trace preservation. The compact convex body of states has nonempty interior there. Its image lies inside it with the same volume, hence equals it since a proper closed convex subset would omit positive volume. The inverse is positive and trace preserving by rescaling states. Both maps contract trace norm on Hermitian inputs by positive and negative decomposition. Thus they preserve trace distance, map pure states bijectively to pure states and preserve transition probabilities by the two-pure-state distance formula. [Wigner's theorem](https://doi.org/10.1063/1.1704188) gives unitary or antiunitary transport. Transposition on one half of a maximally entangled pair gives the swap divided by dimension, with a negative antisymmetric eigenvalue. Complete positivity excludes this option as a channel.

For the rest require reversibility on the chosen local controls. The joint map must also be reversible for the scale conclusion. These can be assumptions or exact determinant tests. No finite noisy estimate can establish exact volume preservation.

Let $V$ be the trace-zero subspace, $q=d^2-1$. Require the only invariant symmetric forms on $V$ under the local controls to be multiples of one positive definite form. Solve
$$
R_g^T h R_g=h\quad\text{on } V
$$
for all controls. This is linear in $h$. One positive form exists because the unitary actions preserve trace inner products. Uniqueness implies no proper invariant subspace since projecting onto one would give an independent invariant form. Therefore there is a unique common fixed point of trace one, denoted $u$ and physically equal to $I/d$. Choose any positive normalization of $h$ and a basis orthonormal for it. In coordinates $(t,x)$ with state $tu+x$, the unknown physical metric must be

```math
d\mathrm{tr}[(tu+x)(su+y)]=ts+c\,x^T y,\qquad c>0 .
```

The notation $x,y$ on the left denotes the matrices represented by these coordinates. The numerical constant $c$ is still unknown. For interior states and effects, one can change the state contrasts by a common factor near one and divide the detector contrasts by the same factor, preserving all single-system unitary probabilities.

## 3 · The interaction fixes the scale

In the product basis omit the fixed identity column and trace row. The two remaining parts are

```math
L=(V\otimes u)\oplus(u\otimes V),\quad C=V\otimes V,\qquad
W=\begin{pmatrix}A&B\\ C_0&D\end{pmatrix}.
```

Use $d^2\mathrm{tr}$ on the two-system Hermitian space. The metric is $cI$ on $L$ and $c^2I$ on $C$ by multiplication of traces. Marginal observations read precisely the $L$ coordinates, since a trace-zero factor disappears under partial trace. For every pair of basis preparations perform the $m$ tests on either output, then apply $H^{-1}$ to each marginal. Linear extension gives the **whole top row of blocks** $[A\ B]$. No joint detector is needed.

In orthonormal physical coordinates the top row becomes $[A\ B/\sqrt c]$. Hence
$$
I-AA^T=BB^T/c .
$$
For **any** $B\ne0$, the trace fixes

```math
\boxed{c=\frac{\|B\|_F^2}{2q-\|A\|_F^2}},\qquad
\boxed{\mathrm{tr}(\rho^2)=\frac{1+c\|x_\rho\|^2}{d}} .
```

The denominator must be positive. Check the entire matrix identity after estimating $c$. It imposes more than the scalar equality. Overlaps and detector norms follow by the same metric and its dual. The absence of an absolute spatial reference is immaterial. The scale came from how independent records combine and then interact.

**Failure modes.** If $B=0$, reversibility gives $C_0=0$ too. No observable contrast transfers from correlations in any word made from this map and local controls. Pure swaps and uncoupled evolutions are examples. For small $B$, the denominator is small and inference can be unstable. More precisely, write $`L_0=2q-\|A\|_F^2`$, $`N_0=\|B\|_F^2`$. If perturbations give scalar errors at most $`l<L_0`$ and $n$ respectively, the ratio error is at most $(n+c l)/(L_0-l)$. For a Frobenius block error $\epsilon$ the corresponding squared-norm error is bounded by $`2\epsilon\|\mathrm{block}\|_F+\epsilon^2`$. Upstream matrix inversions can add much larger errors. Correlation between the two inputs or non-unitary leakage can mimic a change in scale.

## 4 · Two uses expose the hidden block

The following step also works **before** imposing joint unitarity. Restore the trace row and column, so a non-unital map is allowed. Let $P$ retain trace and both marginal contrasts. For each product of local control words $K_i$, measure $P W K_i W$. With the one-use matrix $P W$, form vertical stacks

```math
\mathcal O=[P\,;\,PWK_1\,;\ldots],\qquad
\mathcal R=[PW\,;\,PWK_1W\,;\ldots].
```

The exact identity $\mathcal O W=\mathcal R$ recovers $W$ when $\mathcal O$ has full column rank. This rank is measurable. Test unused words to detect inconsistent fits. The full-rank condition is attainable whenever the span of the local traceless control words is all of $\mathrm{End}(V)$ and $B\ne0$. Indeed the restrictions of product words span all endomorphisms of $C$. For any nonzero hidden vector there is then some word moving it into a direction seen by $B$. Finite-dimensionality allows selection of a finite spanning stack. One may simply append a control whenever it expands the observable row space, closing under the independent local generators until no further growth. No word needs more than two joint interactions.

With a reconstructed $W$, the joint determinant is an internal check on the premise of section 3. These tests are necessary under the contract. They do not by themselves prove that the supplied tables admit a physical realization. [Orientation](../Orientation/README.md) identifies the remaining ambiguity when such a realization exists.

## 5 · Synthetic reconstruction

The [program](check.py) supplies two examples. In dimension three the input eigenvalues are the unchanged, left-change and right-change probabilities for the complex $G$ state in [R97](../../R97/Bank/README.md). Treating those outcomes as a fresh, isolated three-level mixed register is an additional implementation assumption. The complete synthetic example independently chooses local controls, tests and a joint unitary. It uses experimental tables as the sole numerical inputs to the inversion, with the dimension and operation labels. These tables are **simulated**.

| Local dimension | Rank of $H$ | Stack rank | Recovered initial purity | Unused three-interaction probabilities verified |
|---:|---:|---:|---:|---:|
| 2 | 4 | 16 | 0.596800000 | 128 |
| 3 | 9 | 81 | 0.384038949 | 1,458 |

All source overlaps and the entire joint map were checked against the generators in the inferred basis. The last digits are numerical. The measured [hardware table](../Hardware/README.md) is a separate single-device experiment and does not realize this two-system protocol.

Lean verifies linear recovery, the scalar scale equation and several identities in the [classical alternative](../Shift/README.md). The metric and identifiability proofs are written mathematics.
