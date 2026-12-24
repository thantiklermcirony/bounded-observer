# R92 · Can a clock that expands with the universe detect expansion?

Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research

**[Try one clock and two arrivals](Demo/index.html)** · [Measured distances](Sky/README.md) · [Reproduce the edition](Checks.md) · [R91](../R91/README.md)

Imagine a light wave stretching as it travels. At the same time, the receiving clock slows down by exactly the same factor. The receiver counts as many wave crests per tick as before. A perfect measurement can give the impression that nothing has changed.

Can a physical observer uncover the expansion using the very material that made its clock? In one model four echoes suffice. In another the echoes arrive at unchanged intervals, and their changing strength can carry the information. There is also a case where all these comparisons are blind.

## The constraint

R91 found a cone in a set of measurements. Its boundary says when every probe agrees on the sign of a change relative to the same tick. R92 asks whether that boundary can actually be the limit on what travels between probes in an expanding world.

Let $r$ be the rate of the material phase per unit conformal time, so $r=1$ when it tracks the metric light cone. Define $s=d\log r/d\log a$, with $a$ the scale factor. Let $u\ge v$ be the two longitudinal wave speeds in light units, and $f>0$ the kinetic response of the clock in units of the material enthalpy. In the local isotropic shift-symmetric four-field model of [Ward](Ward/README.md), we obtain

$$
\boxed{\ (u-v)^2\ \ge\ f\left(uv-\frac{1-s}{3}\right)^2 .\ }
$$

**If both modes travel at light speed, the clock drifts.** Its rate relative to light falls by a factor of four every time the scale factor doubles. **If the clock remains aligned and the fastest mode travels at light speed, a second, slower mode is compulsory.** At $f=1$ it travels at most two thirds as fast. This statement is about the clock material. It says nothing by itself about the speed difference between photons and gravitational waves.

The [inverse calculation](Sound/README.md) usually recovers $f$ from two speeds, the measured drift, the expansion response and the shear modulus. It also specifies a case where different clocks give the same readings. The [quantum calculation](Rotor/README.md) shows what happens when an observer tries to hide the speed difference by making its clock very weak. For a finite isolated quadratic rotor, recoil then shortens the interval over which the clock can retain high phase precision.

## Which proposals survive?

| Proposal | Consequence | Status in this edition |
|---|---|---|
| Preserve all four calibrated wave polarizations on one light cone, with exact alignment. | The geometry must be locally static, even for nonlinear first-derivative laws in the stated class. | [Excluded for expansion](Rigidity/README.md) |
| Add a potential to the quadratic action and keep all four waves aligned. | The geometry becomes homogeneous and $H^2$ is a constant plus an inverse-square term. No globally analytic periodic potential admits the expanding branch. | [Local solutions only](Potential/README.md) |
| Let the clock drift in the earlier free model. | Four consecutive round-trip phase gaps determine the metric redshift history on the model branch. Three generically leave ambiguity. | [Conditional reconstruction](Radar/README.md) |
| Keep exact background alignment but let the fastest wave set the boundary. | One clock disturbance couples to modes at 1 and 2/3. Both follow from one added action for the clock and rods. | [Constructive example](Medium/README.md) |
| Perturb that preparation. | The first interaction admits superluminal waves arbitrarily nearby. A specified fourth-order correction restores local causality without changing the aligned linear signals. | [Failed version and local repair](Neighbour/README.md) |
| Use only the aligned phase to compare optical frequencies. | Every emitter using that standard would show zero apparent redshift. | [Fails as a universal frequency standard](Readout/README.md) |

The free and aligned models make different predictions. One cannot transfer a successful reconstruction between them without a new argument.

## Where real observations enter

The [distance paper](Sky/README.md) uses the published [DESI DR2 BAO analysis](https://arxiv.org/abs/2503.14738) and the archived [measurement vector and covariance](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). We allowed the absolute acoustic ruler to vary. For 13 compressed entries, the best squared residual of the bare two-power expansion lies between **139.94975 and 139.94980**. The nominal 95% joint Gaussian comparison budget is **22.38**. Even the six radial distances alone give at least 57.94 against 12.60. Dropping the highest-redshift pair removes this particular full-data exclusion. The calculation is retrospective and conditional on the distance interpretation.

A separate closed example with an additional cubic term scores below 9.507. The [constructed material](Medium/README.md) can also give a pressureless-shaped density, with an example below 10.297 including the required negative curvature contribution. Both fits use the data to choose coefficients and assume the usual redshift and a shared ruler. **The constructed material resists shear and carries fast waves.** Its background alone cannot establish that it clusters like cold matter or generates the measured feature. A frequency standard that reproduces observed atomic redshift remains missing.

## What an observer could actually read

* **Four free-field echoes.** The [synthetic test](Radar/results.txt) starts with five phase stamps rounded to one microradian. Every compatible expanding solution gives a next gap between 35,638 and 35,656 microradians. This is an interval prediction on simulated input.
* **A returning wave in the aligned medium.** With a lossless fixed path, the squared ratio of the emitted to returned slow-front jump gives the metric redshift factor on the dust-shaped branch. For a pure radiation-shaped density even that ratio becomes one. See [the transport proof](Readout/README.md).
* **A second test with a quantum clock.** A finite co-moving rotor's spectral curvature responds to the same combination that governs front dilution. The [quantum paper](Rotor/README.md) bounds the departure from the simple relation after the nonlinear repair. Isolation, access to a reference and a prescribed geometry are substantive inputs.

## What this changes for the programme

The internal order of a clock, the speed of its fastest signal and the readings of slower disturbances have distinct roles. Enforcing equality for every mode was too strong in the expanding examples. We now have a calculable alternative and a reason a naïve frequency comparison can fail. We have *not* derived the material law from boundedness, the existence of a signal receiver from that law, or an observationally viable cosmology. Quantum mechanics and a relativistic metric are still inputs.

The next decisive test is whether the microscopic fields already present can furnish a stable frequency standard and a component with slow clustering while keeping the signal boundary causal. The shear bound in [Sound §3](Sound/README.md) disallows simply assigning both jobs to an exactly pressureless, shear-free locked clock. Deriving the particles, their quantum interactions, a common physical dynamics and the emergence of living and experiencing observers remain open. [Verification and limits](Checks.md)

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
