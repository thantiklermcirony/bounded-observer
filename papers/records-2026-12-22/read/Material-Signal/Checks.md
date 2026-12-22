[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 23

[Chapter guide](README.md) · [Verifier](../../collection/Material-Signal/verify.py) · [Manifest](../../collection/Material-Signal/SHA256SUMS.txt) · [Previous edition](../Clock-Network/Checks.md)

Extract all 23 folders together. In Material-Signal run with assertions enabled. The checked installation used Python 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For Lean use version 4.37.0-rc2 with compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

    python -B verify.py --lean

For an optional recursive run of all preceding chapters, allow several gigabytes for older simulations.

    python -B verify.py --lean --previous

Packaging compares all 759 earlier entries byte for byte with Bounded-Observer-Clock-Network.zip, SHA-256 4ec9d914e831ce4b196e3c351faa9eba1209a623a358c9fb7407fcd8955395d4. The chapter verifier checks the full manifest, local document links in this chapter, the proof log, the following seven outputs, all 2,224 embedded numerical entries of the [interactive figure](../../collection/Material-Signal/index.html) and its 102 reconstructions. Earlier files are checked by content unless the recursive option is given. No external data download is required. Printed floating-point digits may vary with operating system or numerical library.

| Calculation and saved output | Scope |
|---|---|
| [pulse.py](../../collection/Material-Signal/pulse.py) · [log](../../collection/Material-Signal/pulse.txt) | Clock windows and lower bounds on the linear drive, tail, charge and final reading. |
| [gauge.py](../../collection/Material-Signal/gauge.py) · [log](../../collection/Material-Signal/gauge.txt) | Ten sets of rational metric values and derivatives. Compares 160 Ricci components and 40 gauge identities. |
| [latch.py](../../collection/Material-Signal/latch.py) · [log](../../collection/Material-Signal/latch.txt) | Rational margins for the sound pulse and numerical checks of the reduced write and copy dynamics. |
| [resolution.py](../../collection/Material-Signal/resolution.py) · [log](../../collection/Material-Signal/resolution.txt) | Exact weak-signal bounds and truncated sums for the spherical aperture limit. |
| [quantum.py](../../collection/Material-Signal/quantum.py) · [log](../../collection/Material-Signal/quantum.txt) | Expanding and flat signal bounds, required momentum energy, fluctuations and switching cost. |
| [tidal.py](../../collection/Material-Signal/tidal.py) · [log](../../collection/Material-Signal/tidal.txt) | Spline integrals, rejected oscillator, time samples, memory, energy and decision margins. |
| [polarization.py](../../collection/Material-Signal/polarization.py) · [log](../../collection/Material-Signal/polarization.txt) | Probe rotations, exact alternative mixtures, spline checks using the integration routine from tidal, cancellations and noise budgets. |

[MaterialSignal.lean](../../collection/Material-Signal/MaterialSignal.lean) · [Dependency log](../../collection/Material-Signal/MaterialSignal-log.txt)

Lean checks 35 selected statements with warnings treated as errors. They include the launch constraint, damping and sign inequalities, variance algebra, polynomial coefficient elimination, angular identities, four-distance cancellation and uniqueness of the three fitted weights. The earlier 22 chapters contain 569 recorded statements. These counts do not measure empirical support.

The continuum field equations, stability and regularity estimates, quantum covariance limits, physical interpretation of detectors, and validity of the vacuum and spacetime assumptions remain written arguments or model inputs. The checks do not certify them. The interactive controls were also exercised for 101 mixtures, the vector control, 301 radii and all seven buttons. None of the examples are data from a physical experiment.
