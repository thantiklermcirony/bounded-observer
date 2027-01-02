# R570 · How many records can an observer write using one sample?

Imagine turning a small object to send a message. You can turn the whole object but cannot reach into it and label each part. How many orientations can the next reader tell apart? And how much already initialized quantum memory could the same object supply instead?

**[D] Under the collective access and fluctuation assumptions of [Scale](Scale.md), the two counts agree up to constant factors at fixed error.** A feature smaller than the fluctuations stops adding a growing factor to the count. A well-separated feature contributes the square of its separation in fluctuation units. This compares two alternative uses of one sample.

## From the counting result to a clock

1. [Scale](Scale.md) proves the comparison for a number-preserving Gaussian input with fixed internal dimension. [Hand](Hand.md) and [Site](Site.md) check the model assumptions on the baseline open sequence. With four internal components and $q^2$ paired colors, the two capacities in bits are each $8\log_2 q+O(1)$. Access to the invariant line alone also gives two exactly initialized qubits.
2. [Control](Control.md) asks which transformations are available. [Quiet](Quiet.md) and [Purity](Purity.md) give different access budgets. [GateBands](GateBands.md) separates eight groups of modes with a spectral test. These extra permissions matter.
3. [Table](Table.md) compresses a routing program from [R569](../Draft-R569/README.md). [Clock](Clock.md) fits its live records and logical timing index into the eight groups at sufficiently large size. The couplings, input and controlled trips are supplied. The bound counts live space and excludes the cost of building the machine.
4. The last part of [Clock](Clock.md) gives two dynamics with identical unmarked returns. Deliberately changing one record can distinguish them. A successful count leaves a selection problem for the actual interaction.

## Independent checks

[Capacity.lean](Capacity.lean) and its [compiler output](Capacity-log.txt) cover eleven supporting identities and inequalities. The general counting argument, model estimates and physical interpretation remain written arguments. Finite examples cannot establish the asymptotic result.

| Check | Code | Saved output |
| --- | --- | --- |
| Collective dimensions | [scale.py](scale.py) | [scale.txt](scale.txt) |
| Mean and fluctuations | [hand.py](hand.py) | [hand.txt](hand.txt) |
| Spectral separation | [bands.py](bands.py) | [bands.txt](bands.txt) |
| Program and altered record | [control.py](control.py) | [control.txt](control.txt) |
| Compressed addresses | [table.py](table.py) | [table.txt](table.txt) |
| Restricted control | [quiet.py](quiet.py) | [quiet.txt](quiet.txt) |
| Calibrated modes | [purity.py](purity.py) | [purity.txt](purity.txt) |

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt). Run with Python assertions enabled. In a compatible Mathlib project use the absolute path to the verifier.

~~~text
python -B verify.py
lake env python -B /path/to/Draft-R570/verify.py --strict --lean
~~~

Strict mode compares floating text too. The reference setup uses Python 3.11.9, NumPy 2.3.3, SciPy 1.16.2, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e.
