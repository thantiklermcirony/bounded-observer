# What does the light give away about the clock?

**Daniel John Murray · The Bounded Observer · R316 · 28 December 2026 · Working study for review**

[Try the tradeoff](index.html) · [Main result](Ledger.md) · [Wave proof](Waves.md) · [Examples](Examples.md) · [Biased averages](Tilt.md) · [Time cost](Clock.md) · [Reproduce](Checks.md)

Suppose clocks tick a little faster in some layers of a region and slower in others. Leave every ruler alone. If light crosses that region, can we use its speed to learn how the clocks are wired into the physical law?

**Yes, in the fixed-link model studied here.** A sum of three squared-speed changes contains exactly the unknown second-order contribution to the vacuum energy from the local clock coefficients. The relation survives even when the averaging rule differs between directions. It gives us a way to test a proposed coupling without choosing the unknown term to get the answer we want.

## One visible difference

Send light parallel to the layers. In the original arithmetic averaging rule, its two polarizations travel at different speeds for every positive nonconstant periodic clock profile, in the long photon wavelength limit. The continuum comparison gives equal speeds. Changing the average on two types of face removes the split and changes what the vacuum does.

For the weak sinusoidal profile of period $L$ in lattice units, put $g=\sin^2(\pi/L)$. The table gives quadratic coefficients in the clock perturbation, divided by $g$, as $L$ grows. The vacuum loss is the negative of the energy shift divided by the flat vacuum energy. These are dimensionless model coefficients.

| Rule on the two faces | Split in squared speeds divided by $g$ | Vacuum loss divided by $g$ |
| --- | ---: | ---: |
| Arithmetic | 1 | 0 |
| One quarter arithmetic, three quarters harmonic | 1/4 | 1/4 |
| Harmonic | 0 | 1/3 |

[Move the slider](index.html) to compare the leading limit with finite periods. The split vanishes in ordinary continuum units as the period grows. The discrepancy concerns the first correction to that limit. No physical lattice spacing has been selected.

## What the tradeoff really assumes

1. **An energy convention.** Use the same free electromagnetic field on the same fixed links, without a separate geometry-dependent vacuum term. [The identity](Ledger.md) relates the bare vacuum response to a sum of errors in squared speeds. A general rule can shift both polarizations together. The split is a feature of the example.
2. **Actual access to the waves.** The [wave calculation](Waves.md) uses nonzero momenta in a repeated pattern or a tunable boundary phase. A single finite box has no arbitrarily long wave.
3. **How a faster clock affects its neighbours.** If every local derivative with respect to a vertex rate is nonnegative, a residual remains even for biased samples. For the combination in the main result divided by squared pattern wave number, the sharp lower limit is $1/2$ for centred reflection-symmetric rules and about $0.01792859$ for arbitrary biases. [Proof and optimal construction](Tilt.md)
4. **What the clock can do.** A signed four-point rule escapes the leading obstruction. If each coefficient has to be implemented as a calibrated spin rotation using a single normalized addressable clock resource, that rule needs exactly $5/4$ units of access for one unit of output. Two explicit test inputs force at least 0.0425 worst-case half-diamond error at unit access. [Time bound and implementation](Clock.md)

The last condition is a hypothesis connecting a clock operation to a field coupling. A material may have interactions that bypass it. Establishing which coupling a self-contained physical system realizes remains essential.

## What is still open

A separate contribution to the energy can change the gravity comparison without changing the photon speeds. The signed rule removes a lapse-only obstruction. It leaves the longitudinal and shear failures of R314 unresolved. No field equation, universal speed shift or measurement of vacuum gravity follows from this calculation.

[Twenty Lean statements](Checks.md) check selected algebra, inequalities and timing bounds. The spectral, geometric, wave and controller arguments are on paper. Numerical tests include full Bloch spectra, finite vacuum energies, 6,000 asymmetric filters and 256 clock settings. All are synthetic.
