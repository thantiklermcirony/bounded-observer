[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R135/Evidence/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# What can the measured mass differences actually see?

**R135 · Secondary calculation · Conditional on the calibration models**

[Replay](../../../../papers/signal-2026-12-25/Inside-R135/Evidence/check.py) · [Saved output](../../../../papers/signal-2026-12-25/Inside-R135/Evidence/check.txt) · [Separate recoil-scale check](Scale.md)

A hidden energy per independently moving object disappears when the two sides contain equal numbers of objects. A famous neutron-capture comparison has exactly this limitation. A molecular comparison can do better. Three free charges become one bound ion. The carbon ion used to compare their inertia also changes, so its energy must enter the calculation.

**Result.** Under a common affine response for all the listed free bodies, the available ratios and binding inputs give a common offset of **+0.0226 eV per body**. Varying the inputs in the specified box gives **−0.0218 to +0.0670 eV**, including zero. This is a sensitivity calculation. The data do not require an offset. There is no joint confidence level, no new lab measurement and no claim that the response law is forced. Some binding and state corrections use established atomic theory.

## 1. Start with ratios, before converting any masses

Write $w_i$ for the low-speed momentum per velocity of an isolated body. Write $m_i$ for its rest **energy**. Examine the R134 candidate

$$
w_i=g(m_i+d),\qquad g>0.
$$

A binding transition from three free bodies to one body releasing rest energy $B$ then gives $\Delta w/g=B+2d$, with $\Delta$ meaning initial minus final. Assume a common $d$ for separated ions, electrons and nuclei. A model that instead counts conserved constituents can have entirely different predictions. Assume frequency proportional to charge magnitude divided by inertia in the small-motion limit, ordinary charge ratios, and valid published trap corrections.

Let $C$ mean bare carbon-12, $C_4$ carbon-12 with two electrons, $p$ a proton, $D$ a deuteron, $e$ a free electron, $M$ ground-state $\mathrm H_2^+$ and $N$ ground-state $\mathrm{HD}^+$. All $\omega$ are positive cyclotron frequency magnitudes. Use these experimental inputs rather than masses fitted from them.

| Symbol | Frequency ratio | Value used |
|---|---|---:|
| $P$ | $\omega_C/\omega_p$ | 0.503776367670(17) |
| $R$ | $\omega_C/\omega_D$ | 1.0070527379117(85) |
| $T$ | $\omega_M/\omega_D$ | 0.9992316600030(43) |
| $J$ | $\omega_{C_4}/\omega_N$ | 1.007310263905(20) |
| $E$ | $\omega_C/\omega_e$ | 0.00027436518589(58) |

The first four are [CODATA 2022 **input data** D15–D18](https://physics.nist.gov/cuu/pdf/RevModPhys.97.025002.pdf#page=39). D15 supersedes the earlier proton ratio. See [Rau et al.](https://arxiv.org/abs/2203.05971) and [Fink and Myers, Results](https://par.nsf.gov/servlets/purl/10333921#page=4). The last is the [Farnham, Van Dyck and Schwinberg free-electron measurement](https://doi.org/10.1103/PhysRevLett.75.3598) tabulated in [CODATA 1998, Table 4](https://srd.nist.gov/jpcrdreprint/1.556049.pdf#page=17). The electron ratio uses absolute charge. No atomic electron mass deduced by adding carbon binding energies is needed.

The carbon denominator cancels in the fractional deficit, except as a shared unit. The inferred inertias of $p,D,e$ in units of $w_C$ are $P/6,R/6,E/6$. The same procedure gives $w_M/w_C=R/(6T)$. Hence

$$
f=\frac{2w_p+w_e-w_M}{w_C}
 =\frac{2P+E-R/T}{6}=1.4582530\times10^{-9}.
$$

The cancellation here is delicate. Substituting a deuteron-to-proton ratio inferred by Fink and Myers from this same molecular ion would put its assumed binding conversion back into the test.

The photon energy scale gives $`B_M=hc(21379.37+109678.7717)\,\mathrm{cm}^{-1}=16.24913865`$ eV using the [experimental molecular dissociation estimate](https://doi.org/10.1103/PhysRevA.49.2460) and the [hydrogen ionization limit](https://physics.nist.gov/PhysRefData/Handbook/Tables/hydrogentable1.htm). This adds the two steps $M\to \mathrm H+p$ and $\mathrm H\to p+e$. The threshold sums refer to internal energy intervals. We have no independent refit of photon recoil, molecular motion, line positions or hyperfine structure. The conversion from wave number to eV uses the exact SI $h,c$ and elementary charge. Light speed enters through the photon relation alone here.

Write $K=w_C/g$ in energy units. With $d=0$ the first comparison requires $K=B_M/f=11.14288$ GeV. The input box gives 11.08280 to 11.20361 GeV. This one comparison alone allows a line $fK=B_M+2d$. It cannot determine both the slope and the offset.

## 2. Count what the reference carries

Two electrons must be added to $C$ to obtain $C_4$. Under the same model,

```math
\frac{w_{C_4}}{g}=K(1+E/3)-B_C-2d,\qquad
\frac{w_N}{g}=\rho\,\frac{w_{C_4}}{g},\quad \rho=J/4.
```

The second molecular transition combines $p,D,e$ into $N$. Define

$$
b=\frac{P+R+E}{6}-\rho(1+E/3).
$$

Then $bK+\rho(B_C+2d)=B_N+2d$. This accounts for both the reference binding energy and its change of object count. Eliminating the offset gives

$$
K=\frac{B_N-\rho B_C-(1-\rho)B_M}{b-(1-\rho)f},\qquad
d=\frac{fK-B_M}{2}.
$$

For $B_N$ use $hc$ times 131224.6841650(6) inverse centimetres, the **theory input** in [Table IV, entry 5](https://www.research-collection.ethz.ch/server/api/core/bitstreams/1b12ca8a-41be-4236-9353-ce9102be5146/content#page=11). For $B_C$ use the sum of 392.09056(4) and 489.99320779(22) eV from the [NIST carbon ionization table](https://physics.nist.gov/cgi-bin/ASD/ie.pl?at_num_out=on&biblio=on&e_out=0&el_name_out=on&level_out=on&seq_out=on&shells_out=on&spectra=C&unc_out=on&units=1). These tabulated carbon values are theory dependent. Treat their applicability to the particular carbon ion as a calibration hypothesis. The solution gives $K=11.17385$ GeV with the offset above. The calculation does not set $1/g=c^2$ or use a neutral carbon mass to energy conversion.

**Scope.** This comparison tests the offset while holding the binding inputs and the frequency reductions fixed. The inputs include relativistic atomic theory and in some cases masses from existing metrology. The measured molecular ratio relies on assignment of rotational and vibrational states. Within one fixed species a constant offset cancels from level differences. The published state corrections still use a conventional conversion of level separations to shifts of inertia. Alternative assignments reported by Fink and Myers, treated as shifts of −12.3 and −16.2 parts per trillion in $T$ with fixed systematic corrections, give offsets near +0.0117 and +0.0082 eV. The examples do not exhaust possible systematic errors. A theory changing internal binding, charge dynamics, inertia of level splittings or the corrections to measured frequencies requires a new fit. The two equations determine two unknowns. They supply no independent test of their entire model.

**Unrestricted species.** Replacing $d$ by $d_i$ changes the first right-hand correction to $2d_p+d_e-d_M$, the second to $d_p+d_D+d_e-d_N$, and the reference correction to $d_C+2d_e-d_{C_4}$. Offsets proportional to conserved electric charge vanish throughout. Nothing here calibrates every species, establishes a continuous path in rest energy or measures a moving clock.

## 3. Why the far more precise neutron comparison is different

[Rainville et al.](https://doi.org/10.1038/4381096a) measured silicon and sulphur isotope differences with trapped ions and measured photon wavelengths by diffraction. They eliminate the neutron contribution by subtracting capture on hydrogen. In the resulting neutral-atom relation each massive side has two atoms, $X+\mathrm D$ versus $X'+\mathrm H$. Each common offset therefore cancels. Differences across species can survive.

Use $A_X=(w_X+w_{\mathrm H}-w_{X'})/\mathrm u$, $Z=(w_{\mathrm D}-2w_{\mathrm H})/\mathrm u$ and $x_X=A_X+Z$. Here $\mathrm D$ is a neutral deuterium atom. For effective wavelengths in pm write $y_X=1/L_X-1/L_{\mathrm D}$. The released energy difference is $`hc\,10^{12}y_X`$ in SI. The [paper, pp. 1096–1097](https://www.ill.eu/media/old_files/user_upload/ILL/3_Users/Scientific_groups/Nuclear___Particle_Physics/Highlights/e_mc2.pdf) gives the following processed observations.

| Input | Silicon | Sulphur | Shared |
|---|---:|---:|---:|
| $A_X$, or $Z$ in the last column | 0.00825690198(24) | 0.00843729682(30) | −0.00154828629(40) |
| $L_X$, or $L_{\mathrm D}$ in the last column | 0.146318275(86) | 0.143472991(54) | 0.557341007(98) |

A common proportionality would give the same $x_X/y_X$ in both rows. Their ratio, silicon over sulphur, minus one is **+1.1715 ppm** with input box **−0.2149 to +2.5578 ppm**. This check cancels a shared multiplicative conversion factor. The deuterium reference still enters both differences and is varied only once.

As a historical unit check, using the paper's molar Planck constant gives $`1-x_X/(10^{15}N_A h\,y_X/c)`$ of −0.9513 and +0.2202 ppm. The authors published approximately −0.97 and +0.21 ppm and a combined −0.14 ± 0.44 ppm. We keep the difference from their rounded summary and make no combined fit. The two nominal comparisons need the historical conversion to atomic mass units. Our molecular calculation above uses neither result.

**Recoil matters.** Substituting the uncorrected laboratory wavelengths from [Dewey et al., Eq. 9 and Tables VII–VIII](https://arxiv.org/pdf/nucl-ex/0507011#page=10) in place of the effective cascade wavelengths moves the discrepancies to about +101 and +115 ppm. Their leading recoil correction is $p_\gamma^2/(2w)$ with $p_\gamma=h/\lambda$. It requires an inertial estimate and assumptions about nuclear motion. The effective wavelength already includes this correction. The two trap ratios actually involve molecular ions and singly charged isotope ions. The neutral values use missing-electron and chemical binding corrections. Any alternative affecting those conversions must revisit the original ratios. The neutral-row cancellation is an algebraic fact about the processed comparison.

## How to reproduce and read the ranges

Run **python -B check.py** in this directory. The code uses fractions for inputs and calculations and rounds only for display. Parentheses in tables mark last-digit uncertainties. Use those widths once in each direction, adding 0.0001 inverse centimetres as an allowance for the tabulated atomic hydrogen figure. Add the two carbon widths conservatively. Keep shared inputs identical. This defines sensitivity boxes, with no independence or simultaneous probability claim.

All corner calculations are exact for the stated boxes. For the molecular solve, multiply both numerator and denominator by $T$ and use $2d=[f(B_N-\rho B_C)-b B_M]/[b-(1-\rho)f]$. Each separate input enters at most linearly above and below. The denominator has constant sign at all corners, hence throughout by multilinear interpolation. Each one-dimensional slice is monotone or constant. For the nuclear quotient, clear the wavelength denominators to get the same property. The code checks the forward equations at every molecular corner. Propagating the published intervals cannot replace instrument modeling, covariance data, raw spectra, updated atomic theory or an independently repeated comparison.
