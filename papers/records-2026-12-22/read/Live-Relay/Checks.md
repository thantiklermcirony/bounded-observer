[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 14

[Guide](README.md) · [Verifier](../../collection/Live-Relay/verify.py) · [File hashes](../../collection/Live-Relay/SHA256SUMS.txt) · [Prior checks](../Reading-Law/Checks.md)

Extract all fourteen folders together. In Live-Relay use Python 3.12 with NumPy and SciPy. The original environment used Python 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

For a fresh compilation put Lean 4.37.0-rc2 and compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the search path.

    python -B verify.py --lean

To run earlier checks as well, allow several gigabytes and run

    python -B verify.py --lean --previous

The release comparison preserves all 491 items of the [preceding edition](../Reading-Law/README.md) byte for byte against its archive with SHA-256 2ad6b18c3f06e5c684b67160f5308beaec3528d4863d19b6a26e9ac9edabe18a. After extraction the chapter verifier checks all listed hashes except the outer manifest itself, chapter 14 local link targets, its axiom report, and its ten calculations against the saved logs. Floating-point output may vary across platforms.

## Numerical and algebraic checks

| Source and output | Scope |
|---|---|
| [Transport](../../collection/Live-Relay/transport.py) · [log](../../collection/Live-Relay/transport.txt) | Delayed light rays in a homogeneous background, endpoint identities and an alternative geometry. |
| [Finite completion](../../collection/Live-Relay/finite.py) · [log](../../collection/Live-Relay/finite.txt) | Smooth folded fields, integrated source cancellation, proper energy and neck scaling. |
| [Beam feedback](../../collection/Live-Relay/beam.py) · [log](../../collection/Live-Relay/beam.txt) | Exact rational coefficients of the local beam, gravity and flight equations. |
| [Two records](../../collection/Live-Relay/collision.py) · [log](../../collection/Live-Relay/collision.txt) | Characteristic evolution with feedback, reversal, coupling switch, amplitude and refinement. |
| [Four records](../../collection/Live-Relay/four.py) · [log](../../collection/Live-Relay/four.txt) | Joint evolution, altered rate, gain, duration, mass, shape and balance. The massless control prints undefined estimates as nan. |
| [Precision](../../collection/Live-Relay/precision.py) · [log](../../collection/Live-Relay/precision.txt) | Extrema over absolute-error boxes, gain mismatch and the failed short-pulse test. |
| [Mass calibration](../../collection/Live-Relay/mass.py) · [log](../../collection/Live-Relay/mass.txt) | Altered recording mass, inversion, shape quadrature, error propagation and changed incident geometry. |
| [Focusing](../../collection/Live-Relay/focus.py) · [log](../../collection/Live-Relay/focus.txt) | Twelve sampled comparisons with the finite bound. Sampled extrema are not rigorous enclosures. |
| [Quantum bit](../../collection/Live-Relay/quanta.py) · [log](../../collection/Live-Relay/quanta.txt) | Exact autocorrelation polynomial and rational plus logarithmic occupation, with independent quadrature. |
| [Area](../../collection/Live-Relay/area.py) · [log](../../collection/Live-Relay/area.txt) | Smooth pulses tuned to the same endpoints, including both sides of the threshold. |

The mixed evolution uses two characteristic segments with their constraints solved by ordinary integration. An implicit midpoint estimate in each null cell is corrected twice, sweeping independent cells on each antidiagonal together. Constraint residuals use separate centred differences. The grid studies check consistency without rigorous discretization-error bounds. Neither the readout errors nor pulse widths come from observed data.

## Formal boundary

[Relay.lean](../../collection/Live-Relay/Relay.lean) contains 26 statements and [the report](../../collection/Live-Relay/Relay-log.txt) lists their axiom dependencies. The finite sum and measure versions of the optical inequality, the slope threshold and the sufficient survival implication are included. In particular **quarterFromMoments** proves the continuous quarter comparison for a positive finite measure supported in the unit interval, using the measured moments and the supplied upper comparison of relative entropy to the weighted integral. Further statements check doublet and cross-product cancellations, rescaling, invariant and gain algebra, and part of the finite focusing estimate.

The field reduction, limiting expansion, identification of the quantum algebra, sharpness by smooth pulses, existence of global completions and physical readout are outside that formal proof. The 352 earlier statements and 98 prior calculation replays bring this package to **378 selected statements and 108 replays**. Counts describe coverage and do not measure confidence.

The [interactive page](../../collection/Live-Relay/index.html) works offline. Its control logic was exercised in a simulated document interface across 7,384 area settings, three presets and four detector examples. Browser rendering was not visually inspected.
