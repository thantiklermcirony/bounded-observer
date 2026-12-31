# Measuring the size of the memory from inside

[Overview](README.md) · [Comparison procedure](Access.md) · [Python simulator](Occupied.py) · [Reproduction](Occupied.txt)

The observer has a finite, nonempty list of reproducible memory preparations. Their carrier is a finite complex matrix system of unknown dimension. The observer can perform reliable pairwise Lüders swap measurements with fresh inputs and keep signed results through a finite tree. The order of matrix multiplication and a spatial reference frame need never be given to the observer.

**Claim.** Exact comparison means suffice to find the dimension $k$ of the joint support of the supplied preparations and to decide whether their perfect returns protect the entire joint law on that support. Unused levels remain undetermined. This is a finite terminating procedure for a fixed list and a given finite realization. There is no assumed uniform bound on the resources for an unknown realization.

### Compute two numbers

Build the Jordan span of the actual preparations using products and linear combinations, **without adjoining the ambient identity**. Keep a linearly independent list $B_1,\dots,B_r$ of actual comparison trees. Check their pairings using the sign procedure, including their squares. Each time a tree is added, test all its products with earlier trees and itself. Stop when every pair is accounted for. Exact Gram rank detects independence because the trace pairing on Hermitian matrices is positive definite. Finiteness guarantees termination and bilinearity guarantees closure. A zero sign mean alone need not mean a zero table.

The observer now has

```math
G_{ij}=\mathrm{Tr}(B_iB_j),\qquad b_i=\mathrm{Tr}\,B_i.
```

The answer is
$$
\boxed{k=b^\mathsf{T}G^{-1}b,\qquad
\text{perfect returns force protection on the occupied sector}\ \Longleftrightarrow\ r=k^2.}
$$
This asks what perfect returns would imply. An observer must also test that the returns really match, using a common positive trace-preserving law and full-rank active preparation as in [Mixed](Mixed.md).

### Why the formula works

Let $Q$ be the support projector of the sum of the preparations. Every generated table is supported there. A polynomial equal to one on the nonzero eigenvalues of that sum and zero at zero produces $Q$ without a constant term. Powers are available by Jordan multiplication, so $Q$ belongs to the span and acts as its identity.

Write $Q=\sum_j c_j B_j$. Pairing with each $B_i$ gives $Gc=b$. Taking the trace gives $k=b^\mathsf{T}c$. [Word507.occupied](Word.lean) checks the trace calculation even before imposing independence, given support, span, idempotence and a solution of the linear system. The measured dimension is basis invariant under changes of the tree list.

If the returned states match, the sum of preparations returns as well. The positive joint output for the full-rank active test and that sum has zero weight outside $I\otimes Q$. It is supported inside. Every positive joint input on the occupied sector is dominated by a multiple of this test input, hence its output stays inside too. Apply [the exact theorem](Mixed.md) there. For the converse the projection rival on this sector extends to the full carrier by discarding coherences between the sector and its complement, then treating each block separately. With $k=1$ protection on that one line is automatic under perfect return. Neither the formula nor the theorem says anything about preservation of an untested larger carrier.

### What the calculation can and cannot distinguish

The [exact replay](Occupied.txt) provides the search routine only with the count of preparations and a function returning rational sign means. A separate simulator holds the matrices. These are generated examples.

| Supplied three-level pair | Ambient dimension in simulator | Inferred $k$ | Rank $r$ | Protection forced on occupied sector |
|---|---:|---:|---:|---|
| Twisted pair | 3 | 3 | 9 | Yes |
| Same pair with three empty levels | 6 | 3 | 9 | Yes |
| Two equally populated identical blocks | 6 | 6 | 9 | No |
| Real pair with one empty level | 4 | 3 | 6 | No |
| Dephased pair with two empty levels | 5 | 3 | 3 | No |

The two six-level cases have the same number of independent tree directions. The signed comparisons distinguish their occupied dimensions. In the duplicated case dephasing between the blocks preserves both inputs and removes a coherence the observer never supplied. The duplicated case still contains a logical three-level system.

**Exact limitation.** Adding an arbitrarily small population to a formerly empty level can change $k$ discontinuously. Every fixed finite tree mean varies continuously. No fixed precision suffices uniformly for this dimension claim. The procedure also cannot rule out a hidden process that remembers which comparisons will be performed, or tell whether the assumed instrument is available in nature. A repeated source, the quantum joint state model, the comparison rule and the accuracy of the sign records are genuine inputs.
