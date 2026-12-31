# What if the reader has to obey the clock’s laws?

**Daniel John Murray · Bounded Observer · R490 · 31 December 2026 · Research draft**

[Start here](../Where-we-stand-R490.md) · [Try the reference](Reader.html) · [Replay log](../R490-replay.txt) · [Formal scope](Kernels.md)

Two orthogonal records are easy to tell apart with unrestricted questions. If the reader and system must conserve their combined energy, a finite independent reference can face an absolute limit. In the four-site clock, even an arbitrarily long single ladder cannot reach 95% success. Two appropriately matched spacings can exceed 98%.

| Question | Reasoning | Calculation |
|---|---|---|
| Which comparisons are possible with a reference? | [Exact contrast and spacing restriction](Main.md) | [Sector and integer checks](reference.py) · [Output](reference.txt) |
| Can we recover a resource exponent without a length scale for space? | [The first nonzero mixed moment](Span.md) | [Irrational energy construction](irrational.py) · [Output](irrational.txt) |
| Why can one reference never catch up? | [Sharp eleven-column maximum and required levels](Grid.md) | [Two-spacing calculation](fourier.py) · [Output](fourier.txt) |

These are results under specified quantum dynamics, conservation and measurement access. The idealized reference is consumed if necessary. The proofs provide no general cost for preparing, stabilizing or resetting it. Neither the observer law nor this construction selects the physical Hamiltonian of our universe.

## Replay in a trusted working copy

Extract the full archive keeping the directories together. In Draft-R490 run `python -B verify.py` with assertions enabled to check [digests](SHA256SUMS.txt), internal document links and axiom reports. Run `python -B verify.py --numeric` to reproduce all three calculation transcripts. The recorded environment used Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2 and one BLAS thread. The scripts use only synthetic data. The HTML page needs no network access.

Add `--lean PATH_TO_PREPARED_FORMAL` for recompilation in a temporary directory. The verifier uses the [project pin](../Draft-R452/README.md), Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. These modules import Mathlib. The additional original-source digest check maintains consistency with the research set. Append `--compare` with leanexport, con-leche and con-ron available in that toolchain to repeat export comparisons and the negative control. Read [what was verified](Kernels.md) before interpreting the results.
