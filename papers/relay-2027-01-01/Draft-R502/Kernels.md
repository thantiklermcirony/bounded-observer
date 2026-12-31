# R502 formal scope

[Guide](README.md) · [Targets](Questions.in) · [Names](comparator.json) · [Comparison](compare.py) · [Verifier](verify.py)

- [Rings](Rings.lean) · [Six reports](Rings-log.txt). The noncommuting identity and evaluation under the two additive state maps, the zero implication for a positive sum, positivity of a quadratic coefficient, a scalar minimizer and addition of error margins.
- [Marks](Marks.lean) · [Five reports](Marks-log.txt). A two-term error bound, positivity and uniqueness of a common scalar, the four-expectation error budget and the short-interval inequality excluding a skipped period in reverse.

These are supporting statements. The order-statistic path representation, the full clock classification, the physical interpretation of the channel, the positive defect decomposition for Lindblad generators and the pointwise forecast argument are written proofs. There is no single formal theorem proving the experimental conclusions.

The eleven reports use only axioms drawn from propext, Classical.choice and Quot.sound. The target templates were extracted from the theorem statements. The export checks compare the answers against them using con-leche and con-ron. The negative control changes the allowed error coefficient from 13/3 to 12/3. The comparator constructs temporary unanswered questions separately from the proof modules. See the [receipt](../R502-replay.txt) for the actual run.
