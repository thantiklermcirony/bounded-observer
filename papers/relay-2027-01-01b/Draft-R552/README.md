# Can observers recover the subtraction rule from ordinary counts?

**Daniel John Murray · Bounded Observer R552 · 1 January 2027 · Local research edition**

[Representation theorem](Unsigned.md) · [Smaller set of reversal checks](Reference.md) · [How long an error can hide](Depth.md) · [What the detector scans show](Optical.md)

The reconstruction starts with measurements assigned to collections of closed paths. Earlier work asked observers to compare two equally long lists. One record table containing destructive interference allows a stronger deduction. Under the stated rules, scoring single lists of journeys without any signed multiplicities already suffices for one finite complex trace representation. Both the case with no such interference and the case with limited order can fail.

## Reading order and evidence

| Question | Argument | Verification |
|---|---|---|
| When do ordinary lists force the common trace model? | [Main theorem](Unsigned.md) | [Lean](Archive.lean) · [Targets](Questions.in) · [Axiom reports](Archive-log.txt) |
| Can most mixed-background assumptions be replaced? | [One calibrated reference and self comparisons](Reference.md) | [Code](anchor.py) · [Output](anchor.txt) |
| Can finite order always suffice? | [Four-slot gap for a delayed failure](Depth.md) | [Code](depth.py) · [Output](depth.txt) |
| How could a detector provide such comparisons? | [Binary references and masks](Masks.md) | [Code](masks.py) · [Output](masks.txt) |
| What do public two-slit records actually support? | [Calibration failure and sensitivity](Optical.md) | [Optional reanalysis](optical.py) · [Output](optical.txt) |
| Can an internal observer combine routes while leaving a notebook alone? | [Exact operation](Pool.md) · [Approximate operation](Fidelity.md) | [Exact calculation](pool.py) · [Output](pool.txt) · [Fidelity](fidelity.py) · [Output](fidelity.txt) |
| Can the number still be estimated? | [Cost and proposed 800-launch test](Sampling.md) | [Code](sampling.py) · [Output](sampling.txt) |

The main formal statement is **Inside552.unsigned_reconstruction**. It uses short reversal against arbitrary backgrounds, the cycle rule, access to all finite lists and a destructive comparison or a repeated comparison below the square of the single score. The shorter calibration route is a written extension. The subsequent studies distinguish scoring, physical preparation of a state and estimation from repeated readings. These tasks have different premises.

The [R546 source](Base.lean) and [R547 source](Relative.lean) are included with their [22](Base-log.txt) and [71](Relative-log.txt) axiom reports. R547's Archive is called Relative here. The 24 new named results include supporting lemmas. Read **half_fails** together with **half_quiet**, **quiet** and **half_short** for the counterexample.

## Reproduce
In a trusted extracted copy, use Python 3.11, NumPy 2.3.3 and enabled assertions. Use the [founding formal project at this revision](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal) with its pinned Lean 4.37.0-rc2 and Mathlib. Build InsideKernel.Law in that project first. The second command also requires leanexport, con-leche and con-ron on the pinned toolchain.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT --compare
~~~

[Verifier](verify.py) · [Source pins](InsideKernel.json) · [Comparison code](compare.py) · [File hashes](SHA256SUMS.txt)

The numerical option replays depth, masks, pool, fidelity and sampling. Run **python -B anchor.py** separately and compare with [anchor.txt](anchor.txt). The [optical reanalysis](Optical.md) additionally requires the three externally hosted CSVs. No network is used by the core replay.

Comparison targets are extracted from the solution. The negative control replaces the conjunction of short reversal and ordinary lists in the last reconstruction theorem by a disjunction. The target export uses temporary placeholders in its isolated questions. The actual Lean proofs use no placeholders. These checks concern proof and statement integrity. They do not independently validate the scientific interpretation.

This is AI-assisted research for review. The optical reanalysis uses pre-existing measurements by another group. The other calculations are mathematical, synthetic or prospective. No new physical trial is claimed.
