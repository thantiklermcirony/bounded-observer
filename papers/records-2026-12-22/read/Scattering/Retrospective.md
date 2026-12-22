[All studies](../../ORDER.md) · [Original source](../../collection/Scattering/Retrospective.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What finite readout costs on two recorded sequences

[Guide](README.md) · [Selection, credits and reuse terms](../Adaptation/Replay.md) · [Offline calculation](../../collection/Scattering/replay_scatter.py) · [Output](../../collection/Scattering/replay_scatter.txt)

**Retrospective only.** We had already seen both Delft datasets. At 64 independent readouts per forecast the intermittent source beats a blank forecast on both records. The simple four-pair mean beats both scattering implementations. These scores combine archived inputs with an analytical noise model. No scattering apparatus was tested.

## Same forecasts, different visibility

Reuse the accepted trials and original order from Hensen et al., 4TU.ResearchData, [2015](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31) and [2016](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829). Separate streams by settings and, in 2016, herald class. Start $g=0$ in each stream. Update the exponentially weighted moving average $g\leftarrow 0.6g+0.4xy$ after every pair, including the first four. From pair five onward, **before updating**, use the supplied current $x$ to forecast $y$ by $xg$. Compare with zero and with $x$ times the mean of the preceding four products. Both laboratories' records are combined offline.

In the [ideal scattering calculation](Source.md), the retained parity mean is $Vg$ with $V=(1-r)/(1+r)$. The fixed source uses $r=\sqrt{3/5}$ and $V=4-\sqrt{15}$. The intermittent source uses $r=1/4$, sends with independent probability $32/75$ per slot and otherwise leaves both bits alone. Its retention is $1-(32/75)(1-r^2)=0.6$ and $V=3/5$.

For each forecast independently replay its **entire earlier stream** from blank $M$ times with fresh masks and source choices. Measure one final parity $Z=\pm1$ per copy. Use $x\bar Z/V$ without clipping. This requires neither intermediate measurements nor reuse of a measured state. Averaging over the modeled readout randomness gives
$$
 L_M=L_\infty+\frac{V^{-2}-\overline{g^2}}{M},
 \qquad L_\infty=\overline{(xg-y)^2}.
$$
Here bars on losses and gains average over the scored forecasts. The minimum $M$ is the first integer with $L_M<1$. It concerns expected loss on these fixed records and gives no probability guarantee.

| Data | Scored | Blank | Four-pair mean | Exact weighted mean | Fixed, 64 | Intermittent, 64 | Minimum $M$ fixed / intermittent |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2015 | 229 | 1 | 0.766376 | 0.772973 | 1.733420 | 0.808325 | 271 / 10 |
| 2016 | 268 | 1 | 0.834888 | 0.808416 | 1.769251 | 0.844156 | 321 / 12 |

At 64 copies the two runs would require 14,656 and 17,152 final measurements across 486,464 and 447,680 history slots respectively. Empty intermittent slots count toward those totals. The digital baselines are evaluated directly. This comparison isolates the penalty of estimating a small mean. It supplies no evidence of a quantum forecasting advantage.

## Reproduce offline

From this directory, with the two original ZIP files, run

~~~text
python -B replay_scatter.py ../../work/adapt-bell/data.zip ../../work/adapt-second/data.zip
~~~

The standard-library script reuses both hash-checking parsers and reads only local files. Scores use rational arithmetic with enclosing bounds for $\sqrt{15}$. See the [original data credits](../Adaptation/Replay.md#data-credits) and [4TU.ResearchData terms](https://doi.org/10.4121/resource:terms_of_use). The source archives are separate from the project.
