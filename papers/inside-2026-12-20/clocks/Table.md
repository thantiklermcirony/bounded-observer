# What twelve fitted modes require of a local device

**20 December 2026 · Finite table test · [Circuit argument](Gates.md) · [Coefficients](strip.json) · [Exact check](waves.py)**

The [scalar strip calculation](Strip.md) gives a division for each of twelve modes. A device in ordinary site coordinates would have to handle the modes together. With the extra assumptions of [the circuit model](Gates.md), **at least nine neighbour layers** are necessary to implement the tabulated divisions exactly. This is a lower bound. It does not show that nine layers are sufficient.

## The target

Freeze the displayed decimals of the masses and matrices $U,Z$ in the JSON as exact rationals. Work on a width-eight strip, infinite along one axis with unit links, and use $x=\cos k=1-m^2/2$. Require the division to be translation invariant along that axis. Target the given entries at both signs of all twelve wave numbers. This tests a chosen embedding of the modes. The original mass integral does not require it.

For each individual row the invariant endpoint witness $w$ lies between 0.02876 and 0.08226. Fewer than four layers cannot reproduce any of those splits. Fourteen layers suffice for **one isolated row** in the stated gate model. These statements alone do not pay for selecting the split according to the wave number.

## What fails at smaller depths?

The two entries of the real-space projection that connect the far ends of the strip must have even Fourier parts that are polynomials of degree at most $2d-7$ in $x$ at depth $d$. These are necessary conditions on two separate functions. For each column of the table below we relax all the other constraints and give the smallest possible maximum absolute error for that polynomial alone.

| Depth | Maximum degree | Error for $P_{81}$ | Error for $P_{18}$ |
| ---: | ---: | ---: | ---: |
| 4 | 1 | 0.00695840 | 0.00695840 |
| 5 | 3 | 0.00110376 | 0.00110376 |
| 6 | 5 | 0.00033483 | 0.00033483 |
| 7 | 7 | 0.00010354 | 0.00010354 |
| 8 | 9 | 0.00000105 | 0.00000105 |
| 9 | 11 | 0 | 0 |

The exact checks use the unrounded values throughout. To see why a lower bound for a polynomial is a lower bound for a device, take any allowed circuit and read off a single entry of its projection. Its even part belongs to the tested class. A nonzero error for the entire class rules out such a circuit. At degree eleven any twelve distinct points can be interpolated. The resulting polynomials need not be part of a single physical projection.

## Matching upper and lower certificates

For degree $L$ enumerate all subsets of $L+2$ samples. Use the largest normalized contrast in [§5 of the circuit argument](Gates.md) as a lower bound. On that subset subtract the signed contrast times the signs of the interpolation weights from the data. This kills the leading coefficient of the interpolant exactly. Fit degree $L$ to its first $L+1$ corrected points, confirm the remaining point and evaluate on all twelve nodes. For each of these cases the maximum error exactly matches the lower bound. [The checker](waves.py) verifies both certificates with fractions and runs offline with standard Python.

## Interpretation

At seven layers an entry error budget of 0.0001 is already too small for the specified table. At eight layers 0.000001 is too small. These tolerances concern the two projection entries in fixed units. Entropies and clock responses might agree even with different entries. The table is a reproducible target. Its distance to the globally minimizing coefficients is unknown. If each entry is uncertain by at most $\epsilon$ at known nodes, subtract $\epsilon$ from each lower bound and retain its positive part. The claim of nine layers concerns the exact recorded matrices and masses only. A different division, a different dispersion, earlier preparation, or a device using operations outside this circuit model needs its own calculation.
