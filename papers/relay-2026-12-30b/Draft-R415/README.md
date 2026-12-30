# Can one finite machine make, read and keep its own evidence?

**Daniel John Murray · The Bounded Observer · R415 · 30 December 2026 · Research edition for review**

[Project overview](../Where-we-stand-R415.md) · [Earlier detector](../Draft-R414/README.md) · [Replay receipt](../R415-replay.txt)

Yes, for a specified phase comparison, if the machine is supplied with an initial condition, a source of relative orientation and a rule for reading its clock. The device can undo both copies of its record. Asking when an answer remains available, what its presence proves about the past and which dynamics could produce it leads to three different tests.

**Start with [the two-way record test](Record.md).** Suppose a lamp predicts a prior launch almost as well as a launch predicts a later lamp. Demand at least 74.9% in both directions at one tick and again at two. With equal stationary event probabilities and the specified pair measurements, the transition probability at three ticks must be at most 1.2%. All four input probabilities must be established. A high average alone cannot do this. No intermediate reading is inserted. [Compare the published data](Evidence.md).

| Question | Result and scope | Check |
|---|---|---|
| Which parts of the dynamics follow from the record? | At the optimum over $m$ consecutive delays, the record couples only a prescribed set of phase differences. The distinction returns at the next tick. | [Record](Record.md) · [simulation](record.txt) |
| What have laboratories already measured? | Two published tables clear an average criterion. Their weakest central pair estimates miss the stronger criterion. A proposed extra delay separates predictions under further assumptions. | [Evidence and links to original tables](Evidence.md) · [recalculation](evidence.txt) |
| Can one fixed generator carry the whole process? | A real symmetric Hamiltonian conserves the bare energy, prepares a correlated source, encodes the label on the path, reads and copies. Inspection need not commute with the full generator. | [Construction](Apparatus.md) · [simulation](apparatus.txt) |
| What if we visit at an unknown time? | With $r$ accessible ready positions, the long-run mean cannot exceed $r/(r+1)$. At fixed ready rank, time times bandwidth must grow at least inversely with the deficit for a delayed start. | [Proof](Visit.md) · [simulation](visit.txt) |
| Is the source independent? | A particular real simulation of the two-reference table needs at least 0.3061 bits to four decimal places. Swapping references can distinguish two ways of repeating it. | [Source](Source.md) · [matrices](source.txt) |
| Did the timing rule supply a direction? | For real fixed generators with a fresh real apparatus, the best unrestricted contrast is the total variation between the signed visit law and its reflection. | [Context and precedents](Context.md) |
| Is a reused reference independent evidence? | In one protocol every sign is correct or every sign is reversed. Independent and correlated errors have distinct limits. | [Reuse](Reuse.md) · [checks](reuse.txt) |
| Does a small mismatch in energy matter? | For a specified family of irrational detunings the exact invariant detector stays at chance. For a common unknown finite wait the copy cost can grow quadratically with the window length. | [Detuning](Detuning.md) · [checks](detuning.txt) |

## What Lean checks

| Source | Checked part | Compiler |
|---|---|---|
| [Clock](Clock.lean) | Gate transport, matrix powers, stationary history and conditional averaging | [4 reports](Clock-log.txt) |
| [Visit](Visit.lean) | The scalar remainder and finite rank inequality with supplied numerical hypotheses | [3 reports](Visit-log.txt) |
| [Record](Record.lean) | Finite spectral and probability inequalities under the stated hypotheses | [4 reports](Record-log.txt) |
| [Return](Return.lean) | Geometric sum and first return bound under the spectral deficit hypotheses | [4 reports](Return-log.txt) |

The Hilbert-space derivations, asymptotic constructions, experimental interpretation and full statements of the papers remain written arguments. The published observations belong to the cited teams. All other data here are calculations or simulations. No new experimental measurement or claim of priority is made.

## Replay

In this folder run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` to recompile the four sources with warnings as errors in the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep R413, R414, the overview and receipt in their relative locations. See the [verifier](verify.py) and [checksums](SHA256SUMS.txt).
