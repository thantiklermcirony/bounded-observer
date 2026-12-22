# How to check the result

[Research overview](README.md) · [Typeset paper](Which-law.pdf) · [Interactive test](index.html) · [Protocol](Trial.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

## Run locally

Extract the archive, keep all files together and open index.html in a browser. No network is needed for the display. From inside the extracted Inside-Window directory, run one of these commands with assertions enabled.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean
    python -B verify.py --rebuild

* **Portable audit.** Standard Python checks the file digests, local links, statement names and 72 printed dependency reports. A manifest detects changes relative to itself. It cannot establish authenticity by itself.
* **Numerical replay.** The default adds fresh runs of [trial.py](trial.py) and [echo.py](echo.py) and compares their full standard output to [trial.txt](trial.txt) and [echo.txt](echo.txt). We used Python 3.12.14 and NumPy 2.3.5. Different numerical libraries can affect the last digit. The first script also compares the original matrices when the adjacent R13 sources are present.
* **Lean replay.** The third command compiles all 15 new modules in a fresh temporary directory with warnings treated as errors and compares all printed reports. Use leanprover/lean4:v4.37.0-rc2 and built Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e with its libraries and the compiled R14 and preceding project modules on LEAN_PATH.
* **Prerequisite rebuild.** The small archive contains this study. To include the older sources, extract Inside-Window directly under papers/ in the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/96ec35beb45ce45d06a6e10cb73a6d289471be88). Leave the sibling folders witness-2026-12-22 and records-2026-12-22 in place. Use a short path on Windows and the same toolchain with built Mathlib and its dependencies on LEAN_PATH. The fourth command calls the earlier verifiers recursively before this study. See [R13 setup](https://github.com/thantiklermcirony/bounded-observer/tree/96ec35beb45ce45d06a6e10cb73a6d289471be88/papers/records-2026-12-22/read/Inside-Relay/Checks.md). The new study was replayed locally against compiled earlier modules. That run did not recompile the entire project history.
* **Typesetting.** With ReportLab, pypdf and pdfLaTeX installed, run `python -B print_paper.py`. It writes a new PDF one directory above this one. PDF metadata and font versions can affect its digest. The paper has nine pages.

## Formal proof index

The table follows import order. Each link goes to the declaration in the source. This count includes intermediate lemmas. Printed dependencies are confined to propositional extensionality, classical choice and quotient soundness or fewer. Hypotheses inside a statement are separate from that audit.

| Source and report | Scope | Statements |
|---|---|---|
| [TwoSlopes](TwoSlopes.lean) · [6](TwoSlopes-log.txt) | Exponential tilt and slope inequalities | [slope](TwoSlopes.lean#L18) · [gap](TwoSlopes.lean#L28) · [order](TwoSlopes.lean#L34) · [exactGap](TwoSlopes.lean#L38) · [stability](TwoSlopes.lean#L51) · [paired](TwoSlopes.lean#L63) |
| [VisibleGap](VisibleGap.lean) · [4](VisibleGap-log.txt) | Pure gaps and nonnegativity | [weights](VisibleGap.lean#L20) · [detailed](VisibleGap.lean#L31) · [both](VisibleGap.lean#L38) · [test](VisibleGap.lean#L63) |
| [LocalEcho](LocalEcho.lean) · [7](LocalEcho-log.txt) | Correlation expansion, derivative and phase | [spectral](LocalEcho.lean#L20) · [asWord](LocalEcho.lean#L29) · [first](LocalEcho.lean#L39) · [second](LocalEcho.lean#L52) · [static](LocalEcho.lean#L66) · [derivative](LocalEcho.lean#L74) · [predicts](LocalEcho.lean#L85) |
| [FiniteLag](FiniteLag.lean) · [4](FiniteLag-log.txt) | Paired sine sum | [skew](FiniteLag.lean#L13) · [linear](FiniteLag.lean#L28) · [coeff](FiniteLag.lean#L39) · [box](FiniteLag.lean#L45) |
| [WindowRead](WindowRead.lean) · [4](WindowRead-log.txt) | Finite wait and equality | [product](WindowRead.lean#L11) · [shortEnough](WindowRead.lean#L32) · [interval](WindowRead.lean#L44) · [check](WindowRead.lean#L56) |
| [OutsideWrite](OutsideWrite.lean) · [5](OutsideWrite-log.txt) | Write condition and stability | [staticPair](OutsideWrite.lean#L8) · [zeroPredicts](OutsideWrite.lean#L12) · [writes](OutsideWrite.lean#L22) · [bounded](OutsideWrite.lean#L31) · [fixed](OutsideWrite.lean#L45) |
| [ExchangeCut](ExchangeCut.lean) · [7](ExchangeCut-log.txt) | Swap and tensor factorization | [reverse](ExchangeCut.lean#L21) · [herm](ExchangeCut.lean#L28) · [left](ExchangeCut.lean#L37) · [right](ExchangeCut.lean#L41) · [twice](ExchangeCut.lean#L45) · [cut](ExchangeCut.lean#L50) · [factor](ExchangeCut.lean#L71) |
| [LocalSwap](LocalSwap.lean) · [2](LocalSwap-log.txt) | Local reconstruction | [expand](LocalSwap.lean#L15) · [reconstruct](LocalSwap.lean#L31) |
| [SwapTest](SwapTest.lean) · [3](SwapTest-log.txt) | Faithfulness and factor test | [faithful](SwapTest.lean#L9) · [flipTest](SwapTest.lean#L30) · [localCriterion](SwapTest.lean#L51) |
| [TwoWaits](TwoWaits.lean) · [4](TwoWaits-log.txt) | Closed subgroup and two waits | [inverse](TwoWaits.lean#L17) · [closed](TwoWaits.lean#L32) · [global](TwoWaits.lean#L46) · [two](TwoWaits.lean#L57) |
| [ArcLine](ArcLine.lean) · [4](ArcLine-log.txt) | Affine approximation on an arc | [chord](ArcLine.lean#L8) · [tilt](ArcLine.lean#L13) · [arc](ArcLine.lean#L21) · [ceiling](ArcLine.lean#L38) |
| [NoDirect](NoDirect.lean) · [5](NoDirect-log.txt) | Sharp spectral sum bound | [subtract](NoDirect.lean#L13) · [estimate](NoDirect.lean#L21) · [speed](NoDirect.lean#L42) · [third](NoDirect.lean#L49) · [overlap](NoDirect.lean#L57) |
| [PortLimit](PortLimit.lean) · [6](PortLimit-log.txt) | Matrix coordinates and three labels | [read](PortLimit.lean#L13) · [row](PortLimit.lean#L21) · [vanish](PortLimit.lean#L29) · [bound](PortLimit.lean#L36) · [pair](PortLimit.lean#L53) · [third](PortLimit.lean#L64) |
| [ThirdTick](ThirdTick.lean) · [7](ThirdTick-log.txt) | Copy, control and separation | [copy](ThirdTick.lean#L24) · [row](ThirdTick.lean#L28) · [formula](ThirdTick.lean#L34) · [chance](ThirdTick.lean#L40) · [prediction](ThirdTick.lean#L47) · [separation](ThirdTick.lean#L51) · [sharp](ThirdTick.lean#L58) |
| [WindowLaw](WindowLaw.lean) · [4](WindowLaw-log.txt) | Combined statements and assumptions | [visible](WindowLaw.lean#L25) · [general](WindowLaw.lean#L52) · [summary](WindowLaw.lean#L69) · [one](WindowLaw.lean#L75) |

## What was checked by which method

* **Lean.** The short-wait score, conditional phase law, local swap reconstruction, two exact waits, sharp transition inequality in spectral coordinates, direct matrix formula and one-third comparison are checked. The physical interpretation of the supplied coordinates and preparations is a model input. The final theorem preserves R14 and includes two general matrix statements independent of that reconstruction.
* **Written mathematics.** The identification of the direct Hamiltonian and the saturating control with the displayed formulas, choice of maximum margin, statistical design, finite-precision interval bound, entropy cost, four-region contrast, hidden worlds and history algebra argument are not being claimed as Lean proofs.
* **Numerical stress tests.** The scripts compare full matrices at 241 times per example, 300 random pair Hamiltonians at six times, rational binomial tails, 36 stationary local tests and 144 later times, 36 swap and quadrature checks, a single-frequency control, a sequence of twelve operations and a three-sign majority decoder. Four-region tests use 24 diagonal lower-order models, one full parity example and 180 diagonal cut curvatures. The final three near-returns illustrate a finite precision failure.
* **Physical status.** These are calculations. Actual lab access, calibration and error rates are unverified. No experimental confirmation of the whole framework follows.
