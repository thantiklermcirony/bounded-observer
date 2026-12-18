# Proposed link echo extension

[Proof directory](README.md) · [Claim crosswalk](claims.md) · [Source folder](../proofs/echo/) · [Workflow](../.github/workflows/echo-proof.yml)

A separate Lean Std model. The workflow checks the file and audits all its named results. Physical use remains open.

[Model, assumptions and replay instructions](echo/README.md)

| Module | Purpose | Named results |
| --- | --- | ---: |
| [LinkEcho](#linkecho) | Endpoint overlaps and the number of active crossings | 12 |

## LinkEcho

[Open `proofs/echo/LinkEcho.lean`](../proofs/echo/LinkEcho.lean) · 177 lines

| Declaration | Guide | Ledger |
| --- | --- | --- |
| [`LinkEcho.scale`](../proofs/echo/LinkEcho.lean#L27) | A constant factor passes through a finite sum. | — |
| [`LinkEcho.dot_symm`](../proofs/echo/LinkEcho.lean#L36) | The coordinate dot product is symmetric. | — |
| [`LinkEcho.factor`](../proofs/echo/LinkEcho.lean#L47) | Factor a two-record overlap into its two coordinate sums. | — |
| [`LinkEcho.one_link`](../proofs/echo/LinkEcho.lean#L70) | Only an active link between different labels contributes the squared overlap. | — |
| [`LinkEcho.product_law`](../proofs/echo/LinkEcho.lean#L83) | The return is the squared overlap raised to the number of active crossings. | — |
| [`LinkEcho.ensemble`](../proofs/echo/LinkEcho.lean#L98) | Average the return over finitely many switch configurations with arbitrary weights. | — |
| [`LinkEcho.diff_power`](../proofs/echo/LinkEcho.lean#L109) | Extract the linear factor from the difference of a power and its value at one. | — |
| [`LinkEcho.geometric_one`](../proofs/echo/LinkEcho.lean#L122) | A geometric sum at one equals the number of terms. | — |
| [`LinkEcho.difference_at_one`](../proofs/echo/LinkEcho.lean#L130) | Factor the ensemble difference exactly at one. | — |
| [`LinkEcho.mean_at_one`](../proofs/echo/LinkEcho.lean#L140) | The coefficient at one is the weighted active crossing count. | — |
| [`LinkEcho.independent_law`](../proofs/echo/LinkEcho.lean#L151) | Solve the recurrence for independently activated crossings. | — |
| [`LinkEcho.six_four_difference`](../proofs/echo/LinkEcho.lean#L159) | Compare the returns from six and four possible crossings under common loading. | — |
