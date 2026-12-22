[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Matter/Calibration.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A falsifiable local count

[Mathematics](Reader.md) · [Formal statement](../../collection/Inside-Matter/Swap.lean) · [Exact count calculation](../../collection/Inside-Matter/calibrate.py) · [Transcript](../../collection/Inside-Matter/calibrate.txt)

This is a proposed test of a **specified source, channel and detector**. No laboratory runs are reported. Confirming the count alone cannot distinguish the programme from ordinary quantum theory, which gives the same result.

## Preparation

Choose distinguishable modes of a proposed irreducible carrier. Prepare two independent neutral pairs in those modes and measure whether one member of the first pair and the opposite member of the second form a singlet. The two unused members are retained or traced out. Do not condition on their final state. The mathematical identity allows an arbitrary incoming wave in place of the first pair. An arrival condition must be resolved independently of the eventual result. Otherwise condition the analysis on a validated acceptance model.

This can test a simulator if the target dimension is hidden from the analyst and the same physical measurement works across the settings. A simulator constructed with a programmed dimension checks implementation. Applying this to fundamental colour would require an independently justified realization of the source and mode selector. The protocol does not presume access to free quarks.

## Three specified alternatives

For ideal independent trials with $p=1/n^2$ and a promise $`n\in\{2,3,4\}`$, use 442 accepted trials with a fixed end point.

| Successes | Choose |
|---:|---:|
| 0–36 | 4 |
| 37–62 | 3 |
| 63–442 | 2 |

Exact binomial sums bound the wrong-choice probabilities by 0.0000012%, 4.876% and 4.513% for true $n=2,3,4$ respectively. The unequal errors reflect the difficulty of distinguishing three from four. This rule is a sufficient design. It always selects a candidate even if every hypothesis is wrong. Use the following test to allow rejection.

## Allow a detector to miss events and allow all candidates to fail

Prespecify three randomly interleaved settings, with $M$ independent launches per setting. Use a known zero signal, an undisturbed pair, and partners from independent pairs. The zero control must exercise the same response as nonsinglets. It requires either a verified negative calibration or a justified dark-count model. In all cases use one binary reading and retain every prespecified trial. Do not tune the settings on test data.

Let $b$ denote the response to zero signal and $b+c$ the response to unit signal. Assume a common affine response with $c\ge0.8$. Before sampling noise, each setting's mean can deviate by at most $d=0.001$ from its ideal response, independently in either direction. These numbers are design assumptions to validate on separate controls. Define

$$
e=\sqrt{\frac{\log 120}{2M}},\quad
R_n=\hat q_{\rm cross}-(1-1/n^2)\hat q_0-\hat q_1/n^2.
$$

Keep every $n$ with $|R_n|\le 2(e+d)$. Report a singleton only if exactly one survives. Report all survivors if the answer is ambiguous and report an incompatible model if none survives. With $M=31{,}466$, the union of the three two-sided Hoeffding tails is at most $6\exp(-2Me^2)=0.05$. On the simultaneous good event the true hypothesis passes. Every other candidate fails since $0.8(1/9-1/16)>4(e+d)$. No independence between candidate tests is required. The conservative bound costs 94,398 launches. The [sample frequencies](../../collection/Inside-Matter/calibrate.txt) are illustrative inputs.

Persistent correlations between launches, cross-talk, untested labels and outcome-dependent acceptance can invalidate the model. A joint measurement on a six-dimensional carrier reads $1/36$ even when three colours are present as a factor. A fitted $n$ is the size of the selected neutral contraction. Identifying the physical group requires independent evidence.

## A separate test of transport

Freeze the calibrated detector. Replace the fresh partner by the returning particle's own partner, with the terminal dynamics of [the reader](Reader.md). This is a different prediction that can fail with the calibration still correct. For error control on both tests jointly allocate the total error in advance, e.g. halve it for each and recompute $\log(6/\alpha)$ in the rate bound. The examples above concern the first test alone.

For an independent comparison using a moving field see the [279-launch design](Dynamic.md). That design compares only two and three colours under a specified preparation and finite Hamiltonian parameters. It uses a different statistic and counts incomplete arrivals.
