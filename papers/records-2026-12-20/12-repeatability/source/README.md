# Can the Next Observer Always Follow?

Research draft 12.0 for Daniel John Murray's Bounded Observer project. 19 December 2026.

Start with paper.pdf. Sections 1–4 prove and delimit the finite information test. Sections 5–13 give a separate wave argument, a dynamical probe and a packet construction. Sections 14–20 give a conditional derivation of the Einstein form and its failure tests. Section 19 weakens continuous differentiability of the response to continuity. Sections 21–22 list context, sources and the verification boundary.

The strongest claims depend on physical hypotheses. A display does not bound the information available to future trials. The return probe is a prescribed coupling to all pair channels in a gapped affine wave model. The gravity comparison assumes a continuous covariant law for nine contrasts at fixed local stress and realizable matched interfaces throughout an open connected stress domain. Neither a gravitational coupling nor experimental confirmation is supplied. The project has not derived all these assumptions from bounded observation.

## Reproduce the numerical and exact studies

Use an unpacked working copy. All data are synthetic or exact mathematical inputs. No internet service is used by the studies. Python 3.12.14, NumPy 2.3.5 and ReportLab 4.4.9 were used for the release. Leave Python assertions on.

    python -m pip install numpy==2.3.5 reportlab==4.4.9
    python memory.py
    python windows.py
    python jets.py
    python slow.py
    python figures.py

The first four print their results. Compare with the corresponding run logs. The last generates the three figure PDFs silently. The programs replace their own result files. To regenerate the paper run the following twice in a TeX environment with the packages in start.tex.

    pdflatex -interaction=nonstopmode -halt-on-error paper.tex

| Study | What to inspect |
|---|---|
| memory.py | thresholds.csv has the exact attainable patterns and costs.csv the resource budget. The exhaustive graph check allows loops and starts at vertex zero. It illustrates the classical special case. |
| windows.py | windows.csv gives 80 weighted return scores from the 256-site chain. The last column bounds truncation in exact arithmetic, with an output floor at 1e-300. It omits floating point and sampling error. The recoil example is independent. |
| slow.py | Primary exact certificate for Section 17. Standard Python only. Reconstructs each of 30 stream and normal pairs. Computes the 520-digit integer determinant and checks the projected identity on all 90 rows. |
| jets.py | Second exact certificate for Section 20 with different directions. probes.csv lists the full design. All six two-by-two minors per profile are used as equations. The filename refers to testing the first derivative of the response on stress space. The calculation does not require second derivatives of physical fields. |
| figures.py | Regenerates the countdown, window and seam diagrams from the model and the return table. |

For the second certificate the component order is tt, xx, yy, zz, tx, ty, tz, xy, xz, yz. The first output component is fixed to zero. Each of 90 columns represents one derivative coefficient, varying input fastest. The first two columns of minor.csv give original zero-based row and column orders separately. The remaining 89 columns are the selected square submatrix. Its determinant is in determinant.txt. Rank follows from the integer calculation and the explicit nonzero null vector. The normalized singular values are only diagnostics. Neither rank result implies that nature permits the prescribed stress changes.

## Reproduce the formal checks

The Lean files use the pinned version in lean-toolchain and the Mathlib revision in lakefile.toml. Fresh dependency installation may require a network connection. In a shell that supports the following commands, run from the unpacked directory.

    lake update
    lake exe cache get
    lake env lean -o Ladder.olean Ladder.lean
    lake env lean -o Return.olean Return.lean
    lake env lean Threshold.lean
    lake env lean Single.lean
    lake env lean Probe.lean
    lake env lean Tilts.lean

For local imports the current directory must be on LEAN_PATH. If your Lake setup omits it, set it before the commands. In PowerShell use $env:LEAN_PATH = (Get-Location).Path + ";" + $env:LEAN_PATH. In a POSIX shell use export LEAN_PATH=".:$LEAN_PATH". The release and its fresh-copy check used installed Mathlib at the indicated revision and the working directory on this search path.

The six audit logs report 45 named results including 12 retained from the preceding work. They should refer only to standard Lean axioms. Start with Return.same_limit and read the definition of predicts before applying it. Threshold.all_bands works with a scalar ceiling coordinate. Single.endpoint_limit allows threshold equality. The matrix and continuum arguments, aperture estimates, field geometry and physical identification of the inputs are paper proofs. The gravity rank computations are independent exact programs outside Lean.

## Integrity

SHA256SUMS.txt covers every other file in the archive. Check before regeneration. Where GNU coreutils is available use sha256sum -c SHA256SUMS.txt. The release was tested by compiling all six proofs again and rerunning all five calculation and figure programs from fresh source copies. Results on the same installation matched. PDF metadata, numerical roundoff and output line endings may differ on other machines.
