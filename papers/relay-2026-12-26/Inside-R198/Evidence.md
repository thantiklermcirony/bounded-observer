# What can a real low-energy photon tell us?

**Daniel John Murray · The Bounded Observer · R198 · Measured comparison and proposed angular test**

[Guide](README.md) · [Offline calculation](evidence.py) · [Results](evidence.txt)

When a free neutron decays, the outgoing electron can radiate a photon. In the low-energy band of the RDK II experiment the measured fraction was **5.82 ± 0.66 per thousand decays**. Keeping just the leading soft angular factor and the ordinary electron spectrum gives **5.39 per thousand**, with no normalization fitted to this measurement. Extrapolating the same approximation across the higher band gives **6.09**, against a measured **3.35 ± 0.16**. That failure is informative. It tells us exactly why a finite-band measurement needs more than the limiting formula.

The data are published branching fractions. They test the integrated scale of a known radiation mechanism. They contain too little directional information to establish the velocity reconstruction in section 4. This comparison gives no direct measurement of a stationary clock's spectral weight, an observer's internal record or a universal law of dynamics.

## 1 · The shared mathematical factor

Use units with light speed one, electron speed $\beta$, and $\mu$ the cosine of the angle between electron and photon directions. In the heavy-proton approximation the leading soft radiation pattern is

$$
 A(\beta,\mu)=\frac{\beta^2(1-\mu^2)}{(1-\beta\mu)^2}.
$$

This is the same directional factor that occurs in the low-energy current calculation. One way to see its origin is to start a constant-velocity trajectory at time zero. A charge initially at rest supplies the earlier segment, or an opposite charge remaining at rest supplies charge conservation at creation. The latter has no transverse spatial current. The outgoing segment has transverse Fourier amplitude proportional to

```math
 \Pi_u v \int_0^\infty e^{i\omega(1-u\cdot v)t-\epsilon t}\,dt
 =\frac{\Pi_u v}{\epsilon-i\omega(1-u\cdot v)} ,
```

where $u$ is the photon direction and $\Pi_u=I-uu^T$. In the limit $\epsilon\downarrow0$, squaring and using the one-photon phase volume proportional to $`\omega\,d\omega\,d\Omega`$ gives $`A\,d\log\omega\,d\Omega`$. This is radiation from a **change** in motion. Uniform motion for all time has different boundary conditions. If several charges move, their amplitudes must be added before squaring.

The integral is elementary. Decompose $A=(\beta^2-1)/(1-\beta\mu)^2+2/(1-\beta\mu)-1$. Hence

```math
 \frac12\int_{-1}^1 A\,d\mu=2C(\beta),\qquad
 C(\beta)=\frac{\mathrm{atanh}\,\beta}{\beta}-1
 =\chi\coth\chi-1,\qquad \chi=\mathrm{atanh}\,\beta .
```

The full solid-angle integral is $8\pi C$. With the usual single-charge QED normalization $\alpha_{\rm em}/(4\pi^2)$ the coefficient per unit logarithmic photon energy is $2\alpha_{\rm em}C/\pi$. That prefactor is a physical input. A different mode normalization or an unspecified interaction strength cannot be determined from the angular shape alone.

**Prior work.** The rapidity function is familiar from the one-loop massive cusp. Set $w=\cosh\chi$ in [Korchemsky and Radyushkin, equation 14](https://arxiv.org/pdf/hep-ph/9203222#page=6). Their color factor, coupling and quantity being computed differ from this photon count. [Good and Davies](https://arxiv.org/abs/2206.07291) discuss infrared acceleration radiation in beta decay, and [Lynch, Ievlev and Good](https://arxiv.org/abs/2211.14774) also compared their model with RDK II. The shared low-frequency dependence does not distinguish those interpretations. The calculation here uses the conventional radiative decay kernel directly.

## 2 · Reconstructing the scale without a fit

In keV use the rounded inputs $m=511$, $\Delta=m_n-m_p=1293.33$ and $\alpha_{\rm em}=1/137.036$. For electron momentum magnitude $p$ define $E=\sqrt{m^2+p^2}$, $\beta=p/E$ and $x=\omega/E$. At zero temperature the lowest-order nonradiative normalization, with common weak factors removed, is

```math
 D=\int_0^{\sqrt{\Delta^2-m^2}} p^2(\Delta-E)^2\,dp .
```

Use the heavy-nucleon formulas in [Pitrou and colleagues, equations 73–80](https://arxiv.org/pdf/1801.08023#page=15) and [equation C1](https://arxiv.org/pdf/1801.08023#page=49). The finite-energy angular kernel in this approximation is

$$
 F=(1+x)A+\frac{x^2}{1-\beta\mu},\qquad
 \bar F=2(1+x)C+x^2(C+1)
$$

where the bar denotes the solid-angle average. We compare three calculations in a photon band $[l,h]$.

* **Soft.** Use $2C$ and leave the electron phase space at zero photon energy. The result is the nonradiative average of $2\alpha_{\rm em} C/\pi$ times $\log(h/l)$.
* **Phase space.** Keep $2C$ but allow the photon to take energy from the final state.
* **Finite.** Also use $\bar F$ in the same integral,

```math
 B_{[l,h]}=\frac{\alpha_{\rm em}}{\pi D}
 \int_l^h \frac{d\omega}{\omega}
 \int_0^{\sqrt{(\Delta-\omega)^2-m^2}}
 p^2(\Delta-E-\omega)^2\bar F\,dp .
```

The replay integrates over electron momentum and log photon energy at two quadrature orders. It finds a soft coefficient of **0.00151570 per unit log bandwidth** after averaging over electron energies. The reported digits check arithmetic. They exceed the accuracy of the physical approximations.

## 3 · What the experiments actually say

All entries below are per thousand decays. The last column is the theory quoted by the experimental collaboration. Uncertainties in the first two rows combine the reported statistical and systematic values in quadrature. RDK I uses the quoted combined uncertainty.

| Experiment and energy band in keV | Measured | Soft | Phase space | Finite | Published theory |
|---|---:|---:|---:|---:|---:|
| RDK II, APD, 0.4–14 | 5.82 ± 0.66 | 5.39 | 5.26 | 5.29 | 5.15 |
| RDK II, BGO, 14.1–782 | 3.35 ± 0.16 | 6.09 | 2.80 | 3.15 | 3.08 |
| RDK I, corrected, 19–313 | 3.09 ± 0.32 | 4.25 | 2.36 | 2.65 | 2.59 |

The RDK II inputs come from [Bales and colleagues, results on page 5](https://arxiv.org/pdf/1603.00243#page=5). The BGO lower limit is 14.1 in the detailed analysis. The corrected RDK I interval and prediction are on [page 2](https://arxiv.org/pdf/1603.00243#page=2). See also [Nico and colleagues, methodology and systematic effects](https://arxiv.org/pdf/2606.30205#page=15) for calibration and simulation details.

In the low band the simple estimate differs from the reported central value by 0.65 times the quoted experimental uncertainty. The higher band makes the lost phase space conspicuous. Adding the finite-energy terms then brings the calculation closer to the published result. The comparison omits proton recoil, Coulomb corrections, higher radiative orders and a detector simulation. It uses a Born denominator. The reported branching fractions already depend on simulated detector acceptance and response. These are scale comparisons with published results, without a theory uncertainty or an independent significance test.

## 4 · An angular test that can survive finite bandwidth

A more selective experiment would test whether photon directions recover an independently measured electron velocity. At fixed electron energy write $z=\beta\mu$, with $0<|\mu|<1$ and $\beta>0$. A ratio of opposite soft patterns gives

$$
 \frac{\sqrt{A(\beta,\mu)}-\sqrt{A(\beta,-\mu)}}
 {\sqrt{A(\beta,\mu)}+\sqrt{A(\beta,-\mu)}}=z .
$$

At finite energy, the $x^2$ term changes this answer. The following two-band combination removes that term exactly within the displayed heavy-nucleon model.

Use two opposite electron directions and two opposite photon directions. Let $`i,j\in\{+1,-1\}`$ label them, arranged so the photon-electron angular cosine is $ij\mu$. At fixed $E$, for each band $b$ define known weights

$$
 (a_b,b_b)=\int_{\rm band}(\Delta-E-\omega)^2(1+x,x^2)\frac{d\omega}{\omega} .
$$

Integrate only over allowed photon energies. A known energy response can be inserted in the same integral. After subtracting backgrounds and correcting relative band exposures, suppose the remaining expected counts satisfy

$$
 N_{ij,b}=g_i h_j\left[a_b A(\beta,ij\mu)+\frac{b_b}{1-ijz}\right] .
$$

The unknown positive gains factor into electron and photon contributions that stay fixed across bands. A residual response specific to one pair of directions or one band can spoil this cancellation. Two disjoint ordered bands with nonzero support give $a_1 b_2-a_2 b_1>0$ because $x^2/(1+x)$ increases. Set

$$
 M_{ij}=\frac{b_2 N_{ij,1}-b_1 N_{ij,2}}{a_1 b_2-a_2 b_1},
 \qquad
 R=\left(\frac{M_{++}M_{--}}{M_{+-}M_{-+}}\right)^{1/4}.
$$

Then $M_{ij}=g_i h_j A(\beta,ij\mu)$ and $z=(R-1)/(R+1)$. Both the normalization of the radiation and the opposing detector gains cancel. This is an identity for expected counts. Noise can make the subtracted estimates negative, and nearly proportional band weights amplify errors.

There is also a check **before** interpreting a reconstructed velocity. The same data determine $L_{ij}=(a_1N_{ij,2}-a_2N_{ij,1})/(a_1b_2-a_2b_1)$. A third independently calibrated band must satisfy $N_{ij,3}=a_3M_{ij}+b_3L_{ij}$ for every pair. A failure would first challenge the spectral model, calibration or selection of events. Agreement still cannot establish the factorization of all gains.

**Synthetic example.** For total electron energy 800 keV and $\mu=0.7$, the conventional kinematic value is 0.538590. The simple estimate from 0.4–14 keV gives 0.538564. From 80–150 keV it gives 0.528347. Combining both recovers 0.538590. [The replay](evidence.txt) checks 100 noiseless examples with unequal gains, predicts a held-out 30–55 keV band and detects a deliberately injected 1% response change. No experimental precision of 1% is claimed.

The published totals above cannot implement this test. It would need joint electron energy, direction and photon data, angular acceptance, coincidence backgrounds and relative energy response. A genuinely independent comparison would obtain the electron speed separately, for example by a time-of-flight measurement. Wide electron bins, recoil and extra radiators would need to be included before interpreting a residual. The stronger question for R198 is whether the angular readout remains useful under those conditions.
