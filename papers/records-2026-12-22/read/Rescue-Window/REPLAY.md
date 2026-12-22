[All studies](../../ORDER.md) · [Original source](../../collection/Rescue-Window/REPLAY.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduction guide

This local archive contains two sibling directories. Open Rescue-Window/index.html to explore the forecasts offline. The Markdown files have the equations. The companion Observer-Viability directory contains the independent gravity result.

## Numerical checks

From the Rescue-Window directory use Python 3.10 or newer with assertions enabled. The calculations use only the standard library.

    python -B test_forecast.py
    python -B ../Observer-Viability/relay.py

Compare with results.txt and ../Observer-Viability/relay.txt. Roundoff may change the last digits. The noisy rows use a fixed seed, independent additive Gaussian delay errors and exactly known rates. The code distinguishes input durations from observed recovery delays. The synthetic tests calculate the latter by time stepping and numerical quadrature. A fifth time is withheld from the four-point reconstruction. The two-level test uses independent finite swap and rotation operations. None of these readouts came from laboratory hardware.

## Lean sources

The included pinned-sources.zip contains the two relevant formal libraries, the FromTheLaw source and licence files from [public commit c6bf12f](https://github.com/thantiklermcirony/bounded-observer/tree/c6bf12fe34bd38f21261844b8117775915718c28). The tracked local tree and that commit both have tree ID b659024d223d5f4131876b93aad2fb38259b7615. The pinned source archive excludes the new research. Lean, Lake, Mathlib and dependency binaries are not included.

A convenient clean replay uses one working copy. Unpack the pinned source archive separately. In that copy, enter papers/one-law-2026-12-17/formal. The lean-toolchain selects Lean 4.37.0-rc2, and Mathlib is pinned to 6ab08a033f29692d52a38863426c26b85ddbd89e. Prepare the dependencies with Lake and run the commands below. Network access may be needed for package and cache downloads.

    lake exe cache get
    lake build InsideKernel

Into this same working directory copy the top-level pinned formal/BoundedObserver directory, formal/BoundedObserver.lean and formal/RescueWindow.lean. Preserve the existing InsideKernel Lake files. Copy papers/from-inside-2026-12-17/formal/FromInside/FromTheLaw.lean into a FromInside subdirectory. Copy rebuild.py and all six additional Lean files from the two result directories into the working directory. The output directory for rebuild.py must be an absolute directory on the Lean search path. The current working directory, expressed as an absolute path, works. In PowerShell for example

    $here = (Get-Location).Path
    $env:LEAN_PATH = $here + [IO.Path]::PathSeparator + $env:LEAN_PATH
    lake env python -B rebuild.py "$here"
    lake env lean -o FromInside/FromTheLaw.olean FromInside/FromTheLaw.lean
    lake env lean -DwarningAsError=true -o SharedRecord.olean SharedRecord.lean
    lake env lean -DwarningAsError=true Example.lean
    lake env lean -DwarningAsError=true FourReturns.lean
    lake env lean -DwarningAsError=true AffineFold.lean
    lake env lean -DwarningAsError=true History.lean
    lake env lean -DwarningAsError=true Relay.lean

The recursive builder compiles RescueWindow and every import of the pinned BoundedObserver entry point in dependency order. It writes per-module logs. All 19 compiled here with warnings treated as errors. RescueWindow-log.txt has 150 declarations and BoundedObserver.Audit-log.txt has 170. Four require no axioms, all others use only propext, Classical.choice and Quot.sound. Check the distinct names rather than adding these counts to the numbers from other project audits.

I used an existing matching Lean and Mathlib installation and compiled the 19 modules from source. For InsideKernel I used prebuilt objects from a matching source copy. I compiled FromTheLaw anew with its original linter warnings. The six new sources compiled separately with warnings treated as errors. Each printed axiom report is included. These logs check mathematical statements as written. They do not check scientific applicability. The larger ceiling argument, the continuous physical implementation, empirical design, hidden-region construction and smooth spatial extension are written mathematics or computational checks, as identified in the notes.

## Geometry extension

The subdirectory Commands adds the interactive geometry comparison, qubit and wave calculations, secondary analysis of trapped-ion records and five further Lean sources. In the working directory from the previous section add those five sources. Reuse the same search path.

    lake env lean -DwarningAsError=true -o Delayed.olean Delayed.lean
    lake env lean -DwarningAsError=true -o Questions.olean Questions.lean
    lake env lean -DwarningAsError=true -o FilterGeometry.olean FilterGeometry.lean
    lake env lean -DwarningAsError=true -o Tree.olean Tree.lean
    lake env lean -DwarningAsError=true -o ReadBudget.olean ReadBudget.lean

Run the remaining calculations in [Commands](Commands/README.md) using the instructions there. The six external ion records require a download and are checked against fixed identifiers.

The [exchange study](Exchange/README.md) includes separate instructions for two additional Lean files, the particle records, and the numerical checks.

## Integrity

SHA256SUMS.txt in Rescue-Window lists both sibling directories relative to their parent, excluding the checksum list itself. The outer ZIP is a local research package. No pasted referee report, account data or unpublished manuscript has been copied into the archive.
