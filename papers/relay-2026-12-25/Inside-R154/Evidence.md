# How a detector can manufacture a 10% change in the threshold product

[Main study](README.md) · [Calculation](evidence.py) · [Transcript](evidence.txt)

**R154 · Published apparatus measurements and a synthetic sensitivity calculation.** A photon collision experiment measured an x-ray band relevant to this proposal. At those energies a head-on threshold would put the positrons well below the published nominal transport window. In a calculation using the conventional massive law, treating the first accepted pair as the true onset would produce a **10.45% change** in the inferred product across that band. The true product in the calculation is constant.

## What the experiment measured

[B. Kettle et al., New Journal of Physics 23, 115006 (2021)](https://doi.org/10.1088/1367-2630/ac3048) commissioned a platform combining a bremsstrahlung source with x rays from a laser-heated germanium target. Their crystal spectrometer recorded a **1.3–1.5 keV** band with **4 eV spectral resolution**. The plotted spectrum averages 47 shots. This is a source diagnostic. It supplies no energy or direction tag for an individual colliding photon. [Published article, section 4 and figure 5](https://eprints.whiterose.ac.uk/id/eprint/182553/1/Kettle_2021_New_J._Phys._23_115006.pdf#page=9)

The authors' simulated transport filter projects to a nominal **200–420 MeV** positron window. The actual response depends on initial position, angles and momentum. They estimated over a billion shots for a two-standard-deviation observation of the linear process under the achieved conditions. The paper reports commissioning and calibration, with no measured pair threshold to fit. [Transport model, section 5 and figure 7](https://eprints.whiterose.ac.uk/id/eprint/182553/1/Kettle_2021_New_J._Phys._23_115006.pdf#page=10) · [Conclusions](https://eprints.whiterose.ac.uk/id/eprint/182553/1/Kettle_2021_New_J._Phys._23_115006.pdf#page=18)

Below we ask a different question using those two energy scales. Suppose a future scan has **opposing, energy-tagged photons**, a free electron and positron as the only products and a hard lower selection on positron total energy. We idealize the lower edge as 200 MeV. We do not assign a hard cut to the published apparatus or infer any shift in its data. Its x-ray bath contains multiple directions. A noncollinear pair can have quite different energies at onset.

## The acceptance check before choosing a dispersion law

Use units with light speed one. The incident gamma and x-ray energies are $p$ and $q$. Momentum is $p-q$ and total energy is $p+q$. For **identical strictly convex electron and positron energy curves**, the unique minimum at fixed total momentum divides momentum equally by symmetry and strict convexity. Each product then carries energy $(p+q)/2$. A detector requiring positron energy $C$ cannot sample the threshold neighbourhood if $C>(p+q)/2$. No square-root dispersion is needed for this statement. Unequal species or extra outgoing particles need their own calculation.

## How much false drift can the cut produce?

For this calculation alone assume the conventional free dispersion $E^2=m^2+|\mathbf k|^2$ with $m=0.511$ MeV, rounded from the [NIST 2022 CODATA electron rest energy, page 2](https://physics.nist.gov/cuu/pdf/all.pdf#page=2). Set $K=m^2$. Equal sharing gives the head-on threshold $p_0=K/q$. We compute the smallest $p$ permitted by conservation and the cut. This is an infimum of kinematic support. Finite rates, backgrounds and efficiency can further obscure it.

| $q$ in keV | True $p_0$ in MeV | Each energy at threshold in MeV | First allowed $p$ at the cut in MeV | Apparent $pq$ in MeV² |
|---:|---:|---:|---:|---:|
| 1.30 | 200.8623 | 100.4318 | 267.0502 | 0.347165 |
| 1.40 | 186.5150 | 93.2582 | 260.8048 | 0.365127 |
| 1.50 | 174.0807 | 87.0411 | 255.6237 | 0.383436 |

All rows are calculated. The underlying product is **0.261121 MeV²** at every setting. To see why the apparent product changes, write the positron components as $s=(E+k_z)/2$ and $r=(E-k_z)/2$, with $z$ along the gamma beam. Conservation gives the electron components $p-s,q-r$. The two mass relations imply

$$
4sr=4(p-s)(q-r)=K+|\mathbf k_\perp|^2.
$$

Consequently $p\ge s+K/[4(q-r)]$. Since $r\ge K/(4s)$ and $`r<q`$, this implies

$$
p\ge f(s)=s+\frac{K}{4q-K/s} .
$$

At fixed $E$ the least possible $r$ occurs for forward longitudinal motion. To check that this also minimizes $p$, write the first lower bound as $E-r+K/[4(q-r)]$. Its derivative in $r$ is positive throughout this band since $`q<m/2`$. The forward choice attains equality. There $s=(E+\sqrt{E^2-K})/2$ increases with $E$. The function $f$ is minimized at $s=K/(2q)$ and increases above that point, as differentiation shows. Therefore if the cut exceeds the threshold share, the least accepted energy occurs at $E=C$. Define

$$
s_C=\frac{C+\sqrt{C^2-K}}2,\qquad u=\frac{2q s_C}{K}.
$$

For $u>1$ the exact excess is

$$
\frac{p_{\rm cut}}{p_0}-1=\frac{(u-1)^2}{2u-1}.
$$

For $u\le1$ the threshold itself passes. The result also holds in one spatial dimension. The upper edge at 420 MeV is irrelevant for these minimizing events.

## Requirements for a useful comparison

1. **Measure acceptance around the actual threshold.** For this benchmark the lower edge must reach 87.04 MeV or below to cover all three threshold shares. Even allowing a 1% upward kinematic shift in each onset gives a maximum lower cut of 96.66 MeV. This follows from $u\le1+\epsilon+\sqrt{\epsilon+\epsilon^2}$ at $\epsilon=0.01$ and the largest $q$. Vary the analysis cut and require a stable fitted onset in a range with calibrated efficiency. More events cannot recover a region of zero acceptance.
2. **Scan two or more independently tagged settings.** A mass-free comparison asks whether $p_1q_1=p_2q_2$. An illustrative error budget takes a reported ratio $p_2q_2/(p_1q_1)=1.01$, reported $q_1=1300$ eV and $q_2=1500$ eV, hypothetical absolute errors at most 2 eV, and fractional onset errors at most $e$ relative to each reported $p$. The smallest allowed ratio is $1.01(1-e)(1-2/1500)/[(1+e)(1+2/1300)]$. Excluding unity requires $`e<0.35394\%`$ with all other uncertainties negligible. The published 4 eV spectral resolution does **not** establish those eventwise bounds. Shared scale errors can cancel, while angle, response and onset-model errors require separate accounting.
3. **Separate the speed observation from the product observation.** At 1.40 keV the predicted beat speed $(p_0-q)/(p_0+q)$ would put the pair about 50.08 femtoseconds behind light over one metre. This is a timing scale, with a known production point, straight paths and a common start assumed. Inferring both particle speeds from a fit that imposes the massive law cannot test their equality to the beat speed. Independent timing, path calibration and a controlled extrapolation towards threshold would be required for that direct comparison.

An angular mixture, photons exchanged with recoiling charged sources, nonlinear absorption of additional photons or conversion in material each changes the accounting. A clean comparison must constrain those contributions and show how missing events enter the fit. Even a perfect two-point product check would leave the rest of the threshold curve and its decomposition into individual particle laws open.
