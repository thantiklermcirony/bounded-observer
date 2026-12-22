# Reproduce chapter 14

[Guide](README.md) · [Verifier](verify.py) · [File hashes](SHA256SUMS.txt) · [Prior checks](../Reading-Law/Checks.md)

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
| [Transport](transport.py) · [log](transport.txt) | Delayed light rays in a homogeneous background, endpoint identities and an alternative geometry. |
| [Finite completion](finite.py) · [log](finite.txt) | Smooth folded fields, integrated source cancellation, proper energy and neck scaling. |
| [Beam feedback](beam.py) · [log](beam.txt) | Exact rational coefficients of the local beam, gravity and flight equations. |
| [Two records](collision.py) · [log](collision.txt) | Characteristic evolution with feedback, reversal, coupling switch, amplitude and refinement. |
| [Four records](four.py) · [log](four.txt) | Joint evolution, altered rate, gain, duration, mass, shape and balance. The massless control prints undefined estimates as nan. |
| [Precision](precision.py) · [log](precision.txt) | Extrema over absolute-error boxes, gain mismatch and the failed short-pulse test. |
| [Mass calibration](mass.py) · [log](mass.txt) | Altered recording mass, inversion, shape quadrature, error propagation and changed incident geometry. |
| [Focusing](focus.py) · [log](focus.txt) | Twelve sampled comparisons with the finite bound. Sampled extrema are not rigorous enclosures. |
| [Quantum bit](quanta.py) · [log](quanta.txt) | Exact autocorrelation polynomial and rational plus logarithmic occupation, with independent quadrature. |
| [Area](area.py) · [log](area.txt) | Smooth pulses tuned to the same endpoints, including both sides of the threshold. |

The mixed evolution uses two characteristic segments with their constraints solved by ordinary integration. An implicit midpoint estimate in each null cell is corrected twice, sweeping independent cells on each antidiagonal together. Constraint residuals use separate centred differences. The grid studies check consistency without rigorous discretization-error bounds. Neither the readout errors nor pulse widths come from observed data.

## Formal boundary

[Relay.lean](Relay.lean) contains 26 statements and [the report](Relay-log.txt) lists their axiom dependencies. The finite sum and measure versions of the optical inequality, the slope threshold and the sufficient survival implication are included. In particular **quarterFromMoments** proves the continuous quarter comparison for a positive finite measure supported in the unit interval, using the measured moments and the supplied upper comparison of relative entropy to the weighted integral. Further statements check doublet and cross-product cancellations, rescaling, invariant and gain algebra, and part of the finite focusing estimate.

The field reduction, limiting expansion, identification of the quantum algebra, sharpness by smooth pulses, existence of global completions and physical readout are outside that formal proof. The 352 earlier statements and 98 prior calculation replays bring this package to **378 selected statements and 108 replays**. Counts describe coverage and do not measure confidence.

The [interactive page](index.html) works offline. Its control logic was exercised in a simulated document interface across 7,384 area settings, three presets and four detector examples. Browser rendering was not visually inspected.
