# Reproduce the clock test

[Paper](Invisible-swap.pdf) · [Overview](README.md) · [Interactive model](index.html) · [Manuscript](Paper.tex) · [Numerical script](pace.py) · [Results](pace.txt) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the archive and open index.html locally. From the extracted Inside-Pace folder run any of these commands with Python assertions enabled.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The portable audit checks hashes, statement names, dependency reports and local Markdown links. The default adds the numerical transcript. We used Python 3.12.14 and NumPy 2.3.5. The last command also compiles all seven files into an empty temporary directory in the order below. A clean replay used the compiled predecessors through R15 and compared every report, with compiler warnings treated as errors.

Use leanprover/lean4:v4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Put the built Mathlib libraries and compiled R15 project chain on LEAN_PATH. See [R15 setup](https://github.com/thantiklermcirony/bounded-observer/blob/edeebeec5e6f75697b6bf6f3f7f13ff74cb2db9f/papers/window-2026-12-22/Checks.md). If only Mathlib and its dependencies are compiled, the following command in papers/window-2026-12-22 in the full pinned checkout can build a persistent project cache. Add the printed folder to LEAN_PATH before running the new replay.

    python -B -c "import verify,tempfile; d=verify.Path(tempfile.mkdtemp()); print(d,flush=True); verify.check_lean(d,True)"

With ReportLab, pypdf and pdfLaTeX installed, run `python -B print_paper.py` to write another [print copy](print_paper.py) above the working folder. PDF metadata and font versions can affect the binary digest.

## Lean sources and declarations

| Source and report | Scope | Declarations |
|---|---|---|
| [RatioBand](RatioBand.lean) · [3](RatioBand-log.txt) | Integer approximation and affine gaps | [repeated](RatioBand.lean#L8) · [linear](RatioBand.lean#L24) · [select](RatioBand.lean#L51) |
| [FirstPair](FirstPair.lean) · [7](FirstPair-log.txt) | Repeated hit estimates and finite thresholds | [hitRange](FirstPair.lean#L15) · [enough](FirstPair.lean#L21) · [skewLive](FirstPair.lean#L26) · [skewSmall](FirstPair.lean#L31) · [skewLarge](FirstPair.lean#L38) · [constrain](FirstPair.lean#L42) · [allow](FirstPair.lean#L56) |
| [Pace](Pace.lean) · [6](Pace-log.txt) | Order-free premise and orientation | [range](Pace.lean#L18) · [odds](Pace.lean#L27) · [forceBand](Pace.lean#L51) · [allowLaw](Pace.lean#L58) · [select](Pace.lean#L67) · [oriented](Pace.lean#L73) |
| [EchoGuard](EchoGuard.lean) · [5](EchoGuard-log.txt) | Uniform bound from square root differences | [growth](EchoGuard.lean#L7) · [cap](EchoGuard.lean#L15) · [coordinates](EchoGuard.lean#L26) · [scalar](EchoGuard.lean#L37) · [uniform](EchoGuard.lean#L53) |
| [SevenSwaps](SevenSwaps.lean) · [7](SevenSwaps-log.txt) | Seven swaps and all probabilities | [involution](SevenSwaps.lean#L31) · [preserves](SevenSwaps.lean#L35) · [norm](SevenSwaps.lean#L37) · [weightMoved](SevenSwaps.lean#L42) · [response](SevenSwaps.lean#L47) · [curve](SevenSwaps.lean#L65) · [contrast](SevenSwaps.lean#L72) |
| [PaceLaw](PaceLaw.lean) · [2](PaceLaw-log.txt) | Conditional extension of R15 | [extendReport](PaceLaw.lean#L21) · [one](PaceLaw.lean#L29) |
| [CommonPace](CommonPace.lean) · [4](CommonPace-log.txt) | Ties, unique calibration and joint clocks | [flat](CommonPace.lean#L8) · [slope](CommonPace.lean#L18) · [common](CommonPace.lean#L25) · [agree](CommonPace.lean#L48) |

## What the checks mean

The 34 declarations include auxiliary inequalities and assembly steps. They rely only on the standard Lean axioms for propositional extensionality, classical choice and quotient soundness. The statement hypotheses remain physical or mathematical inputs. The local build through R15 does not cover the separate local protocol note, which is not imported.

* The finite spectral proof uses two blocks with signed repetition counts. A negative count reverses the letters. The mark need only be positive in the scalar theorem. For normalized independent products, the sum of the weights of two distinct strings is at most one. Identical strings have zero signal. The truncation of the mass at one is harmless.
* The compiler checks the scalar first-hit formula under its definitions. Its implementation as a coherent reversible exchange, the noncommuting case, the conversion from an operator comparison to spectral sums, and the trace norm inequality are written arguments. The full limit theorem on pages 7–8 is also written.
* The 27-state comparison is checked by Lean and independently by explicit matrices. The script also checks the two-copy variant, 1,400 general unitary comparisons, a nonstationary control and a finite count enumeration. The 57-copy result uses 57 three-level systems, not 57 shots. It is the first crossing for the stated count matching and shift. No global minimization over circuits is claimed.
* For the 256-copy convergence check, equal digit sums give equal individual probabilities under weights 4, 2, 1. The script pairs opposite energies within each class by exact integer counts. The curvature is rational. Finite-time sines are floating-point calculations.
* The probability design on page 9 uses exact binomial tails with stated probability bounds. The calibration assumption, actual implementation and any interpretation as a law of nature are untested.
