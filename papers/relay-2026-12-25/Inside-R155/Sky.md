# What can a surviving photon or electron tell us?

[Main study](README.md) · [Calculation](sky.py) · [Transcript](sky.txt)

**R155 · Conditional interpretation of published data.** Within a model with one constant speed difference, a 1% change of the two-photon threshold product over the momentum range considered below would let a lone photon decay above about **1 GeV**, or let an electron radiate in vacuum above about **0.5 GeV**, depending on the sign. Observations reach much higher energies. The missing step between *allowed* and *excluded* is a rate and a propagation history.

## 1. Two signs, two exact openings

Choose a single isotropic frame and use photon speed as the velocity unit. Assume ordinary additive energy and momentum, continuous momenta in three dimensions, identical free electron and positron branches, and no other object taking recoil. Take

$$
E_\gamma(k)=k,\qquad E_\pm(p)=\sqrt{m^2+c^2p^2},\qquad c>0 .
$$

Here $p,k$ are momentum magnitudes. The parameter $c$ is the **electron limiting speed divided by photon speed**. The constant $m$ is the electron rest energy. We use $m=0.51099895069$ MeV as an external calibration, with $\alpha^{-1}\simeq137.036$ and $\hbar\simeq6.582119569\times10^{-16}$ eV s in rate examples. [NIST, CODATA 2022, pages 1–2](https://physics.nist.gov/cuu/pdf/all.pdf)

**Slower charges.** At total momentum $k$, strict convexity gives the minimum pair energy at equal momenta, namely $\sqrt{4m^2+c^2k^2}$. Above that minimum one can vary equal and opposite transverse momenta continuously to attain any larger energy. For $c<1$ the first allowed photon energy is therefore

```math
K_*=\frac{2m}{\sqrt{1-c^2}} .
```

For $c\ge1$ the channel never opens. Requiring no open phase space up to photon energy $K$ gives $1-c^2\le4m^2/K^2$.

**Faster charges.** Emission of a photon of energy $\omega>0$ by a charge of momentum $p$ and energy $E$ is possible only if $E'(p)>1$. Otherwise the tangent bound on the convex energy makes the energy released by any nonzero momentum change strictly less than the photon cost. If $E'(p)>1$, small forward emission releases excess energy. Changing the angle continuously can balance it. Squaring the conservation equation with positive final energy gives

$$
\cos\theta=\frac{2E+(c^2-1)\omega}{2c^2p},\qquad
\omega_{\max}=\frac{2(c^2p-E)}{c^2-1}.
$$

The upper endpoint is the positive forward root of $E-E(|p-\omega|)-\omega=0$. This function starts with positive derivative and is nonpositive at $\omega=E-m$. The opening is soft, with no finite emitted energy at equality. For $c>1$ the threshold energy and momentum are

```math
E_*=\frac{mc}{\sqrt{c^2-1}},\qquad
p_*=\frac{m}{c\sqrt{c^2-1}} .
```

For $c\le1$ this vacuum channel stays closed. Requiring closure through charge energy $E>m$ gives $c^2-1\le m^2/(E^2-m^2)$. No replacement of energy by momentum was used. Requiring both closures at **every** energy would force $c=1$. Finite observations can only probe a finite interval.

## 2. Which numbers are observations?

**Photon side.** [LHAASO's source discovery](https://www.nature.com/articles/s41586-021-03498-z) was followed by a [collaboration analysis of two spectra](https://doi.org/10.1103/PhysRevLett.128.051102). For J2032+4102 the highest reconstructed photon-like event was **1.42 PeV**. The published 95% confidence lower limit on a **sharp spectral cutoff** was **1.14 PeV**, with a systematic variation of **±0.06 PeV**. These are different quantities. The fit accounts for energy resolution and background, and the systematic study includes alternative source spectra. [Likelihood and simulations, sections III–V](https://arxiv.org/pdf/2106.12350#page=4) · [Table I](https://arxiv.org/pdf/2106.12350#page=6)

If opening the pair channel produces essentially immediate extinction on the path, with negligible regeneration, and the same source, shower reconstruction and instrument response remain valid, set $`K_{\rm cut}=K_*`$. The published limit then translates monotonically into $1-c\lesssim4.02\times10^{-19}$ on the slower-charge side. Shifting the cutoff limit to 1.08 or 1.20 PeV changes this number to $4.48$ or $3.63$ in units of $10^{-19}$. Those shifts illustrate systematics. Taking the single 1.42 PeV event literally would yield $2.59\times10^{-19}$, with no confidence level from that substitution. The collaboration studied other dispersion parameters. We translate its **cutoff** and have performed no new fit.

**Charged side.** [CALET's all-electron spectrum](https://doi.org/10.1103/PhysRevLett.131.191001) extends to 7.5 TeV. A separate event analysis selected four candidates above 7.5 TeV. One has **11.26 TeV deposited in the total absorption calorimeter** and **12.04 TeV reconstructed primary energy**. The authors report a proton contamination statistic of 0.004 for this candidate, using simulated showers, a fitted background normalization and an extrapolated proton tail. This is no probability for a speed law. [CALET supplement, pages 8–9 and figures S7–S8](https://journals.aps.org/prl/supplemental/10.1103/PhysRevLett.131.191001/CALET-electron-PRL3-SM.pdf#page=8)

If this was a single arriving electron or positron at 12.04 TeV and rapid radiation above threshold would have removed it from that energy range, the corresponding ceiling is $c-1\lesssim9.01\times10^{-16}$. Using 11.26 TeV gives $1.03\times10^{-15}$. The deposit is a useful cross-check, with possible detector effects and accompanying particles to account for. Using 7.5 TeV instead gives $2.32\times10^{-15}$. None is a fitted confidence limit. The source distance, recent acceleration and whether collimated radiation could enter the same shower matter. The event identification and energy reconstruction both depend on particle interaction models. [Energy reconstruction](https://arxiv.org/pdf/2311.05916#page=4)

**Terrestrial check.** LEP operated with opposing beams at collision energies above 200 GeV. The [LEP Energy Working Group, figure 1](https://arxiv.org/pdf/hep-ex/0410026#page=5) shows the luminosity distribution and [table 24](https://arxiv.org/pdf/hep-ex/0410026#page=75) gives 41.7 MeV systematic uncertainty on the nominal 207 GeV collision energy. Using a rounded **100 GeV per beam** stability benchmark gives $c-1\lesssim1.31\times10^{-11}$. The benchmark requires that any proposed vacuum loss would be distinguishable from bending radiation, acceleration and calibration effects. Magnetic and spin calibrations must also remain applicable. A dedicated accelerator analysis in a specified interaction model is provided by [Hohensee et al.](https://arxiv.org/abs/0904.2031).

The two signs use distinct evidence and assumptions. There is no combined confidence interval here. In particular, a change in particle dynamics can also change the air shower or calorimeter response used to identify the original particle. Testing a specific alternative fully requires propagating that alternative through the response analysis. All energy values are used as if given in the chosen isotropic frame. A different preferred frame or a directional law requires a separate treatment.

## 3. What an interaction adds

Kinematics supplies no lower bound on the transition probability. An arbitrarily small coupling on the relevant states can make a permitted process ineffective on the available path. Here is a quantitative check with a **particular extra theory**. Use the tree-level point-charge rates of [Klinkhamer and Schreck](https://arxiv.org/abs/0809.3217) in the form given by [Díaz and Klinkhamer, equations 2.5, 3.1–3.5 and 4.6](https://arxiv.org/pdf/1504.01324#page=5). Their isotropic modified Maxwell theory couples minimally to a Dirac field. Their fermion limiting speed is one, and their photon speed is $1/n$. Divide their momenta by $n$ while preserving energies and time. In our units

$$
c=n=\sqrt{\frac{1+\kappa}{1-\kappa}},\qquad \kappa=\frac{c^2-1}{c^2+1}.
$$

For a photon of energy $`K>K_*`$ their [decay width](https://arxiv.org/pdf/1504.01324#page=8) is

```math
\Gamma_\gamma=\frac{\alpha}{3}\frac{-\kappa}{1-\kappa^2}K
\sqrt{1-K_*^2/K^2}\left(2+K_*^2/K^2\right).
```

For a charge above threshold set $z=\omega/E$ and $b=\omega_{\max}/E$. The point-particle specialization with unit charge and momentum fraction one gives the partial width for $z\ge a$, with $`0\le a<b`$,

$$
\Gamma_e(a)=\frac{\alpha E^2}{\sqrt{E^2-m^2}}
\int_a^b\left[
\frac{2\kappa(1-z)}{1-\kappa^2}
-\frac{m^2}{E^2(1-\kappa)}
+\frac{\kappa z^2}{(1-\kappa^2)(1-\kappa)}
\right] dz .
$$

Consider two **different** hypothetical speed choices, each placing the relevant threshold at 99% of the chosen energy.

| Case | Calculated width in eV | Distance scale |
|---|---:|---:|
| 1.14 PeV photon | $4.78\times10^{-7}$ | 0.413 m |
| 12.04 TeV charge emitting at least 1% of its energy | $8.10\times10^{-9}$ | 24.4 m |

The distance is the initial speed times $\hbar/\Gamma$, converting photon speed to 299792458 m/s. For the photon this is an exponential attenuation length in the model. For the charge the maximum photon fraction is about 1.99%. The displayed length uses a **partial rate at fixed energy**. One such emission suffices to take the particle to or below threshold. Softer emissions can change the rate along the way. A full transport calculation would evolve those losses too. Both widths go to zero at their openings. The model illustrates why rapid loss can be plausible without proving a sharp cutoff for arbitrary interactions.

## 4. A cross-check on the two-beam experiment

For opposing photon energies $p,q$ forming the same free pair at its threshold, set $P=p-q$. Equal sharing gives

$$
(p+q)^2=4m^2+c^2P^2,\qquad
pq=m^2+\frac{c^2-1}{4}P^2 .
$$

The fractional change relative to the **rest product** $m^2$ from $P_1=174$ to $P_2=201$ MeV is $(c^2-1)(P_2^2-P_1^2)/(4m^2)$. These are illustrative total momenta near the R154 example, with no observed pair onsets. Conditional on the 1.14 PeV photon and 12.04 TeV lepton interpretations, the negative and positive extents are approximately $-7.79\times10^{-15}$ and $+1.75\times10^{-11}$. Even just the 100 GeV charged benchmark gives a positive extent of $2.53\times10^{-7}$.

Conversely a 1% fall would put $`K_*`$ at **1.006 GeV**. A 1% rise would put $`E_*`$ at **0.503 GeV**. The photon result follows directly by cancelling $m$ to obtain $`K_*^2=(P_2^2-P_1^2)/0.01`$. A large apparent drift should therefore prompt checks of acceptance, collision angles, other recoil channels and whether a constant speed difference can describe the data at all. The comparison does not constrain a freely varying dispersion outside the measured ranges or establish an exact universal speed.
