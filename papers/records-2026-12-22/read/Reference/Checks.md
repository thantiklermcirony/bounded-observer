[All studies](../../ORDER.md) · [Original source](../../collection/Reference/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Checking the research edition

[Project guide](../00-START.md) · [Overview](README.md) · [Verifier](../../collection/Reference/verify.py) · [Manifest](../../collection/Reference/SHA256SUMS.txt)

Extract the whole archive. From the Reference directory use Python 3.12 with assertions enabled. The calculations use only the standard library. For formal recompilation use Lean 4.37.0-rc2 with Mathlib at 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on LEAN_PATH.

    python -B verify.py
    python -B verify.py --lean
    python -B verify.py --lean --previous

The first checks available checksums, local links, formal logs and the three saved runs. The second recompiles both new Lean files with warnings treated as errors. The third also invokes [the preceding verifier](../Matter/Checks.md) in its default mode. That checks the preceding manifest and repeats that chapter's numeric work. The 47 earlier chapters retain their own procedures. Their entire suites are not rerun by this command. Comparisons of formatted floating-point output can be sensitive to platform differences.

| Material | Scope |
|---|---|
| [Lines.lean](../../collection/Reference/Lines.lean) · [log](../../collection/Reference/Lines-log.txt) | Five statements on finite line cancellation, the absolute sum and the cutoff above six. The character argument and relation to running are on paper. |
| [Trace.lean](../../collection/Reference/Trace.lean) · [log](../../collection/Reference/Trace-log.txt) | Fifteen statements on the reduced determinant sequence, the weak budget and trace thresholds. The hypotheses include the reduction and formulas in the [classification](Classification.md). |
| [weights.py](../../collection/Reference/weights.py) · [output](../../collection/Reference/weights.txt) | Generate ordered signed weights from the alternating cube, delete each axis and sum the indices and charges. Cross-check 500 signed sequences and the two equal-block examples. This finite check supplements the all-size proof. |
| [record.py](../../collection/Reference/record.py) · [output](../../collection/Reference/record.txt) | Two-site probabilities and an independent longer chain using a time-independent Hamiltonian. Compare three time steps. |
| [bounds.py](../../collection/Reference/bounds.py) · [output](../../collection/Reference/bounds.txt) | Reproduce the Higgs projection, width estimates and sensitivity rows from the [explicit inputs](Data.md). No raw events or statistical fit are used. |

The [interactive page](../../collection/Reference/index.html) works offline. The displayed probabilities and peaks were compared with the two-state formula for five charges at each of 201 slider settings. To repeat this visual check by hand, choose charge 1 and time π. The result is 100%. At time 2π it returns to zero. For charge −5 the maximum over time is 0.173310%, independent of the slider.

All 20 statements in the new Lean logs depend only on standard axioms. The classification as a whole, the model of the source, the loop-amplitude argument and the experimental interpretation are not formalized in Lean. The archive preserves the previous edition byte for byte at the level of individual files. The new manifest lists every other member.
