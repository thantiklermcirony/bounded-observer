# Reproducing R207

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all nine calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R207/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.

## What is formalized

| Lean file | Statements | Scope |
|---|---:|---|
| [Counts](Counts.lean) · [report](Counts-log.txt) | 7 | Recovering the complex interference term, reference error, flag weights and bit error bounds |
| [Bridge](Bridge.lean) · [report](Bridge-log.txt) | 3 | From a pair of approximable trials to the half-norm separation inequality |
| [Geometry](Geometry.lean) · [report](Geometry-log.txt) | 28 | Derivatives, rank and compact estimates, half-line bounds, shell radii and spacelike margins |
| [Room](Room.lean) · [report](Room-log.txt) | 6 | Energy-gap arithmetic, scalar counter bounds, conditional vacuum selection and the two-state action |
| [Readout](Readout.lean) · [report](Readout-log.txt) | 28 | Angular interference, error propagation, overlap estimates, finite resolution and chaining under the specified hypotheses |
| [Comb](Comb.lean) · [report](Comb-log.txt) | 9 | Spacing of the dyadic frequencies, error amplification and sufficient finite noise budget |
| [Kink](Kink.lean) · [report](Kink-log.txt) | 8 | One-sided derivative jumps, uniqueness from a dense set and pointwise recovery in the second fixed-rule proof |
| [Slow](Slow.lean) · [report](Slow-log.txt) | 15 | Slow particle kinematics, time margins and radial separation for the setting carried in momentum |
| **Total** | **104** | Individual theorem declarations |

The report for each file lists the axioms used by every theorem. The verifier allows only standard Lean dependencies on propositional extensionality, classical choice and quotient soundness. It rejects proof holes and extra axiom declarations. Clean compilation is a check on the stated formal propositions.

In particular, inspect the premise of [Bridge.separation](Bridge.lean). It asks for approximations to the desired complex numbers with a common bit difference bound. It does **not** prove the existence of those approximations in field theory. The physical realization and norm-saturating probes are arguments in [Reference](Reference.md), [Spectator](Spectator.md) and [Reconstruction](Reconstruction.md). [OneBit](OneBit.md) uses fast decay from locality. The formal frequency estimates do not prove that decay. [Setting](Setting.md) additionally needs its tagged input, the reduction of the moving packets and the weak limit. These are on paper. The formal room lemmas do not construct local algebras or prove convergence of counters. The stationary mass model is a paper construction. The finite calculations in [Tests](Tests.md) are separate evidence about internal consistency.

## What else is replayed

The browser mode exercises all three presets, compares 1,280 settings to independently integrated bin probabilities at each of four widths, reads the raw complex dial, checks all ten plotted calibration rows, resolves local links and checks horizontal overflow. It never contacts a network service. A separate optional step in [Resolution §6](Resolution.md) compares the transcription to the original paper. The offline package contains the numbers and arithmetic, without a copy of the external paper.

If you edit any source, work in a second copy. The manifest intentionally fails on an added or changed file. It excludes itself and Python bytecode cache directories. The archive hash is supplied separately.
