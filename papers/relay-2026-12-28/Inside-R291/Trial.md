# An endpoint test with a fixed numerical prediction

R291 · Proposed model check · [Couplings](links.csv) · [Integer proof](integer.py) · [Decision rule](trials.py) · [Theory](Width.md)

No hardware or observational data were used. This is a pre-specified design, not a registered or executed experiment. The chosen couplings and calibration tolerances are engineering requirements. We have not established their availability on a particular platform.

## Two chains, one ceiling

Choose a reference angular frequency $g$. Write the physical Hamiltonian in units of $\hbar g$ and time in units of $1/g$. In a 97-state single-excitation sector, set all diagonal entries to zero. Use both symmetric off-diagonal entries on each of the 96 neighboring pairs and zero elsewhere. Launch state zero. Inspect only state 96 at time 115.2. Count success if the excitation is there. Both designs use a spectral width at most two in these units.

| Chain | Nominal endpoint probability |
|---|---:|
| Equally spaced energies, links $\sqrt{j(97-j)}/96$ for $1\le j\le96$ | Below 0.0000014 |
| Retuned, rounded [96-link design](links.csv) | Between 0.9997174452 and 0.9997174453 |

The equally spaced design reaches certainty later, at $48\pi$. This comparison concerns a specific inspection time. It does not imply that every optimized chain resembles ours. The rounded design comes from the simpler compressed grid in [spectral.py](spectral.py) at time per link 1.2, rounding the first 48 couplings down to four decimal places, subtracting 0.0001 and mirroring. The unrounded calculation gives about 99.977%. Use the rounded predictions for the supplied table. The CSV coupling column is an integer numerator. Divide by the denominator in that row.

## What is certified

Strict positivity of the leading determinants of $0.9999 I-H$ follows by the integer tridiagonal recurrence in [integer.py](integer.py). Alternating signs on the basis map $H$ to $-H$, giving a two-sided norm bound. The endpoint amplitude is evaluated by the degree-440 Taylor polynomial with exact rational arithmetic. Its remainder is bounded by $115.2^{441}/441!$ using unitarity in the integral remainder. The [interval](integer.txt) includes that error. The comparison uses an alternating sine series.

Require independent evidence for these allowances before interpreting a test.

- The full generator in the tested sector is stationary and Hermitian. Its difference from the supplied table has absolute row sums at most 0.0001. This includes residual on-site terms after removing a common energy shift and any unintended couplings. The norm difference is at most 0.0001 and width at most two.
- Each inspection is within 0.02 time units. Source error, leakage outside the model and misclassification together change the event probability by at most another 0.0001. This last allowance is a separate assumption about observed performance.

The nominal missed-state norm is below 0.017. The integral difference of the evolutions adds at most $115.2\times0.0001$ to it. Timing adds at most 0.02 since the perturbed generator has norm at most one. Thus the total failure probability is below

$$
 (0.017+0.01152+0.02)^2+0.0001<0.0025 .
$$

## One fixed trial rule

Use separate calibration data. Freeze the preparation, couplings, inspection, readout and sample size before the test. Take 2,000 independent attempts on the rounded design with a common success probability. Treat missing results as misses. Do not discard trials or stop early. If calibration cannot be certified independently or outcomes have uncontrolled dependence, the comparison is inconclusive.

| Misses | Interpretation under this design |
|---|---|
| 0–9 | Reject success at or below 99%. At 99% the probability of this outcome is 0.004837. |
| 10–12 | Neither threshold is crossed. |
| 13 or more | Challenge the combined model and calibration guarantee. At 99.75% this tail has probability 0.001989. |

[Exact binomial sums](trials.txt) give at least 96.83% power for the first threshold if the stated success guarantee holds. Calibration uncertainty is not included in these conditional tails. An optional comparison chain should be reported separately.

A pass would validate implementation of a chosen finite Hamiltonian and its timing prediction. Ordinary unitary quantum mechanics makes the same prediction. Failure would first challenge the joint model of transport, calibration and measurement. A theory-selecting test requires an independently derived restriction on **which** Hamiltonian can exist.
