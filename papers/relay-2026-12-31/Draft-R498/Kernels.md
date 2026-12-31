# Verification scope

**R498 · [Guide](README.md) · [Names](comparator.json) · [Questions](Questions.in) · [Comparison](compare.py) · [Replay](verify.py)**

Twelve statements compiled in Lean with warnings treated as errors. Their reports list at most propext, Classical.choice and Quot.sound. Both con-leche and con-ron accepted all twelve answers against the exported question types. con-leche detected the altered denominator 2M + 6 in place of 2M + 4. Question templates are separate from the proof files.

| Module | Count | Checked steps |
|---|---:|---|
| [Drift](Drift.lean) · [Reports](Drift-log.txt) | 4 | Tracking a nonexpansive iteration against a trial vector, telescoping the increments, bounding the endpoint displacement and converting a scaled estimate. |
| [Buffer](Buffer.lean) · [Reports](Buffer-log.txt) | 8 | Counting additions and removals, selecting allowed energy labels for both parities, sector balance, row contrast and TV arithmetic, and the final inequality given the exponent constraint. |

The graph existence proof, energy-preserving implementation, channel expansion, invertibility argument, construction of the mixed state and deductions about rates are written mathematics. Lean checks components under the hypotheses stated in their declarations. It does not verify the entire counterexample.

The graph enumeration is an exact discrete test on three specified graphs. It uses 1, 32 and 3,081 anchored unions respectively. The local matrix checks use complex synthetic states and all three vote multiplicity patterns. The small example uses explicit matrix operations at six interaction strengths. The ladder test covers 128 lengths including the single-rung boundary case. Floating checks have tolerances in the scripts. The interactive formulas were evaluated at 161 slider values in a mock document and compared at the default value to the matrix calculation. No measurement, external review or priority assessment is implied.
