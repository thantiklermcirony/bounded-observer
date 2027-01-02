# R572 · One scale per vertex

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../papers/scales-2027-01-02/)

R572 counts the positive, negative and zero directions of the Regge action near a flat periodic geometry. Lean checks 17 algebraic implications. The geometric proof, the passage between triangulations and the reference matrix calculations have separate written or computational arguments.

## Guides and checks

[Research edition](../papers/scales-2027-01-02/README.md) · [Study guide](../papers/scales-2027-01-02/Draft-R572/README.md) · [Overview](../papers/scales-2027-01-02/Where-we-stand-R572.md) · [Replay](../papers/scales-2027-01-02/R572-replay.txt) · [Study index](../registry/studies-R572.json) · [Earlier study](relay571.md)

Start with the [written theorem](../papers/scales-2027-01-02/Draft-R572/Global.md). The [four-dimensional proof](../papers/scales-2027-01-02/Draft-R572/Four.md) supplies the geometric sign and cancellation premises used in the algebra below. The [reference grid](../papers/scales-2027-01-02/Draft-R572/Grid.md) has a separate exact calculation. The [scale response](../papers/scales-2027-01-02/Draft-R572/Contour.md) assumes an integration rule. The directory compares source names with saved axiom reports. Compiling Lean is a separate step.

## Lean sources

| Module | Purpose | Named results |
| --- | --- | ---: |
| [Draft-R572.Index](#draft-r572index) | R572 · One scale per vertex | 17 |

## Draft-R572.Index

[Open `papers/scales-2027-01-02/Draft-R572/Index.lean`](../papers/scales-2027-01-02/Draft-R572/Index.lean) · 133 lines · [Study](../papers/scales-2027-01-02/Draft-R572/README.md) · [Compiler report](../papers/scales-2027-01-02/Draft-R572/Index-log.txt)

| Declaration | Guide | Ledger |
| --- | --- | --- |
| [`ReggeIndex.edge_cancellation`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L14) | Cancel a nonzero factor in the relation at the two ends of an edge. | — |
| [`ReggeIndex.triangle_centres`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L17) | Add the three contributions of one triangle. | — |
| [`ReggeIndex.area_row`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L20) | Check the factor four in the area row. | — |
| [`ReggeIndex.zero_sum_local`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L23) | A finite sum of nonnegative terms vanishes only if each term vanishes. | — |
| [`ReggeIndex.psd_cross`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L29) | Nonnegativity in every real direction forces the linear term at a zero to vanish. | — |
| [`ReggeIndex.primitive_kernel`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L36) | Given the local quadratic signs and global cancellation, every cross term vanishes. | — |
| [`ReggeIndex.cofactor_sum`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L45) | Reduce an affine cofactor sum to twice the common weighted value. | — |
| [`ReggeIndex.flip_negative`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L51) | Check the sign of the added square under the stated cofactor signs. | — |
| [`ReggeIndex.new_coordinate`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L56) | Invert the replacement of one coordinate by an affine expression. | — |
| [`ReggeIndex.two_covers`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L59) | Recover the periodic and nontrivial counts from two cover identities. | — |
| [`ReggeIndex.saturation`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L66) | If the total reaches the sum of lower bounds, each individual bound is attained. | — |
| [`ReggeIndex.polynomial_bound`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L76) | Bound the reference polynomial using the two assumed square bounds. | — |
| [`ReggeIndex.polynomial_pos`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L87) | Deduce strict positivity when the first parameter is positive. | — |
| [`ReggeIndex.signed_support`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L92) | Combine two signed heights with a common weight. | — |
| [`ReggeIndex.eliminate_vertex`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L95) | Complete the square to eliminate one intermediate vertex. | — |
| [`ReggeIndex.weighted_null`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L101) | A zero energy with strictly positive weights forces each difference to vanish. | — |
| [`ReggeIndex.long_wave`](../papers/scales-2027-01-02/Draft-R572/Index.lean#L107) | A balanced weighted field minimizes energy against the stated correction. | — |
