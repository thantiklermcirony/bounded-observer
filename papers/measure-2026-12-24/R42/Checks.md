# Independent checking guide

[Paper](Shared-law.pdf) · [Source](Paper.tex) · [Guide](README.md) · [Interactive display](index.html)

## Short route to a refutation

- Pages 3–5. Write out the four conditional operations on the hidden qubits. Check the fresh channel on matrix units and the two paths to the minus sign. Repeat with the middle replacement. Changing the hidden state can spoil fresh equality.
- Pages 6–10. Try to introduce transitions despite full support, or a frequency outside the two surviving lines. The one-time interval argument needs the **operator** finish. The three-time spectral weights need stationarity for positivity. The two-time proof needs neither. The extra bit identifies shared support only under strict pairwise qubit terms.
- Page 11. Expand both sides of the density matrix through any intervening accessible map. All terms through degree three have the same trace in both classes. The fourth-order coefficient is fixed at two half waits. The optimization allows one intermediate intervention, a fixed duration on either side, and no selection of successful trials.
- Pages 12–14. Check the two sign-face sums, spectator constraint on double flips, the sole possible nonorthogonal partner in the diagonal case and the independent 28-entry table. A fixed classical label may still be correlated with data. Arbitrary dynamics with classical memory form a larger class.
- Pages 15–17. The examples exactly on both thresholds preserve the full finish. The two-frequency and high-frequency examples are separate tests. Error control in the twelve-trial calculation is an **input**. Its numerical value is no estimate of hardware noise.

## Evidence inventory

| Lean source | Statements | Scope | Report |
|---|---:|---|---|
| [Reuse](Reuse.lean) | 8 | Face budget, affine cancellation, positivity, order algebra, a related moment identity, Hermitian splitting | [Report](Reuse-log.txt) |
| [Stops](Stops.lean) | 5 | Vanishing weighted variance, time folding, irrationality, interpolation | [Report](Stops-log.txt) |
| [Window](Window.lean) | 7 | Spectral inequalities, no alias in an interval, exact clock table and witnesses | [Report](Window-log.txt) |
| [Adaptive](Adaptive.lean) | 5 | Probability and equal-split inequalities, Hermitian cancellation | [Report](Adaptive-log.txt) |

These are 25 supporting statements. The quantum reductions, spectral reconstruction, support identification, adaptive expansion, locality proof and statistical interpretation are written mathematics. A full formal proof is still outstanding.

| Program | Checks | Saved output |
|---|---|---|
| [motion.py](motion.py) | Filtered intervention, three families at 90 sampled parameter settings, comparison with the explicit fresh channel | [Transcript](motion.txt) |
| [control.py](control.py) | Full five-qubit models, channel matrices, pulse, misalignment, two-time match and high-frequency alternatives | [Transcript](control.txt) |
| [window.py](window.py) | 5/2 and 3 thresholds, independent clock scoring, illustrative error tail | [Transcript](window.txt) |
| [adaptive.py](adaptive.py) | 49 time pairs, 72 random coherent intermediate strategies with references up to dimension four | [Transcript](adaptive.txt) |

## Reproduce from a clean extraction

Use Python 3.12. The first command requires only the standard library. The second adds NumPy. The third adds Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH.

```
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
```

The [verifier](verify.py) compares the entire inventory against [checksums](SHA256SUMS.txt), checks local guide links, theorem lists and audit lines, and compares new numerical output with the saved transcripts. Full mode recompiles each module in a temporary directory and compares its axiom reports. Scripts require assertions enabled. No network or hardware is used.

The [typesetter](build.py) takes [Paper.tex](Paper.tex) and requires pdfLaTeX with Latin Modern, ReportLab and pypdf. Run `python -B build.py` to create a fresh PDF one level above the checked directory. PDF metadata can vary. The [demonstration](index.html) runs locally in a browser without external dependencies. It plots analytic probabilities. Rebuilds and numerical sweeps cannot substitute for independent review.
