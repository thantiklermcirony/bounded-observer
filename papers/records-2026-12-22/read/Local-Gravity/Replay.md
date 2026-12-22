[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Replay.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce the local-gravity comparison

[Guide](README.md) · [Verifier](../../collection/Local-Gravity/verify.py) · [Manifest](../../collection/Local-Gravity/SHA256SUMS.txt) · [Previous chapter](../Clock-Tail/Replay.md)

Extract all nine folders together. Open the [interactive comparison](../../collection/Local-Gravity/index.html) offline. In Local-Gravity, with assertions enabled, run

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

The numerical reference uses Python 3.12.14. To recompile the selected algebra use **--lean** with Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e compiled on the Lean search path. To replay earlier calculations and Lean files as well run

    python -B verify.py --lean --previous

The verifier checks the payload manifest, local file links, saved proof reports and exact numerical outputs. The outer manifest excludes its own hash and includes the verifier. Other numerical library versions may change printed floating point results. Review any mismatch.

| Source and saved result | What the check covers |
|---|---|
| [Local.lean](../../collection/Local-Gravity/Local.lean) · [axioms](../../collection/Local-Gravity/Local-log.txt) | 31 algebraic lemmas over reals and integers, including the mixture inequality, moment algebra, excess variance, polynomial phase optimum, noise elimination the one-port gain tolerance, rejection thresholds and exact click-count conversion |
| [leak](../../collection/Local-Gravity/leak.py) · [log](../../collection/Local-Gravity/leak.txt) | Local conservation defect in a mode projection |
| [local](../../collection/Local-Gravity/local.py) · [log](../../collection/Local-Gravity/local.txt) | Outward bounds for preparation discrimination and finite-noise examples |
| [prep](../../collection/Local-Gravity/prep.py) · [log](../../collection/Local-Gravity/prep.txt) | Preparation costs and numerical variational solutions |
| [checks](../../collection/Local-Gravity/checks.py) · [log](../../collection/Local-Gravity/checks.txt) | Independent density integrals, finite oscillator matrices, calibration residuals, receiver noise, reversal, the one-port test with four noise laws and analytic sample-size bounds |
| [power](../../collection/Local-Gravity/power.py) · [log](../../collection/Local-Gravity/power.txt) | Exact binomial sums bracketing the one-bit test under specified probabilities |

The previous eight chapters reported 199 selected Lean statements and 63 calculation replays. With this chapter the archive contains **230 selected statements and 68 replays**. These are verification counts. The field equations, propagation estimates, quantum operator arguments, statistical assumptions and physical realizability are not thereby formally verified. The numerical scripts do not evolve a full quantum spacetime. No new physical data are included.
