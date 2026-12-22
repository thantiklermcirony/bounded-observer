[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Relay/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the record results

[Guide](README.md) · [Interactive test](../../collection/00-RELAY.html) · [Manuscript](Proof.md) · [Print edition](../../collection/Inside-Relay/Clock-writes.pdf) · [Verifier](../../collection/Inside-Relay/verify.py) · [Checksums](../../collection/Inside-Relay/SHA256SUMS.txt) · [Previous edition](../Inside-Odds/Checks.md)

Extract the archive to a short path, keeping the folders together. Open 00-RELAY.html in a browser. The page works offline. Markdown links on the page give the source files. Use the PDF for typeset mathematics.

From Inside-Relay run

    python -B verify.py

The verifier compares the files to the manifest, resolves new local links and repeats four numerical scripts in separate processes. It compares the complete output to the saved transcripts. For authenticity compare the archive digest against an independently trusted copy. The manifest excludes itself.

## Numerical comparisons

Use Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0 as tested on Windows. Keep assertions enabled. Last digits of the numerical optimizations can vary with the platform. The scripts use model data. No laboratory observations are bundled.

| Script | Transcript | Test |
|---|---|---|
| [receiver](../../collection/Inside-Relay/receiver.py) | [results](../../collection/Inside-Relay/receiver.txt) | Spectra, costs and readouts in fixed port coordinates |
| [halfway](../../collection/Inside-Relay/halfway.py) | [results](../../collection/Inside-Relay/halfway.txt) | Exact cases and a wider counterexample |
| [many](../../collection/Inside-Relay/many.py) | [results](../../collection/Inside-Relay/many.txt) | Multiple local readings, moment constraints and a grid check |
| [robust](../../collection/Inside-Relay/robust.py) | [results](../../collection/Inside-Relay/robust.txt) | Short-time and imperfect-return distance certificates |

The optional [print script](../../collection/Inside-Relay/print_paper.py) builds the [eight-page PDF](../../collection/Inside-Relay/Clock-writes.pdf) from the manuscript with the two-input test, chart, proofs and related work. It requires NumPy, ReportLab 4.4.9, pypdf 6.21.4 and pdfLaTeX with the standard math, Latin Modern, graphicx, geometry, xcolor and hyperref packages. Run the print script in a separate copy. It replaces the PDF and local typesetting or metadata changes can alter its hash.

## Machine-checked mathematics


Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See the [original setup](../One-Proof/Checks.md) and [license](../../collection/One-Proof/LICENSE).

With all earlier project modules compiled and on LEAN_PATH, run

    python -B verify.py --lean

For a recursive rebuild of the formal project chain from the included sources, run

    python -B verify.py --rebuild

The latter calls the [previous verifier](../../collection/Inside-Odds/verify.py) recursively. Use --previous for earlier numerical suites, which require [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [BandEdge](../../collection/Inside-Relay/BandEdge.lean) | [log](../../collection/Inside-Relay/BandEdge-log.txt) | 3 | Spectral range on either side of the mean, using scalable centered moments |
| [Occupied](../../collection/Inside-Relay/Occupied.lean) | [log](../../collection/Inside-Relay/Occupied-log.txt) | 5 | Bessel weights and the exact count of unused directions |
| [BlankCost](../../collection/Inside-Relay/BlankCost.lean) | [log](../../collection/Inside-Relay/BlankCost-log.txt) | 8 | Minimum preparation bound with extra dimensions, finite-width surcharge and equality |
| [Immediate](../../collection/Inside-Relay/Immediate.lean) | [log](../../collection/Inside-Relay/Immediate-log.txt) | 4 | Contact nodes and the sign of the weighted phase test |
| [MustMeet](../../collection/Inside-Relay/MustMeet.lean) | [log](../../collection/Inside-Relay/MustMeet-log.txt) | 3 | Nonzero generator entry and one term touching every simultaneous readout |
| [Rack](../../collection/Inside-Relay/Rack.lean) | [log](../../collection/Inside-Relay/Rack-log.txt) | 4 | Sum over active coordinates of the Fourier construction |
| [RefTable](../../collection/Inside-Relay/RefTable.lean) | [log](../../collection/Inside-Relay/RefTable-log.txt) | 5 | Normalization of active levels and the unused plateau |
| [OrbitRack](../../collection/Inside-Relay/OrbitRack.lean) | [log](../../collection/Inside-Relay/OrbitRack-log.txt) | 6 | Orbits, orthogonality and dial readings in the construction |
| [FullPrice](../../collection/Inside-Relay/FullPrice.lean) | [log](../../collection/Inside-Relay/FullPrice-log.txt) | 3 | Construction meets the bandwidth condition and realizes the price |
| [ReadingPorts](../../collection/Inside-Relay/ReadingPorts.lean) | [log](../../collection/Inside-Relay/ReadingPorts-log.txt) | 5 | Complete the active vectors to an orthonormal basis of labelled ports |
| [Writer](../../collection/Inside-Relay/Writer.lean) | [log](../../collection/Inside-Relay/Writer-log.txt) | 4 | Every finite programme in spectral coordinates, including a latch past the dial reset |
| [ClosedOrbit](../../collection/Inside-Relay/ClosedOrbit.lean) | [log](../../collection/Inside-Relay/ClosedOrbit-log.txt) | 3 | A vector outside the sampled path cannot couple directly at equality |
| [ThreePorts](../../collection/Inside-Relay/ThreePorts.lean) | [log](../../collection/Inside-Relay/ThreePorts-log.txt) | 2 | Why a sum of terms blind to the specified source distinction costs more |
| [PhaseWindow](../../collection/Inside-Relay/PhaseWindow.lean) | [log](../../collection/Inside-Relay/PhaseWindow-log.txt) | 3 | Return phases quantize the occupied energy differences |
| [Threshold](../../collection/Inside-Relay/Threshold.lean) | [log](../../collection/Inside-Relay/Threshold-log.txt) | 2 | Rigidity below one full turn and the necessary width of a returning pair writer |
| [Slice](../../collection/Inside-Relay/Slice.lean) | [log](../../collection/Inside-Relay/Slice-log.txt) | 3 | The return amplitude at every real time from an invertible phase table |
| [Subtick](../../collection/Inside-Relay/Subtick.lean) | [log](../../collection/Inside-Relay/Subtick-log.txt) | 6 | Three allowed points at the cap and scalar phase interpolation |
| [Swing](../../collection/Inside-Relay/Swing.lean) | [log](../../collection/Inside-Relay/Swing-log.txt) | 3 | Per-input occupied band, exact projection formula and its real part |
| [Contrast](../../collection/Inside-Relay/Contrast.lean) | [log](../../collection/Inside-Relay/Contrast-log.txt) | 3 | Signal and control probabilities before subtraction |
| [Direct](../../collection/Inside-Relay/Direct.lean) | [log](../../collection/Inside-Relay/Direct-log.txt) | 3 | The minimum-cost rotation and every orthogonal target probability |
| [TwoRead](../../collection/Inside-Relay/TwoRead.lean) | [log](../../collection/Inside-Relay/TwoRead-log.txt) | 3 | Pairwise entry condition, both curves and the halfway value of d |
| [PairGap](../../collection/Inside-Relay/PairGap.lean) | [log](../../collection/Inside-Relay/PairGap-log.txt) | 4 | A lower bound of π/4 on scaled distance to every matching-entry approximation at optimality |
| [RelayLaw](../../collection/Inside-Relay/RelayLaw.lean) | [log](../../collection/Inside-Relay/RelayLaw-log.txt) | 5 | Single and paired reconstruction with the conditional results of this edition |

## Extent of verification

The new edition contains **90 audited theorem declarations in 23 modules**. This counts intermediate lemmas, constructions and combined statements. It does not count independent scientific discoveries. The [verification script](../../collection/Inside-Relay/verify.py) builds in the order above, treats warnings as errors and compares every printed dependency list to its transcript. The new declarations use only the standard Lean axioms for propositional extensionality, classical choice and quotients, or fewer as listed. Hypotheses inside statements are separate from the axiom audit. The local checks used a fresh build of the preceding clock edition with cached earlier project dependencies, then a clean build of the final 23 modules on the checked prerequisite libraries. The long recursive rebuild option is provided for independent review.

## Read the theorem in this order

1. [Starting law](../../collection/One-Proof/InsideKernel/Law.lean) and [previous report](../../collection/Inside-Odds/OddsLaw.lean) give the inherited finite representation and branches. [The two-input theorem](../../collection/Inside-Relay/RelayLaw.lean#L112) carries the two system comparison and both reports. [The one-input theorem](../../collection/Inside-Relay/RelayLaw.lean#L100) is shorter.
2. Inspect [the physical conditions in the report](../../collection/Inside-Relay/RelayLaw.lean) before following the conclusions. The conditional part requires a faithful diagonal mark, aligned energy, a strict ordered gap, population ordering on independent copies, a reading device, a spectral window and a size bound. Existence of a general marked writer is a separate construction in full matrix systems. The starting law alone need not supply that writer.
3. [The core deduction](../../collection/Inside-Relay/RelayLaw.lean#L43) uses the same prepared support, generator and parameters for all the new restrictions. [The construction](../../collection/Inside-Relay/RelayLaw.lean#L75) supplies a common spectral model and a possibly different labelled port basis for each table.
4. [PairGap](../../collection/Inside-Relay/PairGap.lean) quantifies distance through a bound on the image of every unit vector. This implies the stated operator norm bound for linear alternatives. [TwoRead](../../collection/Inside-Relay/TwoRead.lean) proves the contrast equations and the half-step value of the base function. [ThreePorts](../../collection/Inside-Relay/ThreePorts.lean) works with equality of particular matrix elements. [The paper](Proof.md) explains why two-port terms in a fixed tensor basis satisfy this condition. Arbitrary rephasing preserves the magnitude condition on the full candidate. The formal cost obstruction uses equality for each term, which is sufficient in a consistent product convention. A zero versus nonzero entry is also unchanged by arbitrary rephasing.
5. [Sections 6–8](Proof.md) on multiple readers and additive costs, the finite-error bounds in [Tests](Tests.md), physical interpretation, conversions to thermodynamic units, probability ratio from the finite sum and numerical simulations are outside this Lean audit. None of these files establishes physical universality or replaces independent review.
