# When does a shared reading behave like a quantum score?

**Daniel John Murray · R555 · Local research edition**

[Read the argument](Draft-R555/Split.md) · [Inspect the limits](Draft-R555/Failures.md) · [Check the device](Draft-R555/Device.md) · [Lean proof](Draft-R555/Split.lean) · [Replay receipt](R555-replay.txt)

Imagine adding the same bundle of alternatives to both inputs of an instrument. One output depends only on the combined list. The other records what is left. Suppose the change in the second output always depends only on the added bundle. This rule, together with accounting for the input scores, forces every third mixed difference of the score to vanish.

That leaves a background, an additive response and a quadratic response. Pairing lists and measuring the excess isolates the last part. A nonnegative second output at all finite sizes then forces positivity even on signed differences. With the additional journey rules, repeat tests and idle scale specified in the paper, the resulting records have a common finite complex matrix representation. Those assumptions are part of the theorem. The result leaves the choice of physical dynamics open.

**Why stopping early matters.** One constructed device passes all 58,905 nonnegativity tests through 32 tokens and gives a negative result at 34. That example shows why a bank of finite tests cannot stand in for the unrestricted assumption. Another example shows that merely delaying a readout and respecting separate signal constraints cannot certify the proposed apparatus.

**Audit.** Lean recompiled 31 new results and 129 prerequisites. Two kernel checkers accepted all 31 target statements and detected a weakened premise in the control. The calculations reproduce on synthetic data. No physical device was tested. The decomposition has classical antecedents cited in the main paper. The work here lies in linking the detector conditions to the earlier record model and tracing the ways that inference can fail.
