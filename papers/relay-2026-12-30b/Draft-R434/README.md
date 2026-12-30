# A finite observer can test a law without reading the time

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Local research draft**

[Interactive one-spin test](index.html) · [Overview](../Where-we-stand-R434.md) · [Previous timing test](../Draft-R433/README.md) · [Replay](../R434-replay.txt)

A detector can miss a turning spin completely if read at the wrong time. [Try the example](index.html). At the selected blind time the one-rate detector never fires despite the field. The detector using 32 internal rates fires with probability about 32.65% on that same model. This particular number does not describe every wrong law.

The central result is an inequality connecting an error signal in the **instrumented** experiment to an error in the **free** motion it aims to predict. The first design measures the opportunity to see an error. The second incorporates a finite set of rates and has a certified window over which no timestamp or separate clock reading is needed.

| Reading order | What is resolved | Reproduction |
|---|---|---|
| [1. Detector theorem](Gate.md) | Exact agreement and a prediction bound from a static comparison with a copy | [Matrix calculation](gate.py) · [Output](gate.txt) |
| [2. Blind times](Alias.md) | The optimal scalar constant and the correct fourth power, with a failure of the stronger claim | [Cases](alias.py) · [Output](alias.txt) |
| [3. Coupling cost](Cost.md) | Why a universal interaction preserving every matched pair of laws must reach both entire registers | [Commutants](cost.py) · [Output](cost.txt) |
| [4. Local alternative](Local.md) | A candidate-dependent test using only settings incident to one selected spin | [Calculation](gate.py) · [Output](gate.txt) |
| [5. Statistical decision](Count.md) | A stopping rule that counts informative trials, accepts uncertainty and permits inconclusive outcomes | [Event tables](count.py) · [Output](count.txt) |
| [6. Calibration failure](Calibration.md) | A small rate mismatch can cause a wrong decision at long waits. Finite perturbation budgets quantify the limit | [Checks](calibration.py) · [Output](calibration.txt) |
| [7. How many rates?](Menu.md) | Logarithmic order for the number of settings and an exact bound over 1,048,544 closed cells | [Integer verification](menu.py) · [Output](menu.txt) |
| [8. One static apparatus](Selector.md) | Put the rate, axis and sign inside a single excitation. Added fields and pair terms suffice for a pair proposal | [Matrix and plot checks](selector.py) · [Output](selector.txt) |

## What is formalized?

* [Finite.lean](Finite.lean) · [Report](Finite-log.txt). Ten statements cover the scalar spectral inequality, the failed constant, the exact algebraic identity and the finite weighted bound.
* [Count.lean](Count.lean) · [Report](Count-log.txt). Six statements check the conversion inequality, one-trial statistical bound, calibration margin and finite accounting steps.
* [Selector.lean](Selector.lean) · [Report](Selector-log.txt). Eight statements check weighted averaging, single-excitation selection and trial bounds given the conditional probability recurrences.

The matrix dynamics, preparation assumptions, reach of the instrument, readiness proof, risk argument and physical interpretation are written arguments. The individual formal statements have narrower hypotheses and conclusions. The results use synthetic calculations. No physical device was operated.

## What is still supplied?

The proof assumes identifiable finite quantum subsystems, static Hamiltonian dynamics and a normalized trace experiment with controlled additions. Unknown inspection time does not mean unrestricted control errors. The one-bit design needs the specified rate table, polarized correlations at launch and a finite interval for the readout. Trials require fresh preparations or genuine replicated systems. The example counts in Count and Selector use different instruments. Neither count is a measurement of experimental cost.

Run `python -B verify.py --numeric` with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` with the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Keep earlier studies and receipts alongside this directory. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
