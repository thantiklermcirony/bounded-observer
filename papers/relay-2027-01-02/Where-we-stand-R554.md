# Can two observers tell when their records stop fitting together?

**Daniel John Murray · R554 · Local research edition · 1 January 2027**

[Read the calculation](Draft-R554/Markers.md) · [Check the proof](Draft-R554/Markers.lean) · [Counterexample](Draft-R554/Audit.md) · [Verification receipt](R554-replay.txt)

Imagine Alice and Bob record yes or no about each passing signal. They keep their separate totals. Those totals cannot distinguish perfect agreement from perfect disagreement. But if they add one counter that goes up when their answers differ on the same rejected trial, they can reconstruct all four kinds of rejected pairs.

That distinction makes a measurable difference. For the route calibrations in the paper, each observer taken alone permits rejection as low as 8.603%. The two protected records together require at least **12.5%** if the specified contrasts hold. Each extra unit of the sum of the two route-conditioned yes/yes probabilities increases that floor by one third of a unit.

**A deliberately hostile test.** A model can conserve all the output and obey the separate quadratic rules exactly at every setting, yet give 9.375% rejection. It changes how it assigns paired results as the inputs change. Checking the two separate records will miss it. The extra disagreement statistic makes that assumption testable. It has to be formed before the pairing is lost.

**What was checked.** Both proof checkers accepted 16 Lean targets and detected a deliberate change from 1/8 to 1/7. Two synthetic tables passed 40,401 input checks each. A general solver matched 2,274 small comparisons, sometimes after refining the grid. The general solver uses established results on combining classical observations. No physical experiment or external review has occurred.

**What is open.** A real apparatus would need a common exposure scale, protected records, accounted losses and an independent check of the two response contrasts. A disagreement would challenge this bundle of assumptions. A pass would give evidence only for the settings tested. The next task is to determine what physical implementation, if any, supplies the required contrasts without assuming them.

[Published programme through R553](https://github.com/thantiklermcirony/bounded-observer) · [Five software studies](https://github.com/thantiklermcirony/bounded-observer/tree/main/branches/computing/five-tests)
