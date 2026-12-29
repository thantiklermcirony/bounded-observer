# Can a memory reveal an arrow of time?

**Bounded Observer · R377 · Local research draft · 29 December 2026**

[Read the ten-page paper](Arrow.pdf) · [Try the two-sign test](Design.md) · [Find the limits of the claim](Path.md) · [Check the files](SHA256SUMS.txt)

One bit of retained history can distinguish a noisy four-site device from an entire class of reversible mechanisms. Its observed record looks equally probable forwards and backwards at every length. The proof needs a physical restriction on what reverses. Relax it and a second device reproduces every observation reversibly.

## Which conclusion follows from which assumption?

| Question | Where to start | Scope |
|---|---|---|
| Can an earlier observation improve a prediction? | [Prediction](Predict.md) | A stationary finite quantum apparatus with separate balance. The excess repeat probability bounds all mean quadratic gains. |
| Can one uninterrupted record test balance? | [Classical proof](Classical.md) and [quantum proof](Stream.md) | Stationary typical event, causal scoring and explicit channel assumptions. No independent restarts. The general quantum constant depends on the device. |
| How much hidden irreversibility does the mean score require? | [Mean bound](Thermo.md) | Stationary classical Markov jumps with even states and known reverse channels. No separate balance required. |
| Can the actual hidden path be bounded from one record? | [Path proof](Path.md) and [failure of the visible substitute](Checks.md) | A probability guarantee for the log ratio of the resolved path, allowing irreversible unmarked motion. |
| How do we put the theorem at risk? | [Test design and calculator](Design.md) | One fixed forecast policy. Error estimates apply to a defined model comparison. No physical test has been performed. |
| What does a useful memory cost? | [Work on a memory cycle](Work.md) | Sharp limits in a different two-state example with external thermal controls. The controller and clock remain unpriced. |

## Computational record

| Source | Output | Content |
|---|---|---|
| [predict.py](predict.py) | [Report](predict.txt) | Exact examples and 300 complex quantum cases |
| [classical.py](classical.py) | [Report](classical.txt) | 300 classical models, four exact finite distributions and failure cases |
| [stream.py](stream.py) | [Report](stream.txt) | 1,920 weighted matrix updates across 160 devices including singular and unmixed sectors |
| [thermo.py](thermo.py) | [Report](thermo.txt) | 180 rational systems with three forecasts each and examples with odd variables |
| [path.py](path.py) | [Report](path.txt) | Exact product comparisons in six examples including missing reverse channels |
| [score.py](score.py) | [Report](score.txt) | Binary record calculator and a synthetic control |
| [power.py](power.py) | [Report](power.txt) | Integer upper bounds on detection errors |
| [split.py](split.py) | [Report](split.txt) | 180 reference devices, 2,880 four-mark probabilities and an independent power calculation |
| [workprice.py](workprice.py) | [Report](workprice.txt) | Encoder costs, equality cases and controlled thermal limits |

## Formal scope and replay

[Gain.lean](Gain.lean) checks seven finite prediction statements ([dependencies](Gain-log.txt)). [Tail.lean](Tail.lean) checks eleven statements connecting the scalar recurrence to its tail estimate ([dependencies](Tail-log.txt)). [Arrow.lean](Arrow.lean) checks four statements on path weights and finite sums ([dependencies](Arrow-log.txt)). The stochastic, thermodynamic and operator arguments remain written proofs for review.

Run these commands from the extracted directory with Python assertions enabled. The verifier checks digests, local links, declarations and axiom reports before replay.

- `python -B verify.py` checks five standard-library reports.
- `python -B verify.py --numeric` checks all nine. Tested with Python 3.11.9, NumPy 2.3.3 and one BLAS thread.
- Add `--lean PATH` to recompile in the programme's prepared Lake environment. The verifier checks kernel digests and pinned dependencies. The files import only Mathlib, so they can also be compiled individually with `lake env lean -j3 -DwarningAsError=true` followed by an absolute source path. Lean 4.37.0-rc2 and Mathlib `6ab08a033f29692d52a38863426c26b85ddbd89e` were used.
- Copy [Arrow.tex](Arrow.tex) and [draw.py](draw.py) into a separate build directory. Use `python draw.py` with ReportLab, then run `pdflatex Arrow.tex` twice. The typeset paper summarizes the main result. The linked mathematical notes are part of the review record.

The programme seeks a single physical account of observers, their instruments and the laws they can recover. This result uses a specified stochastic or quantum model. It does not derive that model from bounded observation or select our universe. The work is AI-assisted, local and awaiting external review.
