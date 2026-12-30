# When does a direction become measurable?

**Daniel John Murray · The Bounded Observer · R414 · 30 December 2026 · Local draft for review**

[Programme overview](../Where-we-stand-R414.md) · [Earlier two-clock example](../Draft-R413/index.html) · [Replay](../R414-replay.txt)

An observer is handed one of two signals, equally likely. Their ordinary real readings agree. A reference object travels with the observer. Can it supply enough information to tell which signal was sent?

We require the entire measurement to be real in a stated basis and preserve total energy. These restrictions keep a hidden phase rotation or a directed external timing operation out of the detector. We supply a Hamiltonian and allow arbitrary effects within those restrictions. Those are substantive assumptions.

| Question | Answer in this model | Where to check |
|---|---|---|
| How much can the reference reveal? | Only its difference from its conjugate within equal-energy sectors contributes. | [Readout theorem](Direction.md) |
| Can identical copies ever help? | On a grid of width M ≥ 2, a signal occurs by M copies for pure states or 2M−1 for mixed states, or never. Both cutoffs are attained. | [Proof](Direction.md) · [Exact search](balance.py) · [Output](balance.txt) |
| Is the first signal useful? | For equal amplitudes with phases 0, 0, π/2 and energies 0, 1, M the first signal occurs at M. A fixed positive contrast below one takes order M². | [Three levels](Three.md) · [Code](triples.py) · [Output](triples.txt) |
| What changes with separately prepared clocks? | Four equal-gap clocks with equal populations and chosen relative phases yield a perfect, reusable reference on seven runs out of eight. The relative phases cost a preparation resource. | [Construction and limits](Separate.md) · [Code](separate.py) · [Output](separate.txt) |

**Formal scope.** Five statements in [Levels.lean](Levels.lean) check the first possible count collision and witness, the absence of an earlier collision, a sector overlap estimate and a sufficient half-contrast arithmetic step. [Compiler report](Levels-log.txt). The full measurement theorem, general stopping rules, asymptotics and preparation claims are written mathematics. No clock or human subject was tested.

## Replay

Run `python -B verify.py --numeric` with Python 3.11 and NumPy 2.3.3. Add `--lean PATH_TO_PREPARED_FORMAL` to recompile in the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep [R413](../Draft-R413/README.md), the overview and the replay receipt in their relative locations. See [verifier](verify.py) and [digests](SHA256SUMS.txt).
