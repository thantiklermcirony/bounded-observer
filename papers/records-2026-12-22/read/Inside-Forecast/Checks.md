[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Forecast/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How to verify the internal forecast

[Guide](README.md) · [Technical paper](Forecast.md) · [Field realization](Carrier.md) · [Verifier](../../collection/Inside-Forecast/verify.py) · [Manifest](../../collection/Inside-Forecast/SHA256SUMS.txt)

Extract the directories together. Inside Inside-Forecast, with Python 3.12.14 and assertions enabled, run

    python -m pip install python-flint==0.9.0
    python -B verify.py

This checks the archived hashes except for this edition's outer manifest, local link targets, saved axiom reports, both sets of interval calculations and all seven sets of numbers displayed offline. The calculation reuses constants in [Whole](../../collection/Whole/check.py). The optional extended replay is

    python -B verify.py --lean --previous

The tested environment has Lean 4.37.0-rc2 with Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path. The Lean option recompiles the two new files with warnings as errors and compares their printed dependencies. The previous option runs [the preceding synthesis check](../Whole/Checks.md). The older research folders retain their own instructions. No earlier publication or file is changed by this work.

## What each part establishes

| Evidence | Scope |
|---|---|
| [Forecast.lean](../../collection/Inside-Forecast/Forecast.lean) and [eight dependency reports](../../collection/Inside-Forecast/Forecast-log.txt) | Transfer between expansion and time error, effect of reversing the rate, accumulated drive and integrating-factor comparison. |
| [Barrier.lean](../../collection/Inside-Forecast/Barrier.lean) and [nine reports](../../collection/Inside-Forecast/Barrier-log.txt) | Conditional work and loss inequalities, exclusion of crossing, positive-speed crossing and the shortfall after reversal. |
| [Meter calculation](../../collection/Inside-Forecast/certificate.py) and [output](../../collection/Inside-Forecast/certificate.txt) | Energy and expansion bounds, all-time calibration on the indicated interval, recovery after a single sign reversal, and the constant-drive control. The row index after each label counts half-doublings. For the restart bounds allow one extra doubling to cover an arbitrary reversal time. |
| [Decision calculation](../../collection/Inside-Forecast/action.py) and [output](../../collection/Inside-Forecast/action.txt) | Entry and fixed-time enclosures for six initial histories, bounds for a seventh comparison reversing the later start at the decision, and the energy inequalities. The first range in each same row is the coordinate Q. In an edge row it is elapsed time. The forecast and realized interval are the next two pairs. |
| [Interactive comparison](../../collection/Inside-Forecast/index.html) | A schematic of the outcomes with the calculated enclosures rounded outwards. The script displays the cases. It does not integrate a new solution in the browser. |

The sources use real ball arithmetic at 128 bits for scalar estimates. Endpoint estimates are enclosed with a small printing allowance in the prose. The integrated dynamics, conservation identities and the physical interpretation are written arguments. No proof assistant has checked the full field reduction, every line of the interval code, or the claim that the model describes nature. There is no human or animal experiment or new astronomical measurement in this edition.
