# Reproduce the detector test

[Main note](README.md) · [Apparatus](Apparatus.md) · [Interactive comparison](index.html) · [Numerical code](store.py) · [Transcript](store.txt) · [Verifier](verify.py) · [File hashes](SHA256SUMS.txt)

Open index.html locally for the interactive comparison. It uses the exact phase-averaged formulas in the note. We checked 784 settings at each of two widths and tested all four presets.

## Local checks

Keep the extracted directory unchanged. With Python assertions on, run from Inside-Store.

    python -B verify.py --portable
    python -B verify.py
    python -B verify.py --lean

The first checks the file digests, local Markdown references, declaration names and printed reports. The second also runs store.py. The transcript used Python 3.12.14 and NumPy 2.3.5. Different numerical libraries can change last digits or the sign of zero. Use the assertions in store.py to investigate a transcript mismatch. A numerical replay is a model check.

For the third command extract Bounded-Observer-Inside-Pace.zip beside this archive so the folders Inside-Pace and Inside-Store share a parent. Its SHA-256 digest is 4097a935faf663a9dc8f9aac6b4b1c47fd8d7c4fff82192a0561b8a8bb930cf5. The combined check places the seven prior and four current modules in a fresh temporary location in dependency order. The sources and reports are compared with compiler warnings treated as errors. The setup starts with the published R15 dependency chain.

Use leanprover/lean4:v4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Put the built Mathlib libraries and compiled R15 project chain on LEAN_PATH. See [R15 setup](https://github.com/thantiklermcirony/bounded-observer/blob/edeebeec5e6f75697b6bf6f3f7f13ff74cb2db9f/papers/window-2026-12-22/Checks.md). If only Mathlib and its dependencies are compiled, the following command in papers/window-2026-12-22 in the full pinned checkout can build a persistent project cache. Add the printed folder to LEAN_PATH before running the joint replay.

    python -B -c "import verify,tempfile; d=verify.Path(tempfile.mkdtemp()); print(d,flush=True); verify.check_lean(d,True)"

## Lean declarations

| Source and report | Scope | Declarations |
|---|---|---|
| [StoreTime](StoreTime.lean) · [4](StoreTime-log.txt) | Conservation in spectral coordinates and battery width | [relative](StoreTime.lean#L17) · [same](StoreTime.lean#L28) · [averages](StoreTime.lean#L32) · [ceiling](StoreTime.lean#L42) |
| [StoreGate](StoreGate.lean) · [4](StoreGate-log.txt) | Relative rate and conditional selection | [blind](StoreGate.lean#L17) · [transfer](StoreGate.lean#L22) · [select](StoreGate.lean#L39) · [one](StoreGate.lean#L46) |
| [ClockRead](ClockRead.lean) · [8](ClockRead-log.txt) | Timing mixtures, sign and separation | [blind](ClockRead.lean#L9) · [detune](ClockRead.lean#L15) · [variance](ClockRead.lean#L23) · [readings](ClockRead.lean#L44) · [sign](ClockRead.lean#L57) · [separation](ClockRead.lean#L64) · [incompatible](ClockRead.lean#L74) · [oneClock](ClockRead.lean#L83) |
| [GapRead](GapRead.lean) · [16](GapRead-log.txt) | Energy balances, reversal and joint statement | [cancel](GapRead.lean#L10) · [mix](GapRead.lean#L14) · [identify](GapRead.lean#L23) · [invisible](GapRead.lean#L28) · [uncertainty](GapRead.lean#L31) · [sameGaps](GapRead.lean#L40) · [compare](GapRead.lean#L55) · [blank](GapRead.lean#L66) · [three](GapRead.lean#L77) · [nullTest](GapRead.lean#L103) · [reversed](GapRead.lean#L111) · [reversedTest](GapRead.lean#L125) · [recover](GapRead.lean#L141) · [allLevels](GapRead.lean#L152) · [bitUnits](GapRead.lean#L174) · [one](GapRead.lean#L195) |

## What was proved

The 32 new declarations include auxiliary results. Reports list only propositional extensionality, classical choice and quotient soundness. The 34 earlier declarations from Inside-Pace are counted separately. The local protocol study is independent of this build.

* StoreTime and the first result in ClockRead work with sums over spectral labels. The unrestricted operator proof, the approximation estimate and the gate construction are written in the apparatus appendix.
* StoreGate.test uses an ideal family of devices with candidate-dependent gaps. Its weak threshold equivalence reuses the integer approximation argument in the earlier paper.
* ClockRead checks the trigonometric identity, finite weighted readings, variance bound and separation. The block Hamiltonians, time averages for general probability laws, stationary mixtures and trial guarantees have written arguments.
* GapRead checks algebra beginning with energy conservation in the stated form. The common-gain theorem links exact readings to the earlier order condition for an oriented spectrum in the reconstructed model. The alternative shared-bit result is checked per edge by bitUnits. The interpretation as a physical measurement, stable couplings, known basis, independent reference, preparation and readout remain inputs.

## Independent numerical routes within the package

The program diagonalises full matrices for the detector comparisons and compares the results to elementary formulas. It checks an entire 216-dimensional stationary density against averaging and energy-basis dephasing. It checks the local product readout on 18-dimensional states, constructs a population ambiguity, changes the gain on purpose and probes single-copy systems with a shared bit. These are computations by the project, without external replication.
