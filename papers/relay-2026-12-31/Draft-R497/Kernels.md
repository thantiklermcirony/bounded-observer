# Verification scope

**R497 · [Guide](README.md) · [Names](comparator.json) · [Questions](Questions.in) · [Comparison](compare.py) · [Replay](verify.py)**

Twelve selected statements compiled with warnings treated as errors. The axiom reports use propext, Classical.choice and Quot.sound. Both con-leche and con-ron accepted the twelve exported answers against the frozen questions. con-leche detected a changed coefficient of 40 in place of 41 in the commutator estimate. The question templates have no proofs and are separate from the solution modules.

| Module | Count | Checked steps |
|---|---:|---|
| [Cut](Cut.lean) · [Reports](Cut-log.txt) | 6 | Oblique decomposition estimate, accumulation of leakage, commutator arithmetic, exclusion at a large gap, absorption near zero and the final norm budget. |
| [Rate](Rate.lean) · [Reports](Rate-log.txt) | 6 | Scale budget identity, exponent cancellation, power bound, extrapolation of an array satisfying the norm recursion, finite weighted averaging and the total variation normalization. |

The choice of scales, channel representation, matrix estimates, construction of the norm array, character averaging and passage to arbitrary extensions are written proofs. Each Lean result starts at the hypotheses in its declaration. For example, the extrapolation theorem accepts the triangle bounds on a nonnegative array of norms as input and proves the growth bound for all row and sample counts. It does not construct a quantum channel.

The four checks include 1,024 abstract spectral lists, 72 exact rational complex interpolation tests using finite differences and a separate Newton calculation, and floating-point tests of 48 conserving isometries, 96 extensions and 96 ensembles. The spectral lists test the stopping rule in exponent coordinates. They need not be realizable as channel spectra. The floating calculations test intermediate identities at tolerance 1e-10. A separate offline browser check compared 1,200 display settings with the formulas at four widths. These checks establish neither a sharp power nor experimental confirmation. Independent mathematical review is outstanding.
