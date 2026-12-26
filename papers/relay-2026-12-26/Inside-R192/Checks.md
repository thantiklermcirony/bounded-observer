# Reproducing R192

[Guide](README.md) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt) · [Offline demonstration](index.html)

Extract the archive. In its Inside-R192 directory run Python with assertions enabled. The default replay uses NumPy and the standard library. Portable mode checks hashes, local Markdown links and saved theorem dependency reports without running the calculations. Floating-point transcripts have fixed printed precision. The last digits can depend on the numerical library.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

The last two options can be combined. The optional browser check needs Playwright for Python and a Chromium-family browser. It compares all five buttons with independent matrix eigenvalues and all 96 slider positions with the hyperbolic function at four viewport widths. The demonstration itself works offline.

## Formal proof boundary

Use the [original project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with its pinned Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Build the earlier library first. This archive supplies the new sources. From that project run

~~~text
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R192/verify.py --lean
~~~

Absolute paths in LEAN_PATH also work. Compilation uses warnings as errors. The verifier requires the 62 printed reports, with only propext, Classical.choice and Quot.sound permitted. The count includes intermediate lemmas. The physical argument is not one end-to-end formal theorem.

| File and report | What the statements check | Where an analytical step remains |
|---|---|---|
| [CurrentLaw](CurrentLaw.lean) · [9](CurrentLaw-log.txt) | Original echo law to nonnegative comparison, zero slope, unique quadratic form and algebraic converse | Realizing the meter and obtaining continuity from physical phases |
| [PositivePort](PositivePort.lean) · [7](PositivePort-log.txt) | Local current kernel, Hermitian factors, affine generator from polarized balance | Measuring the common linear record and the bound |
| [Reversal](Reversal.lean) · [8](Reversal-log.txt) | Graph equations, sign reversal, block inverses, mass and transverse identities | Identifying measured subspaces with the blocks and deriving the inputs |
| [Frame](Frame.lean) · [9](Frame-log.txt) | Normalized two-ray scaling, finite spectral rigidity and splitting, mixed identities with a sum axis | Obtaining the changes of frame from data. Both eigenvalue signs need extra conditions |
| [UnknownFrame](UnknownFrame.lean) · [17](UnknownFrame-log.txt) | Fractional spectral map, finite fixed points, two-value restriction, shift cancellation ingredients, normalized boost and invariant | Off-diagonal block norm argument, propagation to all directions and assembling the metric |
| [SignedSource](SignedSource.lean) · [12](SignedSource-log.txt) | Source cancellation, spectral and error implications, scalar fourth difference and contrast identities | Matched blocks, operator integral and physical clock assumptions |

## Fifteen replay scripts

The transcripts are stored beside their code. The numerical comparisons are synthetic except for the pinned molecular frequencies. Read the accompanying papers for quantifiers and error assumptions.

| Input and calculation | Output | Scope |
|---|---|---|
| [unknown.py](unknown.py) | [results](unknown.txt) | Oblique directions, gains and a commuting failure |
| [frames.py](frames.py) | [results](frames.txt) | Boosted coherent modes and an excluded alternative |
| [frameerrors.py](frameerrors.py) | [results](frameerrors.txt) | Congruence error bounds |
| [components.py](components.py) | [results](components.txt) | Five and nine settings, changed bases and four failure controls |
| [resolution.py](resolution.py) | [results](resolution.txt) | Frequency errors on lines and unused settings |
| [joint.py](joint.py) | [results](joint.txt) | Signed and positive readings on the same modes |
| [current.py](current.py) | [results](current.txt) | Quadratic reconstruction, error, rank and clock inversion |
| [spectrum.py](spectrum.py) | [results](spectrum.txt) | [NIST line comparison](CO.md) with rational arithmetic |
| [gravity.py](gravity.py) | [results](gravity.txt) | Noncommuting source and positive integral |
| [alternatives.py](alternatives.py) | [results](alternatives.txt) | Hidden controllers and timing tests |
| [material.py](material.py) | [results](material.txt) | Smooth matter bounds and a limiting pulse |
| [purity.py](purity.py) | [results](purity.txt) | Channels, semigroups, entangled inputs and preparation dependence |
| [quiet.py](quiet.py) | [results](quiet.txt) | Integer tick aliases |
| [signed.py](signed.py) | [results](signed.txt) | Signed controls |
| [moments.py](moments.py) | [results](moments.txt) | Finite precision profile estimation |
