# Replaying R153

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Reports](Pulse-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the numerical checks and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

[Pulse.lean](Pulse.lean) contains seven statements. Four chords, equal and unequal inputs, fractional linear response, strict gain and the numerical failure concern the algebra for finite comparisons. The last statement converts an assumed interval probability inequality to a ratio. It does not prove the underlying measure bound. The continuum theorem including its regularity argument, information bounds and classical and quantum constructions are written proofs.

* [Three-shot tests](service.py) and [replay](service.txt) use exact fractions and check conservation at the actual intermediate states.
* [Source checks](source.py) and [replay](source.txt) use rational and decimal arithmetic. The calculations cover sharp and spread-out preparations and the two-strength prediction.
* [Record checks](precision.py) and [replay](precision.txt) use rational arithmetic for the finite witness, interpolation and capacity constructions.
* The [browser demonstration](index.html) uses coordinates with transformed response x/(1+x), a quadratic response and the perturbed curve described in [the proof](Service.md). The replay checks each output against the forward or reverse equation, plus the preparation bounds over a grid and two preset buttons.

All examples in this study are synthetic. No laboratory data were used to establish a precision threshold for a real instrument.
