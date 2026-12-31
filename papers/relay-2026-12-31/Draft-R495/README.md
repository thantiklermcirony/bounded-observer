# One bit after the guess

**Daniel John Murray · Bounded Observer · R495 · 31 December 2026 · Research draft**

[Overview](../Where-we-stand-R495.md) · [Try the comparison offline](Truth.html) · [Formal scope](Kernels.md) · [Replay log](../R495-replay.txt)

A single persistent qubit serves a sequence of independent sign decisions. Its first answer is correct about 72.36% of the time at best. Without access to the true signs, the best mean accuracy tends to 50%. Reveal each sign after the answer is locked and the optimal long-run mean stays between 68.88208% and 68.88216%. The sign tells the reader which correction to apply to the qubit left in its possession. It carries no information about the next sign. Fresh coherent signals still enter on every turn.

* [Labels](Labels.md) derives the exact decision equation, an attaining instrument, and a comparison across spacings.
* [Certificate](Certificate.md) establishes the global bounds, and explains why a single stationary policy can reach the limiting rate.
* [Device](Device.md) tests the energy-conserving operation and the record conditioning directly. [Code](device.py) · [Results](device.txt)
* [Potential search](fit.py) · [Result](fit.txt) · [Integer proposal](potential.json) · [Rational verifier](certify.py) · [Bounds](certify.txt)
* [Hidden-label control](hidden.py) · [Finite horizons](hidden.txt) · [Earlier proof](../Draft-R494/Rate.md)

For background see Bartlett, Rudolph, Spekkens and Turner on [degradation of a quantum reference](https://arxiv.org/abs/quant-ph/0602069) and Åberg on [catalytic coherence](https://arxiv.org/abs/1304.1060). The protocol here specifies a decision task, timing, retained systems and source of fresh signals. There is no claim to priority or to restoring a catalyst unchanged.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R495 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all four calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
