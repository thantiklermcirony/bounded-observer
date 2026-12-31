# What the proof programs checked

**R486 · Local verification record · 31 December 2026**

[Questions](Questions.in) · [Targets](comparator.json) · [Comparison script](compare.py) · [Ordinary replay](verify.py) · [Instructions](README.md)

All 20 R486 theorem statements have axiom reports. Four are the R485 supplement, now included in the cumulative archive for the first time. The other sixteen are new to this edition. Every solution uses at most propext, Classical.choice and Quot.sound. The compiler used warnings as errors.

| File | Count | Exact scope |
|---|---:|---|
| [Lift](Lift.lean) · [Log](Lift-log.txt) | 6 | Linearity in one slot of the published loop product, expansion in all slots and in both assignment lists, the fixed-order premise from the original law, the signed inequality for a projection in the span of paths and the contradiction at order three for weight 3/2. The complex algebra, representation and functional are supplied. |
| [Silent](Silent.lean) · [Log](Silent-log.txt) | 4 | Suffix detection, linear differences, the dimension inequality and propagation through all words given the two dimension premises and separation. The physical reduction is written in [Silent](Silent.md). |
| [Turn](Turn.lean) · [Log](Turn-log.txt) | 4 | Algebra of the equality case. The first two powers imply commutation with the block motion. The unitary combination gives a skew quarter turn under the specified normalization, centrality and cancellation conditions. The axis commutes with the remaining motion. One multiplication gives the rotation recurrence. |
| [Witness](Witness.lean) · [Log](Witness-log.txt) | 6 | Conditional probabilities at zero disagreement, saturation of a supplied strict supporting line, two coordinates on the unit sphere, a four-step algebraic bound given the angle estimate, and the two numerical factor identities for the statistical test. |

The [specification](Questions.in) was transcribed from these declarations. It is retrospective. It imports the earlier InsideKernel.Law and R485 Span modules as common background. It has its own fixed-order positivity definition. The four new solution modules do not import the questions. The script puts proof placeholders only into temporary question modules, exports the declarations with their dependencies, and compares the questions against the solutions in verified mode.

* **con-leche** accepted all 20 statements.
* **con-ron** accepted all 20 statements.
* **Changed premise.** Replacing the forbidden weight 3/2 by 4/2 only in the question caused con-leche to reject the type of Lift486.three. The changed proposition really can fail. An ordinary two-dimensional trace has an identity projection of weight two and satisfies the full exchange law.

The comparison follows the principle of [separating questions from solutions](../Draft-R483/Langlands.md). Both programs ran on the same local installation. No external certification is implied. The geometry of the clock proof, the physical readings and representations, the return experiment, the general path inequality, the statistical guarantees, the energy and rank theorems and the full R411 cutoff remain wholly or partly written mathematics. The evidence includes model calculations and a statistical design. None of these are laboratory records.
