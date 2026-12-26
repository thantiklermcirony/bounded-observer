# How much geometry can one scattering experiment see?

**Daniel John Murray · R193 · Published data and a proposed test**

[The transfer theorem](Transfer.md) · [Offline calculation](data.py)

An electron collides with a laser photon. The most energetic outgoing photon is extremely sensitive to small differences between how electrons and light propagate. At GRAAL the beam direction swept around with Earth. That sweep tested two combinations of directional effects with high precision. **The same orientation can hide an entire family of mismatches.** Here is an example, and a way to reveal it with the opposite orientation.

## 1 · Published measurement

The GRAAL team at the European Synchrotron Radiation Facility used the scattered electron spectrum to infer the Compton edge. Their analysis of 14,765 spectra reported a 95% upper limit of $2.5\times10^{-6}$ on the fractional sidereal modulation amplitude. Their likelihood included the phase-dependent attenuation from correcting thermal drift. We use the reported limit once, with no further correction for that attenuation. [Bocquet et al., Physical Review Letters 104, 241601 (2010)](https://doi.org/10.1103/PhysRevLett.104.241601) · [Author manuscript, Eqs. (1)–(9)](https://arxiv.org/pdf/1005.5230v2)

In the paper's restricted minimal Standard-Model Extension analysis, the 95% upper limit is $1.6\times10^{-14}$ on

$$
 \sqrt{[2c_{TX}-(\widetilde\kappa_{o+})^{YZ}]^2+
       [2c_{TY}-(\widetilde\kappa_{o+})^{ZX}]^2}.
$$

This is a **relative** electron–photon quantity. A change of coordinate convention moves contributions between sectors. The time-independent part along Earth's axis is absorbed in the edge offset. This particular fit does not measure a universal absolute speed, or constrain every difference of cones.

### Numerical audit

Use the paper's printed $m=511$ keV, incident electron momentum $p=6030$ MeV, incident photon momentum $k=3.5$ eV, and projection $\rho=0.91$ from Eq. (4), in units where the electron limiting speed is one. Equations (3)–(4) give the leading gain

$$
 K_0=\frac{2(p/m)^2}{(1+4pk/m^2)^2}
     =1.590403229\times10^8 .
$$

Dividing the reported amplitude limit by $\rho K_0$ gives **$1.7274\times10^{-14}$**. Dropping the projection would give $1.5719\times10^{-14}$. We cannot reproduce the final printed coefficient from all the displayed factors together. The latter arithmetic observation does not explain what the authors actually did. Retain their published result separately. This replay uses rounded summary values and does not reconstruct the experimental likelihood.

For a conservative sensitivity check, deliberately vary the mass by 0.5 keV, electron momentum by 5 MeV, laser momentum by 0.05 eV and projection by 0.005 in either direction. Allow $0.05\times10^{-6}$ upward rounding in the amplitude. The weakest conversion in this assumed box is below $1.8\times10^{-14}$. The extrema occur at corners since $m^2>4pk$ throughout. Allowing a further cancelling modulation of $0.5\times10^{-6}$ gives a ceiling below $2.2\times10^{-14}$. These are explicit stress assumptions. They have no independent confidence level or experimental calibration.

## 2 · A physical ambiguity in a sidereal fit

To see what matters for a possible mismatch of spatial metrics, use a more general illustrative dispersion. Keep the electron conventional, $E(p)=\sqrt{m^2+p^2}$. Let a photon of momentum $k n$ have energy

```math
 \omega(k n)= k\left[u\cdot n+\sqrt{1+2 n^\top H n}\right],
 \qquad \|n\|=1 .
```

The odd perturbation $u$ and small symmetric even perturbation $H$ are relative to the electron coordinates. This example has an actual quadratic cone, $(\omega-u\cdot p_\gamma)^2=p_\gamma^\top(I+2H)p_\gamma$. The conventional approximation corresponds to $u=H=0$. For $H=0$, $u$ has the opposite sign to the photon vector in Eq. (1) of the GRAAL paper in its electron convention.

Take fixed incident momenta $p n$ and $-k n$, collinear backscatter $L n$ and additive energy and momentum. At zero perturbation, conservation gives

$$
 L=\frac{k[E(p)+p]}{E(p)-p+2k},\qquad
 v_f=\frac{p-k-L}{E(p-k-L)} .
$$

Differentiate $E(p)+\omega(-k n)=E(p-k-L)+\omega(L n)$ at zero perturbation. To first order,

$$
 \frac{\delta L}{L}=-K\left(u\cdot n+\alpha n^\top H n\right),
 \qquad K=\frac{1+k/L}{1-v_f},\qquad
 \alpha=\frac{L-k}{L+k}.
$$

The gain $K=1.590403242\times10^8$ from the exact collinear differential agrees closely with the high-energy approximation. This does not remove the numerical discrepancy above. The observable here is the inferred outgoing photon **momentum**. We have assumed that the added shear leaves the laser, magnetic field, spectrometer calibration and edge selection sufficiently unchanged. Those assumptions would require checking before any new experimental interpretation.

Use the representative unit scan $n=(\rho\cos\phi,\rho\sin\phi,z)$ with $z=\sqrt{1-\rho^2}$. This normalizes the rounded geometry in the paper. Write $u_\perp=(u_X,u_Y)$, $h=(H_{XZ},H_{YZ})$. The cosine and sine amplitudes of the first harmonic form the vector

$$
 D_z=-K\rho\left(u_\perp+2\alpha z h\right).
$$

Thus a purely even shear with $u=0$ would have a sensitivity scale $`\|h\|\simeq 2.08\times10^{-14}`$ for the quoted amplitude, conditional on the response model. If both perturbations are allowed, the measurement cannot resolve them separately at this order. Other entries of $H$ enter a constant or a second harmonic.

**Synthetic counterexample.** Set $u_X=2\times10^{-13}$ and $H_{XZ}=H_{ZX}=-u_X/(2\alpha z)$, with all other entries zero. The two effects cancel at the original tilt. The script solves the nonlinear collinear equation at 48 phases with 80-digit decimal arithmetic. The fractional changes are below $10^{-15}$ at those sampled phases. At the opposite tilt the half-difference between the two extreme azimuth readings is $5.7891\times10^{-5}$, over 23 times the published amplitude limit. This is a constructed example in one channel, with no assertion that independent observations allow these parameters.

**A discriminating comparison.** Reverse both incident beams and align the sidereal phases by a half-turn so the transverse directions match. This provides $D_{-z}$. Summing the two harmonic vectors recovers $-2K\rho u_\perp$, and subtracting recovers $-4K\rho\alpha z h$. The phases must be registered, and the two directions need independent controls for drift, field response and orbit. Published upper bounds alone cannot perform this signed subtraction. An axis-aligned odd shift, a constant isotropic mismatch and other invisible terms still require different tests.

## 3 · A separate design question for the transfer theorem

Would the same collisions give enough different transfers to check two frame maps against each other? In the conventional edge geometry the photon gains energy $L-k$ and momentum $(L+k)n$. Divide by the common momentum magnitude to obtain columns $q=(\alpha,n)$. At a fixed laser line and beam momentum, every column of a single ideal sidereal scan satisfies

$$
 z q_0-\alpha q_Z=0.
$$

Thus all columns together have rank at most three in a four-dimensional transfer space. Even infinitely many perfectly measured points on that circle cannot determine a general linear map. For instance adding any vector times the row $(z,0,0,-\alpha)$ to a fitted matrix leaves every predicted transfer unchanged. Small perturbations preserve invertibility. This concerns the linear identification step before imposing extra restrictions on the maps.

### Four transfers that cover the space

Keep the two opposite tilts. Take two azimuths on each, with spatial directions $(\pm\rho,0,z)$ and $(0,\pm\rho,-z)$. For their four columns $X$,

```math
 \frac{X X^\top}{4} =
 \mathrm{diag}\!\left(\alpha^2,\frac{\rho^2}{2},\frac{\rho^2}{2},z^2\right).
```

If a **single** pair of candidate maps $T,R$ gives $`\|(T-R)q_j\|\le\epsilon`$ for every known column, then the Frobenius norm of the four-column discrepancy is at most $2\epsilon$. Consequently

```math
 \|T-R\|_{\rm op} \le
 \frac{\epsilon}{\min(|\alpha|,\rho/\sqrt2,|z|)}.
```

The factor is about 2.412 at the representative GRAAL tilt. A choice $|z|=1/\sqrt3$ yields the vertices of a regular tetrahedron and reduces the factor to $\sqrt3$. This maximizes the smallest singular value divided by the square root of the sample size among equal-weight designs with unit spatial columns and fixed $|\alpha|\ge1/\sqrt3$. Indeed the three spatial rows have total squared length equal to the number of columns, so at least one row has mean square at most $1/3$. The least eigenvalue of the normalized Gram matrix cannot exceed that diagonal entry. The tetrahedral design attains it.

This optimality is specific to the transfer matrix and its chosen error norm. It does not optimize the experimental count rate, the harmonic fit or uncertainties in the input columns. For uncertain transfers use the two-table bound in [the theorem](Transfer.md).

### Could the other laser lines replace reversal?

The [GRAAL spectrum in Fig. 2](https://arxiv.org/pdf/1005.5230v2#page=3) shows groups near 364, 351 and 333 nm. Suppose the two outer groups each supplied an evenly spaced full azimuth scan, with equal weights and the same tilt. Scale the quoted 3.5 eV at 351 nm by the inverse wavelength ratios for an illustrative calculation. Since $\alpha=(p-k)/[E(p)+k]$, the two time components differ by only $1.04\times10^{-10}$.

The normalized Gram matrix now has a time–axis block with trace $(\alpha_1^2+\alpha_2^2)/2+z^2$ and determinant $z^2(\alpha_1-\alpha_2)^2/4$. Its smaller eigenvalue is positive. Yet the reciprocal square root of that eigenvalue, the corresponding worst-case error factor, is about **50 billion**. The two lines formally restore rank while leaving the missing direction extremely poorly determined. In the idealized transfer design a change of orientation is vastly more effective. The published analysis did not perform this hypothetical four-vector experiment.

**What is missing from the published measurement?** The orientation sweep involves different collisions. It does not supply descriptions of each event in several moving frames. Testing the transfer theorem would need independently calibrated incoming and outgoing momenta in both sectors, auxiliary recoil accounting, and independent tests of the same candidate changes of frame on all four preparations. Inferring the photon transfer by subtracting electron measurements and then using the agreement to certify conservation would be circular. The published scalar edge limit cannot be inserted for $\epsilon$ in the matrix bound.

## Replay

Run **python -B data.py** with the standard library and assertions enabled. The first calculation audits the published summary. The extensions, cancellation example, tilt comparison and transfer design are model calculations. No raw spectra were fitted here.
