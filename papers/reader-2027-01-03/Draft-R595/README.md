# R595 · When the reader gravitates

**Bounded Observer research programme · 2 January 2027 UTC · Local mathematical review**

[Overview](../Where-we-stand-R595.md) · [Interactive readings](../R595-reader.html) · [Strict replay](../R595-replay.txt) · [Previous edition](../Draft-R594/README.md)

**Main result.** In one specified model an expanding material with quantum internal states writes a persistent six-way record. Its own energy and pressure enter the same Einstein evolution that produces the signal. The experiment starts from the six twisted gas preparations of [R594](../Draft-R594/Signal.md). It replaces the assumed clock latch with a local action. It assumes the expectation of the material stress sources a classical metric. It cannot by itself justify this coupling.

The [energy calculation](Spectrum.md) bounds the least half range of generator coefficients in this family to 1.14 parts per million. The [pressure inequality](Pressure.md) explains why a density-driven reader with exactly sharp pressure throughout cannot obtain this type of frozen record. The [leakage test](Leak.md) then asks how much of the level information can escape to a surrounding system.

## Follow a single result

| Question | Proof or derivation | Reproduction |
|---|---|---|
| How can the observer affect the expansion it is measuring? | [The material action](Material.md) | [Interval evolution](fluid.txt) · [Independent coordinates](readout.txt) |
| How much spectral range is needed? | [Bounds and design](Spectrum.md) | [31 levels](spectrum.txt) · [44 levels including blank](blank.txt) |
| Can the quantum record be decoded? | [Fixed measurement](Spectrum.md#4-the-nominal-apparatus-and-its-tolerances) | [Local Aer test](receiver.txt) |
| What price is paid in stress uncertainty? | [Pressure and interference](Pressure.md) | [Supporting algebra](Spectral.lean) |
| Can the geometry learn the reader’s energy level without destroying its answer? | [A bound and counterexample](Leak.md) | [Recovery tests](leak.txt) |

## Three other experiments

| Alternative | What it answers | Boundary |
|---|---|---|
| [Reaction products](Capture.md) · [paired controls](Coordinate.md) | A conversion powered by opposing beams changes pressure and leaves stationary matter. [Bounds](capture.txt), [coordinates](coord.txt), [finite count](count.txt) | Selected reaction laws and spatial averaging. The matched-channel ratio is a separate continuum result. |
| [Early pressure measurement](Reach.md) | The [local spectrum](reach.txt) separates 12 cases including the six without any light | A pressure sensor with the specified response is assumed. |
| [Timed autonomous switch](Clock.md) | [Timing and energy](clock.txt) for a finite quantum receiver that must stay blank and then hold a label | Different Hamiltonian. The moving port has recoil. Its coupling into the cosmological beam and geometry remains open. |

These are alternative preparations or conditional bounds. Their advantages cannot simply be combined. The material reader uses the radiation background without labels. The no-light bound belongs to the separate pressure experiment.

## Verification

Keep the adjacent Draft-R594 folder with the original interval routine. Use Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and assertions enabled. The controlled phase simulation uses a second interpreter specified by QISKIT_PYTHON with Qiskit 2.6.3, Aer 0.18.4 and NumPy 2.4.6. The Lean checks require the matching Mathlib environment under Lean 4.37.0-rc2.

    python -B verify.py
    python -B verify.py --strict --lean --qiskit

The basic run checks the manifest, a pinned R594 dependency and the 18 intervals used by Lean, and executes ten scripts. The second runs all eleven, compares transcripts exactly, then checks the Lean reports. Allow several minutes. Run the verifier by absolute path from a configured Mathlib environment as needed. No hardware or external provider is used. Machine-dependent rounding may change the printed last digits of the floating-point checks.

| Lean file | Statements | Scope |
|---|---:|---|
| [Matter](Matter.lean) | 11 | Material energy, pressure, causal sound-speed inequalities, kinetic work and conversion |
| [Spectral](Spectral.lean) | 6 | Finite cosine separation, positivity margin, frequency bracket, error and pressure algebra |
| [Intervals](Intervals.lean) | 8 | Endpoint comparisons, unique decoding, dephased guessing and variance inequality |

The 25 statements are supporting lemmas. The numerical enclosures, cosine bounds, variational argument, Hilbert-space estimates and coupled evolution are outside the kernel proof. The computations use mathematical models. There is no physical or external validation of the proposed material.

## The remaining problem

Can one joint dynamics give the pressure response and preserve the needed interference, for coherent sources as well as six classical inputs? A model must account for the record of the stress **during** the write. Comparing the stress means or matching only the final arrival times cannot settle this. [R594’s coherent-source test](../Draft-R594/Alternatives.md) and [the environment bounds](Leak.md) distinguish the two requirements.
