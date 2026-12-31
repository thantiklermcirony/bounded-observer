# R482 · When the measuring apparatus moves too

**Daniel John Murray · Bounded Observer · 31 December 2026 · Research draft**

[In plain language](../Where-we-stand-R482.md) · [Main paper](Main.md) · [Change the missing output](Loss.html) · [Collection guide](../R452-R482.md) · [Replay record](../R482-replay.txt)

## Which result should I check?

| Question | Argument | Reproduction |
|---|---|---|
| Can both sets of paths move? | [Six moving arms](Moving.md) | [Exact cancellation and matrices](moving.py) · [Log](moving.txt) |
| What survives every frame change in this model? | [Five numbers](Five.md) | [Reduced tables](five.py) · [Log](five.txt) |
| What if one output is missing? | [Even dimensions](Limit.md) and [odd dimensions](Odd.md) | [Even](limit.py) · [Log](limit.txt) · [Odd](odd.py) · [Log](odd.txt) |
| How do we know the entire remaining channels agree? | [Six-arm channel decomposition and trial bounds](MovingCost.md) | [Checks](movingcost.py) · [Log](movingcost.txt) |
| How many paths must move together? | [Three references](Three.md) | [Integer certificate](certificate.py) · [Log](certificate.txt) · [Simulations](response.py) · [Log](response.txt) |
| How many visits are necessary with a shared reference? | [Four measurement sequences and lower bounds](Cost.md) | [Alternative contraction algorithm](cost.py) · [Log](cost.txt) |
| Could two references do the job? | [Fixed qubits](Fixed.md) and [higher dimensions](Static.md) | [Qubit tests](fixed.py) · [Log](fixed.txt) · [Exact fixed devices](static.py) · [Log](static.txt) |
| Could phase control replace the references? | [Partial exchange and retained signs](Phase.md) | [Pulse checks](phase.py) · [Log](phase.txt) |

## What Lean checks

| Source and axiom report | Statements | Scope |
|---|---:|---|
| [Wire](Wire.lean) · [Report](Wire-log.txt) | 9 | Word expansion multiplicities, joining the three idle lines, cancellation for arbitrary alternating diagram evaluations |
| [Fast](Fast.lean) · [Report](Fast-log.txt) | 7 | Four-word protocol cancellation and both normalizations given the measurement contractions |
| [Moving](Moving.lean) · [Report](Moving-log.txt) | 7 | Full-support permutations in the two moving-arm words, sign average and score conversion |
| [Bridge](Bridge.lean) · [Report](Bridge-log.txt) | 11 | Exchange contraction, cancellation of common frame changes, relative matrix trace from the actual R481 law import |
| [Five](Five.lean) · [Report](Five-log.txt) | 8 | Equality criterion for the reduced table, loss of one coordinate, qubit and fixed-case scalar identities |
| [Limit](Limit.lean) · [Report](Limit-log.txt) | 9 | Scalar bounds for the interval, even witness gap and normalization |
| [Parity](Parity.lean) · [Report](Parity-log.txt) | 7 | Selected odd-row inequalities, cubic margins and final conditional strip estimate |

The kernel checks the combinatorial cancellations without invoking a native decision oracle. Each witness index chooses one of 36 relabellings. A discarded term must have an odd stabilizer. The two remaining lists are equal after a radix sort that preserves permutations. This proves the signed sum for every evaluation with the specified change of sign. The signs arise on paper from alternating averages of slot labels. The correspondence to laboratory procedures, the commutant reduction, the full odd-row argument, the fixed-device certificates and the statistical lower bounds are not end-to-end Lean proofs.

## Replay

Keep the extracted directory structure. Use `python -B verify.py` here to check the [manifest](SHA256SUMS.txt), local links and saved reports. Add `--numeric` to replay all eleven computation logs. For the compiler run use `python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL` with the [prepared kernel](../Draft-R452/README.md) and its built InsideKernel.Law module.

The [verifier](verify.py) checks the pins and compiles [Cycle](../Draft-R481/Cycle.lean), [Return](../Draft-R481/Return.lean) and [Exchange](../Draft-R481/Exchange.lean) from the preceding study, then all seven R482 sources in dependency order. The reference environment uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, one BLAS thread, Lean 4.37.0-rc2 and pinned Mathlib. Exact transcript matching of seeded simulations assumes compatible numerical libraries. Allow memory for the kernel reductions.

All numerical data are synthetic or exact calculations. No experiments on hardware or independent external review are claimed.
