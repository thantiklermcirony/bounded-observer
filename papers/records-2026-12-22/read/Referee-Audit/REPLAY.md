[All studies](../../ORDER.md) · [Original source](../../collection/Referee-Audit/REPLAY.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How to reproduce the referee audit

**Status** — Local working results. No new laboratory measurements. The public comparison uses [revision c6bf12f](https://github.com/thantiklermcirony/bounded-observer/tree/c6bf12fe34bd38f21261844b8117775915718c28).

The HTML works offline with no external scripts. The mathematical notes are Markdown files with LaTeX equations. All code outputs are included. The public edition contains the mathematical objections, replies and verification files. The source assessments and rating tables are outside its scope.

## Numerical and exact checks

In this directory, using Python 3.10 or later with assertions enabled, run

    python -B examples.py
    python -B retained.py
    python -B selection.py
    python -B one_probe.py
    python -B pair.py

These use the standard library. Compare the text with example-results.txt, retained-results.txt, selection-results.txt, probe-results.txt and pair-results.txt. The example and tensor rank checks use rational arithmetic. The threshold calculations combine rational identities with floating-point trajectories. Values below the reporting floor are marked. ClosedRoom.py, imported by pair.py, also uses integer ranks modulo a prime to witness lower bounds. Its original output appears before the three additional lines.

JointLaw.py and ClosedRoom.py are unmodified copies of the two scripts in the public papers/clock-control-2026-12-20 directory. The new calculation reuses their definitions of independent curvature components and algebraic response. The group action, rank comparison, speed sweep, nonlinear example and mixed material inversion are new calculations in this audit. Reusing the old coordinate conventions could transmit an old error. The written orbit argument provides a separate route to the directional identities.

## Formal checks

Use the pinned repository's papers/one-law-2026-12-17/formal directory and its lean-toolchain. It specifies Lean v4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Build the library in a working copy. Place the four additional Lean sources from this archive alongside its lakefile.toml. Then run

    lake build InsideKernel
    lake env lean -DwarningAsError=true LibraryAudit.lean
    lake env lean -DwarningAsError=true FiniteCrowd.lean
    lake env lean -DwarningAsError=true Retained.lean
    lake env lean -DwarningAsError=true Selection.lean

For this audit I used an existing local build and invoked Lean directly with the library search path set. I compared all 29 InsideKernel module source files with the project copy. I did not perform another full clean build of the entire public corpus. The four files passed with warnings treated as errors. The printed dependency sets of the selected statements use only propext, Classical.choice and Quot.sound. LibraryAudit.lean inspects eight existing results. FiniteCrowd.lean proves the bound on simultaneous travellers. Retained.lean checks the threshold identities and bounds, with the iteration argument written separately. Selection.lean checks the scalar midpoint obstruction and the success-rate bounds. The full gravity derivation has no Lean certification here.

The exchange proof adapts the public Law.lean and Patterns.lean arguments. Its new contribution is the explicit restriction of their hypotheses to selected sizes, followed by the idle-traveller reduction. The retention proof extends the earlier Forced-record.md two-shear model. No priority claim is made.

## Integrity

SHA256SUMS.txt identifies the included files by SHA-256. A matching file hash checks that a file is unchanged. It cannot verify a physical assumption. The replay outputs represent mathematical calculations. No participants, biological specimens or external instruments were used.
