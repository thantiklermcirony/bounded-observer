[All studies](../../ORDER.md) · [Original source](../../collection/Whole/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How to check the synthesis

[Start here](README.md) · [Technical argument](Argument.md) · [Try the forecast](../../collection/Whole/index.html) · [Checksums](../../collection/Whole/SHA256SUMS.txt)

The archive contains this synthesis and the previous 37 research folders. Extract them together and enter the Whole directory. The illustration works offline. The previous archive is preserved byte for byte at the level of its individual files. The separate exploratory notes about preparing correlations are outside this synthesis.

## Reproduction

The tested environment used Python 3.12.14 with assertions enabled and python-flint 0.9.0.

    python -m pip install python-flint==0.9.0
    python -B verify.py

[The verifier](../../collection/Whole/verify.py) checks the archived file digests except the current manifest, local link targets, all [numerical results](../../collection/Whole/check.txt) and every entry in the offline reader. To print the numerical results alone run the following command.

    python -B check.py

[The calculation](../../collection/Whole/check.py) uses 128-bit real ball arithmetic. Each quoted strict bound is asserted on an enclosure. Printed numbers are rounded for display. The phase integrals are bounded on 65,536 equal log intervals by putting the numerator at the left endpoint and denominator at the right for a lower bound, reversing them for the upper bound. Both positive quantities increase. The table sums are enclosed before taking their log and assigning a code. No numerical integration of a trillion oscillations is required.

The quantizer takes the logarithm of the ratio between present and calibrated initial energy. Clipping to the calibrated interval precedes binning. For the demonstration the slider directly selects the logarithm in hundredths of a decade from 0 to −17.09. The upper expansion displayed leaves enough room for the full doubling even with the allowed model error. The nominal forecast in the paper uses the unrounded output represented by the time code. The screen rounds the two ends of the interval outwards. Units are defined by the model and the predicted times describe the simulated history.

## Strength of the evidence

- The inverse classification and the energy inequalities are written arguments. The checks certify their numerical evaluations. They do not formalize the physics or the derivations in Lean.
- The leading rapid phase approximation has no general finite-mass guarantee for inhomogeneous motion here. The homogeneous bound uses the unaveraged equations. The predictor uses the stated homogeneous initial condition, ideal local input, calibration and supplied background parameters. In particular the expansion law used to construct its table is prior knowledge.
- This synthesis adds no new observation. Previous data analyses retain their original scope and caveats. [Chapter 37](../Forest/Checks.md) gives the separate replay route, data attribution and instructions for its earlier dependencies. The package includes previously archived Lean sources and logs. Its default synthesis check does not rerun prior chapters.
