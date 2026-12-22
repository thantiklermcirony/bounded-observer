[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Network/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Reproduce chapter 22

[Guide](README.md) · [Verifier](../../collection/Clock-Network/verify.py) · [Manifest](../../collection/Clock-Network/SHA256SUMS.txt) · [Previous edition](../Local-Clock/Checks.md)

Extract all 22 folders together. In Clock-Network run with assertions enabled. The checked environment used Python 3.12.14.

    python -m pip install numpy==2.3.5 scipy==1.17.0
    python -B verify.py

To compile the formal results, put Lean 4.37.0-rc2 and the compiled Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e on the Lean search path.

    python -B verify.py --lean

Use the longer recursive replay to run the earlier chapters as well. Allow several gigabytes for earlier simulations.

    python -B verify.py --lean --previous

Packaging compares all 730 earlier entries against the Local-Clock archive of SHA-256 cdacec1b59396ef98a0517be3c1b66f01d369fbb09f37b3fb7eab8bce978a1db. The chapter replay checks the manifest, local document links, the new Lean dependency log, seven calculation logs, the 1,698 embedded array values in the [interactive figure](../../collection/Clock-Network/index.html) and its two port probabilities and path weight. Earlier chapters are checked by content unless the recursive option is requested. Printed floating-point digits may depend on the operating system and numerical libraries. This is an offline package. No remote data are required.

## Scope of formal verification

[Network.lean](../../collection/Clock-Network/Network.lean) · [Dependency audit](../../collection/Clock-Network/Network-log.txt)

There are 33 selected formal results. These include clock width and energy inequalities, scalar consequences of the double commutator, measurement and mask algebra, decision margins, path conjugation and attenuation, the outside-band probability estimate conditional on interpolation, and identities for the explicit pulse. The chapter is built with warnings as errors. Earlier editions contain 536 recorded statements.

The full field dynamics, constraint elimination, exact spectrum and commutator arguments, quasi-analyticity and high-energy tail proof, physical interpretations, resource estimates and laboratory assumptions are **not** certified by that count. In particular the theorem beginning with the spectral tail uses the two comparison inequalities as premises. See [Silence](Silence.md) for their derivation.

## Seven calculations and their dependencies

| Calculation | What to inspect |
|---|---|
| [silence.py](../../collection/Clock-Network/silence.py) · [log](../../collection/Clock-Network/silence.txt) | Rational extrapolation bounds, polynomial integrals and a floating-point wave curve. |
| [patches.py](../../collection/Clock-Network/patches.py) · [log](../../collection/Clock-Network/patches.txt) | Per-site and total field estimates, plus a two-level early-response example. |
| [constraint.py](../../collection/Clock-Network/constraint.py) · [log](../../collection/Clock-Network/constraint.txt) | Algebraic source checks, two computations of the contact phase, double exposure, static support. Imports chapter 21's box integrals. |
| [budget.py](../../collection/Clock-Network/budget.py) · [log](../../collection/Clock-Network/budget.txt) | Sufficient number of levels, mean energy loss and repeated-measurement inequalities. |
| [parity.py](../../collection/Clock-Network/parity.py) · [log](../../collection/Clock-Network/parity.txt) | Faster readout, error tolerance and enumeration of all masks and signs through seven sites. Reuses the budget formulas. |
| [reference.py](../../collection/Clock-Network/reference.py) · [log](../../collection/Clock-Network/reference.txt) | Finite-volume bounds from the earlier phase brackets, direct sum of three-dimensional modes and independent finite branch matrices. |
| [unknown.py](../../collection/Clock-Network/unknown.py) · [log](../../collection/Clock-Network/unknown.txt) | Clock mixing and finite observation window, a separate 126-dimensional matrix test and decision rules. Reuses the exponential bound in budget. |

The figure's controls were exercised separately for 801 reading times, 32 bands, five presets and both reference choices. Wide and narrow layouts were inspected. The observations represented are simulated or calculated. None are laboratory samples.
