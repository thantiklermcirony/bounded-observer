# Could a single timing error explain the six-qubit transfer?

**The excitation reached the far end. A single error in the transfer time cannot explain the reported population at both ends.** This check on the transport part of R141 uses two populations measured at the same setting.

Roy and colleagues drove five couplers between six superconducting qubits. Their effective exchange strengths were set to $\pi\sqrt{n(6-n)}/(2\tau)$ for $n=1,\ldots,5$ with $\tau=640$ ns. This matches R141 with $L=5$ and $J/L=\pi/(2\tau)$ in angular frequency units. The drives were tuned using measured populations, so agreement at the chosen time is partly built into the calibration. [Roy et al., Eq. 5](https://arxiv.org/pdf/2405.19408v2#page=2) and [Methods, Fig. 5](https://arxiv.org/pdf/2405.19408v2#page=7).

## A check that leaves the clock free

Take one excitation initially on qubit 1. The ideal chain is a spin-$`5/2`$ rotation, equivalently five identical two-state rotations in their symmetric subspace. The probability of moving $j$ links is binomial with $p=\sin^2(\pi t/(2\tau))$. Allow a survival fraction $0\le s\le1$ common to all sites. Then the near and far populations satisfy

$$
N=s(1-p)^5,\qquad F=sp^5,\qquad N^{1/5}+F^{1/5}=s^{1/5}\le1.
$$

This holds at **every** fixed time and for any common rescaling of all five couplings.

| At the programmed transfer time | Near, qubit 1 | Far, qubit 6 |
|---|---:|---:|
| Approximate measured population | 7/80 | 55/80 |
| Equivalent distance from the nearest ideal peak at nominal coupling | at least about 367 ns | at most 111 ns |

The two fifth roots sum to about **1.54**. Even lowering each measured bar by three pixels and increasing the full scale by two gives **1.46**. Under that sensitivity check the far population permits at most 0.0000051 at the near end, where the figure still gives at least 0.048. The pixel allowance tests reading precision only. There is no statistical confidence interval here.

**How to reproduce.** Use the solid green bars in [Fig. 2a(iii), page 4 of the authors’ v2 PDF](https://arxiv.org/pdf/2405.19408v2#page=4). The black outlines are simulations. In the 2102 × 930 figure image, counting from zero at top left, the baseline and unit level are near rows 297 and 217. The first green pixels at columns 110 and 301 are near rows 290 and 242. Run `python -B check.py` to repeat the arithmetic in [check.txt](check.txt) offline.

## What remains open

The discrepancy concerns a pure starting excitation, a single rotation angle, uniform loss and faithful population estimates taken together. In fact the starting panel already shows a nonzero red bar on qubit 5 alongside the prepared qubit 1. That makes preparation and readout important alternatives to any explanation in terms of transport. [Fig. 2a(i)](https://arxiv.org/pdf/2405.19408v2#page=4). A distribution of timing errors or changes in relative couplings can also evade the bound. The authors discuss measurement correction and dispersion. [Device and readout](https://arxiv.org/pdf/2405.19408v2#page=2) and [single-excitation results](https://arxiv.org/pdf/2405.19408v2#page=3).

This driven experiment tests the exchange profile. It leaves autonomous operation and reversible memory writing untested. A useful next comparison would record both endpoints and the initial populations for each shot block, with an independent drive calibration and a separate check that the written record can be undone.
