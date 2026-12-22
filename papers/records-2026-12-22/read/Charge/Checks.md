[All studies](../../ORDER.md) · [Original source](../../collection/Charge/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproducing the finite charge test

[Guide](README.md) · [Derivation](Selection.md) · [Verifier](../../collection/Charge/verify.py) · [Checksums](../../collection/Charge/SHA256SUMS.txt)

Extract the folders together and enter Charge. The [interactive comparison](../../collection/Charge/index.html) runs locally with no network access. To reproduce the arithmetic use Python 3.12 with assertions enabled. The versions tested here were

    python -m pip install numpy==2.3.5 scipy==1.17.0 python-flint==0.9.0
    python -B verify.py

For the preceding chapter's checks also install mpmath 1.3.0. The formal verification uses Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies on the Lean search path.

    python -B verify.py --lean --previous

| Material | What the checks establish |
|---|---|
| [finite.py](../../collection/Charge/finite.py) · [output](../../collection/Charge/finite.txt) | Checks the proposed finite levels and the independent lower bound at 36 even charges, a calibration sensitivity range and two additional phase changes. The separate numerical root proposals are checked with 104-bit ball arithmetic. Displayed centers in this file enclose values to the stated absolute tolerance for the specified model inputs. |
| [gaps.py](../../collection/Charge/gaps.py) · [output](../../collection/Charge/gaps.txt) | Decimal arithmetic on a small published table and two published vacuum inputs. The [source transcription](Evidence.md) is explicit and requires separate checking against the originals. |
| [Twist.lean](../../collection/Charge/Twist.lean) · [log](../../collection/Charge/Twist-log.txt) | Five results on taking logarithms, the strict secant inequalities and optimal twist, conditional on the operator estimate. |
| [Charge.lean](../../collection/Charge/Charge.lean) · [log](../../collection/Charge/Charge-log.txt) | Eight results on the finite charge comparison, error bars and inverse deficit estimates, conditional on the specified sums and inequalities. |

No formal proof covers the physical validity of matching the candidate levels to the spin lattice. The operator comparison, compression theorem, analytic assumptions and uniform limits are set out in [the paper](Selection.md). The numerical enclosures concern solutions of the equations actually specified. They supply no bound on truncation, cutoff or state identification errors.

The verifier checks local link destinations in this chapter, the archive manifest when present, recorded formal axiom outputs, the two numerical files and the chart data. The Lean option recompiles with warnings treated as errors. The previous option runs the earlier scattering verifier on its default settings. All older chapters are preserved in the archive. Their experimental inputs and full checks remain documented in the corresponding folders.
