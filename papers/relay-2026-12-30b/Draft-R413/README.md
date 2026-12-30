# Can a finite observer tell when a record is enough?

**Daniel John Murray · The Bounded Observer · R413 · 30 December 2026 · Local research edition for review**

[Try two clocks](index.html) · [The main proof](Extension.md) · [Programme overview](../Where-we-stand-R413.md) · [Replay receipt](../R413-replay.txt)

Two clocks give identical readings for as long as you care to wait. Compare two independent copies coherently and, at a quarter turn, one clock now gives −1 and the other gives 0. Both fit finite quantum theory. Changing what the observer can measure changes what the observer can establish.

R412 asked when a short record distinguishes a proposed model from every ordinary positive competitor. **R413 constructs the continuation from the table itself**, or rules out a continuation of the required kind. A separate part asks what finite precision costs.

## Reading order

| Question | Result under the stated premises | Evidence |
|---|---|---|
| [1. Which part of a complex reading is missing?](Orientation.md) | Real parts alone can hide different clocks forever. Joint product readings recover the missing part up to one global sign. The worst-case error constant is sharp. | [Lean](Orientation.lean) · [Tests](orientation.txt) |
| [2. Does any consistent continuation exist?](Extension.md) | For a finite alphabet with reversal, an exact exchange matrix of sufficient depth forces a unique positive continuation. A two-traveller matrix and two algebra checks decide the full law at integer total. | [Written proof](Extension.md) · [Examples](table.txt) |
| [3. How deep?](Length.md) | A sufficient slot depth grows at most as the total to the power 3/2. Depth two is sharp for two travellers at total two. Some shallower matrices pass yet allow a negative squared norm. | [Exact examples](length413.txt) |
| [4. When can we skip the algebra checks?](Saturation.md) | With the exact pair premise and integer total N, ordinary rank above (N−1)² suffices. The boundary is sharp for N ≥ 3. | [Lean steps](Closure.lean) · [Tests](saturation.txt) |
| [5. How far ahead can we predict?](Forecast.md) | For contractions, errors in forward and backward approximations multiply. Resolving every direction changes the guaranteed time scale. | [Lean](Transport.lean) · [Tests](forecast.txt) |
| [6. Which physical resources are being assumed?](Access.md) | Bounded raw returns imply contraction under ordinary positivity. There are exact finite tests for the attainable range and a memory cost for reversible implementation. | [Calculations](access.txt) |
| [7. How many trials and clock states?](Timing.md) | Repeated controlled phase tests give an exact worst case for a remote tick and a near-optimal way to cover every integer tick to that point. | [Calculations](timing.txt) |
| [8. Where does this sit in the literature?](Context.md) | Flat extension, matrix generation, noisy reconstruction and the difference between spanning a model and resolving its weakest direction. | Written comparison |

**Limits.** The general extension, classification and resource proofs are written mathematics awaiting independent review. Eleven Lean statements cover specific steps, including the sharp sign estimate. [Closure](Closure-log.txt), [Orientation](Orientation-log.txt) and [Transport](Transport-log.txt) list the axioms. The seven calculation transcripts use synthetic examples. No physical measurements have been made here. Finite additive errors cannot certify all exact premises. The full exchange law means the mathematical law of the [original reconstruction](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17). Which operations, energies and observers our universe supplies remains a further question.

## Replay

Run `python -B verify.py --numeric` from this directory with Python 3.11 and NumPy 2.3.3. Add `--lean PATH_TO_PREPARED_FORMAL` for a fresh compilation using the built [One Law project](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep this directory beside [R412](../Draft-R412/README.md) and the two R413 overview and replay files. The checker verifies the [hashes](SHA256SUMS.txt), links, reports and calculation transcripts. Floating-point checks are regression examples.

[Verification code](verify.py) · [Clock experiment](index.html)
