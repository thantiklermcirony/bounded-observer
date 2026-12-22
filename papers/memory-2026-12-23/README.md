# The memory is part of the experiment

**Daniel John Murray · 23 December 2026 · Research in progress**

A memory bit can pay the entire energy cost of the change it records. The first reading then looks like a zero. Reverse the memory and the cost reappears. [Try the reversal](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Store/index.html).

## Reading order

This supplement follows [R01–R13](../records-2026-12-22/ORDER.md), [R14](../witness-2026-12-22/README.md) and [R15](../window-2026-12-22/README.md). R16 and R17 start independently from R15. R18 builds on R17. R19 explores a timer for the detector. R20 returns to R15 and asks where the reference in R17–R18 can come from. R21 tests the role of phase. R22 builds the apparatus that performs the contacts and records their outcome. The public copies use GitHub-compatible formula formatting, navigation and fresh checksums. Lean sources, compiler logs, calculations, PDF and interactive originals retain the exact locally tested bytes.

| Study | Question and result | Read and check |
|---|---|---|
| R16 · Laboratory | How far can a lab forecast its own experiments? Under thermal and access assumptions a boundary measurement controls a finite sequence of interventions. Rare preparations can weaken the bound. | [Note](Inside-Protocol/README.md) · [9 Lean statements](Inside-Protocol/Checks.md) · [Numbers](Inside-Protocol/protocol.txt) |
| R17 · Clock | Which energy spectra keep a nearly invisible exchange quiet at very short waits, uniformly across independent copies? Under the specified coherent access the answer is an affine function of log probability. | [Overview](Inside-Pace/README.md) · [Nine-page paper](Inside-Pace/Invisible-swap.pdf) · [34 Lean statements](Inside-Pace/Checks.md) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Pace/index.html) |
| R18 · Memory | Can a finite apparatus test that relation? A common energy-conserving exchange can lose all sensitivity. Two orientations of a different probe give a test with a common energy unit. | [Note](Inside-Store/README.md) · [32 Lean statements](Inside-Store/Checks.md) · [Limits and controls](Inside-Store/Apparatus.md) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Store/index.html) |
| R19 · Timers | A race between independent timers distinguishes a specified coherent exchange from a matched, fixed jump model. | [Note and reproduction](Memory-Timers/README.md) · [10 statements](Memory-Timers/FlipRatio.lean) · [Results](Memory-Timers/population.txt) |
| R20 · Contact | One contact selects a family of reference probabilities. A second sample can reveal when conserved differences prevent a pooled prediction. Two tests also revisit the stronger pair model in R15. | [Overview](Inside-Delay/README.md) · [Finite theorem](Inside-Delay/Room.md) · [51 statements](Inside-Delay/Checks.md) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Delay/index.html) |
| R21 · Phase | Every initial level probability can agree while later populations differ. A two-colouring explains when cancellation persists. | [Derivation and tests](Inside-Phase/README.md) · [7 statements](Inside-Phase/Phase.lean) · [Results](Inside-Phase/phase.txt) |
| R22 · Internal record | An asymmetric clock can imitate change. A calibrated clock can run the contact model and keep an answer using one blank bit and fresh mixed cells. | [Paper](Inside-Absorption/Internal-record.pdf) · [Overview](Inside-Absorption/README.md) · [41 new statements](Inside-Absorption/Checks.md) · [Try it](https://thantiklermcirony.github.io/bounded-observer/records/Inside-Absorption/index.html) |

## What the result means

The studies assume a finite quantum model. For a prescribed strictly positive reference in a known energy basis, the R18 test reconstructs relative gaps from transfer and correlation averages. A stable gain or a stable nonzero memory splitting can provide the common unit. The [combined statement](Inside-Store/GapRead.lean) retains the reconstruction hypotheses explicitly. The energy balances and the measurement settings are inputs. The reference probabilities must be specified independently. A departure from the prediction could come from the preparation, the apparatus or the proposed physical identification. There are no new hardware observations.

## Reproduction

Use the full checkout and leave the sibling folders intact. For R16–R18 start here. Each Checks.md links the statements to their lines and lists the required versions. In this directory run the following with Python assertions enabled.

    python -B Inside-Protocol/verify.py
    python -B Inside-Pace/verify.py
    python -B Inside-Store/verify.py

Add --portable to check the archived reports and files without numerical libraries. For a local Lean rebuild, put the compiled dependencies through R15 on LEAN_PATH using the [preparation instructions](Inside-Store/Checks.md), then run the following.

    python -B Inside-Protocol/verify.py --lean
    python -B Inside-Store/verify.py --lean

The second command rebuilds R17 before R18. The 75 declarations for R16–R18 include supporting lemmas. The reports identify the usual Lean axioms. Operator proofs and numerical calculations have their own stated scope. The website workflow checks archived reports and file hashes. The local compiler replay is separate. [Manifest](SHA256SUMS.txt) · [Search the studies](https://thantiklermcirony.github.io/bounded-observer/records.html#find) · [Previous public edition](https://github.com/thantiklermcirony/bounded-observer/tree/edeebeec5e6f75697b6bf6f3f7f13ff74cb2db9f)

For R19 use [the timer instructions](Memory-Timers/README.md). For R20 follow [the guide](Inside-Delay/Checks.md). Both use Mathlib directly and need no preceding Bounded Observer libraries. Run the R20 audit from this directory with the following command.

    python -B Inside-Delay/verify.py --lean

R19 and R20 add 61 locally checked declarations, bringing this five-study supplement to 136. The formal proofs cover the statements in the guides. The applications, physical preparation and measurement protocols have additional assumptions. R20 provides a specific mechanism for the earlier reference, with a deliberately matched conserved mean. It does not select a universal temperature or a law for arbitrary interactions.

### R21 and R22

[Reproduce the phase comparison](Inside-Phase/README.md) and [check the internal record](Inside-Absorption/Checks.md). The two follow-ups add 48 locally compiled declarations, bringing the seven studies to **184**. R22 includes 22 R20 declarations for offline use. Each is counted once. The construction assumes a programmed quantum apparatus, available cells and initial preparation. It does not establish spontaneous formation or new physical dynamics.

    python -B Inside-Phase/phase.py
    python -B Inside-Absorption/verify.py --portable
    python -B Inside-Absorption/verify.py --lean

[Download R22 with all dependencies except Lean, Mathlib and Python libraries](downloads/Bounded-Observer-Inside-Absorption.zip) · [Archive digest](downloads/Bounded-Observer-Inside-Absorption.zip.sha256) · [Read R21 and R22 online](https://thantiklermcirony.github.io/bounded-observer/records.html#hand)
