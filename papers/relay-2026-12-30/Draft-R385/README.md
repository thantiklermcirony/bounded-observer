# One answer in one place

**Daniel John Murray · Bounded Observer · R385 · Local research supplement**

[Read the argument](Local.md) · [Field access](../Draft-R384/Scale.md) · [Illustrated background](../Draft-R383/Record.pdf)

The previous measurement had readers scattered across a field. They started already coordinated and the result was the product of all their signs. This study counts the time for a different instrument to build the needed correlations from separate parts and return a single bit to one site. Under the stated channel and speed budgets we get matching powers for how the earliest possible readout depends on the number of sensors and the field preparation.

The construction is autonomous after launch. Its finite clocks start in step, have large internal energy ranges and encode the schedule in their couplings. The medium is supplied in a specified equilibrium state. Neither the optimal clock budget nor the physical origin of that preparation has been derived.

[Five selected Lean implications](Local.lean) · [Axiom report](Local-log.txt) · [Checks](local.py) · [Output](local.txt) · [Verifier](verify.py) · [Hashes](SHA256SUMS.txt)

Keep Draft-R383 and Draft-R384 alongside this folder. Use the environment in the [R383 guide](../Draft-R383/README.md). Run the following commands inside this folder.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

The formal checks cover the exposure threshold, spatial and contact time implications, upper resource tradeoff, a scalar clock error bound and separation of output probabilities. The physical assumptions, propagation estimate, operator construction and field bounds are written mathematics. The numerical comparisons are synthetic. They include exact small clock and control evolutions and evaluations of large-system bounds. No laboratory trials or independent review are claimed.
