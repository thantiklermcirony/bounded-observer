# Can an observer supply the reference from inside?

**Daniel John Murray · Bounded Observer · R546 · Local research draft · 1 January 2027**

The original law requires nonnegative returns for every finite exchange test. Restrict the tests to differences whose coefficients add to zero. The same finite matrix representation still follows. The proof constructs its own reference using at most two additional travellers. The nontrivial step is to handle a world in which all the proposed markers fail to distinguish anything.

[Main paper](Relative.md) · [Lean proof](Archive.lean) · [Axiom reports](Archive-log.txt) · [Target statements](Questions.in)

This is a reformulation of a mathematical premise. Journeys, reversal, the complex return rule, how loops combine and the availability of all relative tests still enter. The main theorem does not select an actual world or give an experiment that forces these assumptions. The finite-order observation and four-phase reduction in the paper are written corollaries.

## Two separate consequences of keeping different records

* [How much does averaging lose?](Checkpoint.md) gives a sharp two-sided result for every timing schedule in the [R545 comparison experiment](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/relay-2027-01-01/Draft-R545/Validation.md). It explains why a high average can also imply a lower bound. [Calculation](checkpoint.py) · [Results](checkpoint.txt)
* [Can two readers describe the same device?](Glue.md) constructs local reports that agree where they overlap and still cannot come from a single device. [Calculation](glue.py) · [Results](glue.txt)

These notes assume extra operations. Their existence and calibration do not follow from the representation theorem. The two supporting notes are written mathematical arguments with generated examples. No new laboratory data are included.

## Reproduce

In a trusted extracted copy, use Python 3.11, NumPy 2.3.3 and enabled assertions. Use the [founding formal project at this revision](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal) with its pinned Lean 4.37.0-rc2 and Mathlib. Build InsideKernel.Law in that project first. The second command also requires leanexport, con-leche and con-ron on the pinned toolchain.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT --compare
~~~

[Verifier](verify.py) · [Source pins](InsideKernel.json) · [Comparison code](compare.py) · [File hashes](SHA256SUMS.txt)

The comparison questions are extracted from the solution. Temporary placeholders occur only in the isolated target export. The control changes the final trace identity by adding one. Kernel comparison checks that the formal statements match, independently of whether those are the right scientific premises. Independent human review remains open.
