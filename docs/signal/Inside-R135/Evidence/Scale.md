[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Evidence/Scale.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Keep one energy out of the calculation

[Two molecular constraints](README.md) · [Code](../../../../papers/signal-2026-12-25/Inside-R135/Evidence/scale.py) · [Output](../../../../papers/signal-2026-12-25/Inside-R135/Evidence/scale.txt)

The two-ion analysis has two equations and two unknowns. Here we deliberately omit the theoretical ionization energy of $\mathrm{HD}^+$ from the calculation and check it afterwards. This is a retrospective consistency check. We saw the relevant data during model development.

## One additional assumption

Use the same symbol conventions as the [ratio calculation](README.md). Now impose $g=1/c^2$ in SI units, as would follow for the low-speed inertial response on the positive branch with the same calibrated beam speed. This part cannot independently establish that identification. Let $Y=h/w_{\rm atom}$ be an atom-recoil measurement and $A$ its evaluated relative atomic mass. Use the following [CODATA 2022 inputs D3–D6](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=38), separately.

| Reference | $Y$ in square metres per second | $A$ |
|---|---:|---:|
| Rubidium-87 | $4.59135925890(65)\times10^{-9}$ | 86.9091805291(65) |
| Caesium-133 | $3.0023694721(12)\times10^{-9}$ | 132.9054519585(86) |

Use the tabulated neutral-atom ratio as an **external calibration**, including its conversion conventions. A change in mass-energy bookkeeping can change those conversions. The comparison relies on recoil kinematics, atomic spectroscopy, ionization corrections and the mass evaluation. It has more theoretical input than the two molecular equations. We do not claim independent observables throughout.

## Account for the six electrons

Write $W=12hc^2/(YA)$ for the energy equivalent of the neutral carbon reference inertia, converting joules to eV for the calculation. Let $B_6$ be the energy for stripping all six electrons. Use $B_6/(hc)=83.083850(25)\times10^7$ inverse metres, [D24](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=39). Under the uniform offset hypothesis, combining one bare carbon ion and six electrons into one neutral atom removes six objects. Since $E$ is the electron cyclotron ratio and $K$ is the bare carbon inertia in energy units, this gives

$$
K(1+E)=W+B_6+6d,\qquad
K=\frac{W+B_6-3B_M}{1+E-3f}.
$$

First solve $2d=fK-B_M$. Then predict the omitted energy from

$$
\widehat B_N=[b-(1-\rho)f]K+\rho B_C+(1-\rho)B_M .
$$

For the rubidium choice the result is **16.25001 eV** with an enclosing sensitivity interval **16.14440 to 16.35562 eV**. The [theoretical comparison value D26](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=39) is about 16.2698 eV. The prediction is low by about 0.0198 eV, or 1,216 parts per million. The supplied input widths easily cover that discrepancy. The precision is inadequate to distinguish small offsets. The illustrations retain central digits for reproduction.

The two recoil routes yield bare carbon central scales differing by about 26 eV in 11.17 billion eV. Their boxes at the listed widths do **not** overlap. Neither their average nor a combined significance is used here. They change the molecular prediction by less than one microelectronvolt because the scale multiplies a small residual. Changing the trap calibration, binding or state inputs can matter much more. This contrast shows why the sensitivity of a derived answer to each measurement has to be checked.

[scale.py](../../../../papers/signal-2026-12-25/Inside-R135/Evidence/scale.py) takes the existing trap inputs, encloses the two numerator coefficients at their rational corners and uses interval operations on the remaining terms. The printed sensitivity ranges are rounded for display. They describe this specific recalculation and carry no joint confidence level.
