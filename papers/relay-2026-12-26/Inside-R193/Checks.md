# Reproduce R193

[Guide](README.md) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt) · [Interactive comparison](index.html)

Extract the archive and run from Inside-R193 with Python 3.12 and assertions enabled. Portable mode checks the inventory, local document links and saved Lean dependency statements. The default additionally uses NumPy to rerun the eight calculations and compare their printed outputs. Last floating-point digits can be library dependent.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the last two options together for both checks. The page runs offline. The browser check uses Playwright for Python with a Chromium-family executable. It compares 189 control settings at each of four widths against direct three-dimensional complex matrix products.

## Lean

Use the [original formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal), pinned Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The archive contains the new files. Build the earlier dependency from the pinned project, then use its environment.

~~~text
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R193/verify.py --lean
~~~

Absolute dependency paths in LEAN_PATH work as well. The verifier builds the new files in dependency order in a temporary directory. Warnings are treated as errors. Every one of the 56 named statements has a saved dependency report permitting only propext, Classical.choice and Quot.sound. These include intermediate lemmas.

| File and report | Scope |
|---|---|
| [FromEcho](FromEcho.lean) · [3](FromEcho-log.txt) | Original law to equality at a dark comparison, calibrated diagonal order test and combined conditional theorem |
| [OneRecord](OneRecord.lean) · [4](OneRecord-log.txt) | Same joint transition table across all readings, linear changes of differences, connected support to shared coefficients |
| [Delay](Delay.lean) · [17](Delay-log.txt) | Unitary weights, mean and cost, supported balance, path propagation of weights, phase ambiguity |
| [Energy](Energy.lean) · [7](Energy-log.txt) | Even and odd readings, two-sector rank and exact agreement of Gram entries |
| [Transfer](Transfer.lean) · [21](Transfer-log.txt) | Short spanning list, extension to full map agreement, proportional invariant forms and depth-three counterexample |
| [Contact](Contact.lean) · [4](Contact-log.txt) | Scalar inversion, repeated motion and the numerical implication of the gap inequality |

The analytical arguments still supply the physical calibration, correspondence of the preparations, threshold kinematics, isometry from equal Gram matrices, finite-error estimates, scalar realization proof and the proposed detector dynamics. The main formal theorem is quantified over any comparison satisfying its stated inputs. It does not guarantee a physical realization. The [free sector input](README.md#free-sector-input) is summarized separately.

## Computations

| Script | Results | Kind of evidence |
|---|---|---|
| [delay.py](delay.py) | [Return](delay.txt) | Three registers, 480 synthetic tables and failed tests |
| [energy.py](energy.py) | [Energy](energy.txt) | 240 synthetic multisector tables, angle sensitivity and weak connections |
| [rest.py](rest.py) | [Contact](rest.txt) | 300 synthetic form reconstructions and a five-setting imitation |
| [threshold.py](threshold.py) | [Finite gaps](threshold.txt) | Error estimates, threshold inequalities and 400 synthetic panels |
| [apparatus.py](apparatus.py) | [Local collision](apparatus.txt) | Rational bounds, recoil quadrature and alternative frame rules |
| [transfer.py](transfer.py) | [Spanning](transfer.txt) | 800 synthetic transfers and 160 invariant spaces |
| [unidentified.py](unidentified.py) | [Realization](unidentified.txt) | Matrix recovery and hidden dimensions |
| [data.py](data.py) | [Published comparison](data.txt) | Pinned summary quantities from GRAAL followed by hypothetical designs |

Only the final script uses experimental summary values. No new laboratory measurement or fit to raw data is reported. Sources and the unresolved conversion difference are in [Data.md](Data.md).
