# What must a device keep to give a record back?

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · AI-assisted research draft**

[Overview](../Where-we-stand-R406.md) · [R405](../Draft-R405/README.md) · [Verification](../R406-replay.txt) · [Prior work](Context.md)

A device sends out a perfectly entangled pair. Can we use it again? The answer depends on three things a local reading of that pair misses. How many independent inputs must the device retain? Did its register already know something about the incoming stream? Which partners did the observer keep? This study gives conditional answers and experiments that could contradict them.

## 1. Count the supply

| Read | What it establishes in the stated model |
| --- | --- |
| [Return](Return.md) and [Parity](Parity.md) | With four internal states and the same closed unitary at each call, singlet probability 0.999 forces a joint delayed return probability of at least 0.9459 after a common correction. A coarser test needs no rotation fit. A larger device can fail it. |
| [Supply](Supply.md) | On independent mixed inputs with the same four-state limit, the entire later output string alone stays within trace distance 0.001 of complete disorder. Correlations with retained references can still carry the answer. |
| [Energy](Energy.md) | An independently prepared Gibbs register with energy conservation cannot exceed one half. With stationary preparation in dimension four a score above three quarters forces the energy multiplicities 1, 2, 1 at a specified gap. |
| [Capacity](Capacity.md) | Necessary and sufficient energy counts for a designed, repeated conserving gate. Every additional perfect pair multiplies the independent storage requirement by four. The occupied initial support counts at every energy. |
| [Loans](Loans.md) | Correlate the register with the tape before use and it can appear unchanged after consuming that correlation. With suitable spectra a dimension of two per pair suffices in a less restricted model. |
| [Contact](Contact.md) | Two pairs in dimension four cannot be perfect if each incoming qubit must meet the same gate while conserving energy. This holds even with input correlations and no demand to return the final register. |

## 2. Find the lost phase

| Read | What changes |
| --- | --- |
| [Marker](Marker.md) | A two-state gate locally forgets after two independent mixed calls. Only partners kept from even-numbered later contacts help recover the signal in this construction. |
| [One](One.md) and [Screen](Screen.md) | One stationary qubit has a ceiling independent of tape length. With unrestricted preparation a qubit can equal three separate partners, yet misses four for sufficiently cold carriers. |
| [Coefficient](Coefficient.md) | Exact leading low-temperature optima at any fixed memory dimension, including a prescribed energy spectrum. |
| [Words](Words.md) and [Small](Small.md) | Four coherent comparisons of three calls constrain future interventions. Stationarity turns zero failure into identification up to spectator dynamics on the occupied sector. A delayed flip defeats extrapolation without the premise. |

## 3. Reproduce the evidence

Use Python 3.11.9 and NumPy 2.3.3. Run `python -B verify.py --numeric` in this directory with assertions enabled. Add `--lean PATH` for a local checkout of the pinned formal project with Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. [The verifier](verify.py) checks the manifest, named declarations, permitted axioms and local links. It runs the numerical files with one BLAS thread and compares their reports. Last digits may depend on the numerical library. In [the word test](words.txt) both residuals at zero noise are below 5e-15 and treated as floating-point roundoff. The ideal analytic residuals are zero.

[Recovery](Recovery.lean) checks six scalar steps. [Words](Words.lean) checks six algebraic deductions including the hidden sign relations, generator exchange and parity recurrence. See [report one](Recovery-log.txt) and [report two](Words-log.txt). These formal checks cover parts of the proofs. The operator claims and physical interpretations require review of the manuscripts. The calculations are synthetic. No physical measurements or independent peer review are claimed.
