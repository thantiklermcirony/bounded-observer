[All studies](../../ORDER.md) · [Original source](../../collection/One-Proof/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Rebuilding the finite reconstruction proof

[Project entrance](../../collection/00-OPEN.html) · [Paper](README.md) · [Lean proof](../../collection/One-Proof/WholeLaw.lean) · [New proof log](../../collection/One-Proof/WholeLaw-log.txt) · [Imported source log](../../collection/One-Proof/base-log.txt) · [Manifest](../../collection/One-Proof/SHA256SUMS.txt)

The proof starts at the published [exchange law](../../collection/One-Proof/InsideKernel/Law.lean) and ends at [bounded_observer](../../collection/One-Proof/WholeLaw.lean#L667). The theorem concerns exact mathematical data under the hypotheses in the source. [Two clocks](Counterexample.md) and [the thermal study](../Selection-Clock/Work.md) are separate calculations, outside its formal conclusion.

## Files and provenance

The 17 prerequisite files under InsideKernel, the Lean version, Lake configuration and dependency manifest are from [the pinned public project](https://github.com/thantiklermcirony/bounded-observer/tree/c6bf12fe34bd38f21261844b8117775915718c28/papers/one-law-2026-12-17/formal). The [original MIT notice](../../collection/One-Proof/LICENSE) is included. Only the import tree for InsideKernel.Law is needed. The main proof adds 38 declarations. The local chapter series has [its own audit](../Selection-Clock/Checks.md). The wider public archive, manuscripts and third-party raw data are outside this bundle. Nothing was published as part of this build.

## Reproduce

Extract the whole ZIP. In the One-Proof directory, with Python 3.12 and assertions enabled, run

    python -B verify.py

This verifies the integrated file manifest, links in the new presentation and paper, hashes of the imported dependency sources, and exact transcripts from [failure.py](../../collection/One-Proof/failure.py) and [tests.py](../../collection/One-Proof/tests.py). The tests cover the two clocks, a defective instrument, two-copy probabilities, conjugation and multiplicity. No external Python packages are needed for this step.

For Lean use leanprover/lean4:v4.37.0-rc2 and the pinned Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. With Mathlib and its dependencies already built and on LEAN_PATH, run

    python -B verify.py --rebuild

This compiles the 17 prerequisites in dependency order into a temporary directory, then compiles WholeLaw.lean with warnings treated as errors and compares all 38 axiom reports. The rebuilt prerequisite modules are placed first on the load path. The script removes other InsideKernel build locations from that path. The checked transcript uses only propext, Classical.choice and Quot.sound.

Alternatively, from a fresh installation of Lean and Lake with dependency downloads enabled, use the included dependency manifest and target the specific module

    lake exe cache get
    lake build InsideKernel.Law
    lake env python -B verify.py --lean

The local verification used the first route with prebuilt Mathlib, in two stages using the same fresh build directory. The Lake download route was not separately run. No binary dependencies are distributed. Earlier chapter checks are optional via the --previous flag and have [separate numerical dependencies](../Selection-Clock/Checks.md). The archive verification covers the earlier files without running all older experiments.

## Where the proof enters the physics

The [first equivalence](../../collection/One-Proof/WholeLaw.lean#L186) concerns any ordinary menu. The [calibrated comparison](../../collection/One-Proof/WholeLaw.lean#L309) retains an external quadrature convention. The [relational comparison](../../collection/One-Proof/WholeLaw.lean#L453) removes it. The [internal comparison](../../collection/One-Proof/WholeLaw.lean#L600) additionally removes the absolute normalization. The [all-state step](../../collection/One-Proof/WholeLaw.lean#L628) uses adjoint access to verify complete instruments. The final statement combines these techniques to prove a single equivalence. The numerical examples and interpretation of the two-copy experiment are explained in the paper.
