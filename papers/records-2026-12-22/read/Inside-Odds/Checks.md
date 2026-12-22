[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Odds/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the clock result

[Guide](README.md) · [Interactive clock](../../collection/00-ODDS.html) · [Manuscript](Proof.md) · [Print edition](../../collection/Inside-Odds/Clock-and-record.pdf) · [Verifier](../../collection/Inside-Odds/verify.py) · [Checksums](../../collection/Inside-Odds/SHA256SUMS.txt) · [Previous edition](../Inside-Atlas/Checks.md)

Extract the archive to a short path, keeping the folders together. Open 00-ODDS.html in a browser. The page works offline. Markdown links on the page give the source files. Use the PDF for typeset mathematics.

From Inside-Odds run

    python -B verify.py

The verifier compares the files to the manifest, resolves new local links and repeats three numerical scripts in separate processes. It compares the complete output to the saved transcripts. For authenticity compare the archive digest against an independently trusted copy. The manifest excludes itself.

## Numerical comparisons

Use Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0 as tested on Windows. Keep assertions enabled. Last digits of the numerical optimizations can vary with the platform. The scripts use model data. No laboratory observations are bundled.

| Script | Transcript | Test |
|---|---|---|
| [hermite](../../collection/Inside-Odds/hermite.py) | [results](../../collection/Inside-Odds/hermite.txt) | Contact equations, residual, irregular-grid optimization and a dropped constraint |
| [laps](../../collection/Inside-Odds/laps.py) | [results](../../collection/Inside-Odds/laps.txt) | Mixed clocks, exact price split, winding controls, mismatched generator, imperfect and hidden readings |
| [swaps](../../collection/Inside-Odds/swaps.py) | [results](../../collection/Inside-Odds/swaps.txt) | Exact population ordering and earliest profitable exchange in a three-level family |

The optional [print script](../../collection/Inside-Odds/print_paper.py) builds the [five-page PDF](../../collection/Inside-Odds/Clock-and-record.pdf) from the manuscript with the theorem first, examples, figures and related work. It requires NumPy, ReportLab 4.4.9, pypdf 6.21.4 and pdfLaTeX with the standard math, Latin Modern, graphicx, geometry, xcolor and hyperref packages. Run the print script in a separate copy. It replaces the PDF and local typesetting or metadata changes can alter its hash.

## Machine-checked mathematics


Use leanprover/lean4:v4.37.0-rc2 with built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH. See the [original setup](../One-Proof/Checks.md) and [license](../../collection/One-Proof/LICENSE).

With all earlier project modules compiled and on LEAN_PATH, run

    python -B verify.py --lean

For a recursive rebuild of the formal project chain from the included sources, run

    python -B verify.py --rebuild

The latter calls the [previous verifier](../../collection/Inside-Atlas/verify.py) recursively. Use --previous for earlier numerical suites, which require [additional dependencies](../Inside-Comparison/Checks.md). Keep unrelated supplementary directories off LEAN_PATH.

| Module | Axiom audit | Statements | What Lean checks |
|---|---|---:|---|
| [QuietOdds](../../collection/Inside-Odds/QuietOdds.lean) | [log](../../collection/Inside-Odds/QuietOdds-log.txt) | 4 | Two-block swaps select all gaps up to one scale and offset |
| [CyclicReads](../../collection/Inside-Odds/CyclicReads.lean) | [log](../../collection/Inside-Odds/CyclicReads-log.txt) | 5 | Orthogonal records, dimension and stationary occupation |
| [FiniteBill](../../collection/Inside-Odds/FiniteBill.lean) | [log](../../collection/Inside-Odds/FiniteBill-log.txt) | 4 | Costs in spectral coordinates and the log-sum argument |
| [ClockFrame](../../collection/Inside-Odds/ClockFrame.lean) | [log](../../collection/Inside-Odds/ClockFrame-log.txt) | 8 | Unitary trajectories, spectral weights and packing |
| [PhaseRead](../../collection/Inside-Odds/PhaseRead.lean) | [log](../../collection/Inside-Odds/PhaseRead-log.txt) | 2 | Vanishing circular moments for every required lag |
| [LapPrice](../../collection/Inside-Odds/LapPrice.lean) | [log](../../collection/Inside-Odds/LapPrice-log.txt) | 7 | Ladder identity, exact split and strict memory increment |
| [FastPrice](../../collection/Inside-Odds/FastPrice.lean) | [log](../../collection/Inside-Odds/FastPrice-log.txt) | 4 | A weaker speed bound and a scalar imperfect-overlap estimate |
| [ReadingTime](../../collection/Inside-Odds/ReadingTime.lean) | [log](../../collection/Inside-Odds/ReadingTime-log.txt) | 5 | Finite lists, clock requirements and resource bounds given a witness |
| [WordClock](../../collection/Inside-Odds/WordClock.lean) | [log](../../collection/Inside-Odds/WordClock-log.txt) | 5 | Marked normalization, phase transfer and unitary action |
| [NodeAverage](../../collection/Inside-Odds/NodeAverage.lean) | [log](../../collection/Inside-Odds/NodeAverage-log.txt) | 5 | Equally spaced nodes and cancellation |
| [PeriodCut](../../collection/Inside-Odds/PeriodCut.lean) | [log](../../collection/Inside-Odds/PeriodCut-log.txt) | 1 | A full comparison period containing all nodes |
| [TrigFit](../../collection/Inside-Odds/TrigFit.lean) | [log](../../collection/Inside-Odds/TrigFit-log.txt) | 6 | Interpolation space and derivatives |
| [TrigCount](../../collection/Inside-Odds/TrigCount.lean) | [log](../../collection/Inside-Odds/TrigCount-log.txt) | 10 | Trigonometric zero count via ordinary polynomials |
| [RolleBound](../../collection/Inside-Odds/RolleBound.lean) | [log](../../collection/Inside-Odds/RolleBound-log.txt) | 6 | Rolle counting and the sign at double contacts |
| [FitNodes](../../collection/Inside-Odds/FitNodes.lean) | [log](../../collection/Inside-Odds/FitNodes-log.txt) | 3 | Existence of the simultaneous value and derivative fit |
| [Coefficients](../../collection/Inside-Odds/Coefficients.lean) | [log](../../collection/Inside-Odds/Coefficients-log.txt) | 3 | The forced mean and linear coefficients |
| [Residual](../../collection/Inside-Odds/Residual.lean) | [log](../../collection/Inside-Odds/Residual-log.txt) | 7 | The weighted derivative and period increment |
| [Envelope](../../collection/Inside-Odds/Envelope.lean) | [log](../../collection/Inside-Odds/Envelope-log.txt) | 4 | Global supporting function and sharp price bound on all spectra |
| [ExactSpend](../../collection/Inside-Odds/ExactSpend.lean) | [log](../../collection/Inside-Odds/ExactSpend-log.txt) | 4 | Equality forces all occupied energy differences to contact the curve |
| [ReturnPhase](../../collection/Inside-Odds/ReturnPhase.lean) | [log](../../collection/Inside-Odds/ReturnPhase-log.txt) | 3 | A common phase after a whole cycle within each preparation vector |
| [Attainment](../../collection/Inside-Odds/Attainment.lean) | [log](../../collection/Inside-Odds/Attainment-log.txt) | 7 | An attaining example and optimization over all finite devices |
| [OddsLaw](../../collection/Inside-Odds/OddsLaw.lean) | [log](../../collection/Inside-Odds/OddsLaw-log.txt) | 6 | Combined theorem including the earlier word-law reports |

The 22 new modules and the 15 modules of Inside-Atlas were recompiled in dependency order from fresh copies, using the previously compiled dependencies below those two editions. Lean treated warnings as errors. The 109 public theorem reports in this edition and 80 in the preceding one passed the check for standard axioms only. Each report is compared with its recorded output. The new verifier also checks for explicit proof gaps and new axiom declarations. The assembly check compares the 45 formal sources, logs and verifier file against hashes recorded from the clean build.

All 2,296 earlier files were compared byte for byte with Bounded-Observer-Inside-Atlas.zip, SHA-256 57da4a0d6c32b0d4d9088c3c769a8ef1ea58d59a52dc6cbaed0658b73debd95a. The entire historical chain was not rebuilt in this run.

## What is certified?

- The clock bound, construction, equality support, phase return, spacing and memory split are formal results. The representation is in spectral coordinates. For a finite list without a periodicity premise, apply ReadingTime.finiteList and take one dial phase.
- The report carries explicit conditions. A marked preparation, a shared energy eigenbasis, independent copies, the swap rule, a strict reference gap and the identification of energy with actual motion supply the physical interpretation. The bare trace law provides no such mark. Passing to the full matrix algebra does not prove every intervention can be performed by the original observer.
- The translation between spectral coordinates and density matrices, the characterization of energy as a physical generator, free-energy language, the numerical decision procedure, the finite-error extension and the hidden-clock construction are explained in prose. The last two have no full formal proof in this edition. The archive contains no physical validation or independent peer review.
