# What can you infer without reading the time?

**Daniel John Murray · The Bounded Observer · R418 · 30 December 2026 · Research for review**

[Open the interactive experiment](index.html) · [Programme overview](../Where-we-stand-R418.md) · [R417](../Draft-R417/README.md) · [Check receipt](../R418-replay.txt)

Four candidate clocks give the same probability of returning to the prepared state at every duration. R417 distinguished two of them by reversing a sign midway. This study removes the halfway switch. Under a calibrated static interaction, all four can be distinguished even when the experimenter never records a single waiting time.

**Try this first.** In the [interactive comparison](index.html) select **Wait only** and change the time. Then select **Reverse midway**. Two predictions separate, each with its mirror still beside it. Select **Fixed bias**. The mirrors now separate too. Reversing the bias exchanges the mirrors. **Compare copies** shows what happens when all copies share a wait. The display uses finite-matrix predictions. [Check its data](lab.py) · [Output](lab.txt).

## Three ways to read the result

| What is available? | What can be recovered? | What the observer has to supply |
|---|---|---|
| [Two timed return curves](Static.md) | The spectrum and weights seen by the prepared state, up to translation. The worst-case derivative threshold is sharp. | Repeatable preparation, timing and a known signed bias on that state. |
| [Independent random stops](Stops.md) | Two sets of mean failure probabilities determine the same visible distribution. A finite exact stopping rule detects when all nonzero gaps have been found, with no prior size or width cap. | A calibrated family of independent exponential triggers and exact probabilities. |
| [Independently dephased copies](Blind.md) | At fixed visible size, cycle scores at finitely many bias settings determine the same distribution without recording durations. A variant uses only one order of collective comparison. | A signed control and fresh independent copies. A common unknown wait makes every cycle score one. |

The protocols differ. The first uses a timed readout. The second assumes the statistics of the stop. The third compares copies collectively after dephasing. No protocol identifies levels orthogonal to the probe or the absolute energy origin. No control is assumed to be free.

## What could actually be tested?

[Four fixed hypotheses](Settings.md) gives two trial designs with explicit error allowances, decision thresholds and failure conditions. In the shorter protocol, 220 fresh binary trials distinguish four particular spectra with worst-case error below 0.87% under the stated bounds. In the broad randomized protocol, 6,000 trials reduce that bound below 0.74%. These are prospective calculations. No trials have been run.

[A physical midpoint](Internal.md) is a different answer to the original question. A fixed nearest-neighbour controller can approximate the switched R417 experiment with endpoint amplitude error of order one over clock size at fixed duration. The required coupling strength grows with size. A final time and preparation are still needed.

## Reproduce the work

| Calculation | Sources and outputs |
|---|---|
| Static bias, inversion and late first difference | [Code](static.py) · [225 spectra and 19 path pairs](static.txt) |
| Exact stopping rule without a size input | [Code](randomstop.py) · [13 reconstructions](randomstop.txt) |
| Copy protocol using the full set of cycle orders | [Code](blind.py) · [34 reconstructions](blind.txt) |
| Single cycle order with a size bound | [Code](single.py) · [13 reconstructions](single.txt) |
| Independent and shared histories | [Code](dephase.py) · [Output](dephase.txt) |
| Four-candidate error guarantees | [Code](settings.py) · [Output](settings.txt) |
| One static clock with a central coupling | [Code](internal.py) · [Output](internal.txt) |
| Interactive comparison | [Code](lab.py) · [Output](lab.txt) |

[Bias.lean](Bias.lean) checks the centered second action, fourth moment and two scalar inversions. [Compiler](Bias-log.txt). [Stops.lean](Stops.lean) checks three finite-sum steps in the stopping rule. [Compiler](Stops-log.txt). The full reconstruction theorems, asymptotic reasoning and physical interpretations are written arguments. The controls use standard quantum mechanics. No distinction from standard quantum theory is claimed.

Run `python -B verify.py --numeric` from this directory with Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Add `--lean PATH_TO_PREPARED_FORMAL` for the built [One Law environment](https://github.com/thantiklermcirony/bounded-observer/tree/813471b14a834754a7b7d99a76dc447299d975b3/papers/one-law-2026-12-17/formal). Preserve the relative locations of R417, this study, its overview and receipt. [Verifier](verify.py) · [Checksums](SHA256SUMS.txt).
