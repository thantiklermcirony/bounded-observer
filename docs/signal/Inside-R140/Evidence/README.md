[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R140/Evidence/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Does a phase-conjugating signal come with enough empty-input noise?

**Two directions through a laboratory amplifier give estimated ratios of 0.853 and 0.891 for conjugating gain divided by empty-input occupation.** The proposed ceiling is one. The laboratory comparison uses a linear model to connect finite displacements to a derivative. A second experiment checks stimulated versus spontaneous photon counts with an independently calibrated source, but leaves the conjugating phase unmeasured.

[Calculation](../../../../papers/signal-2026-12-25/Inside-R140/Evidence/check.py) · [Numerical output](../../../../papers/signal-2026-12-25/Inside-R140/Evidence/check.txt)

## 1. What would count as a test?

Let $z=x+ip$ be a normalized coherent input. For one fixed output mode $b$ write the change of its mean as $u z+\beta\bar z+O(|z|^2)$. Conjugation reverses the sign of one quadrature. A passive copy of the input contributes to $u$ instead. R139 gives

$$
|\beta|^2\le n_c=\langle b^\dagger b\rangle_0-|\langle b\rangle_0|^2\le n_0.
$$

Here zero means an empty probe with the apparatus still working. For an independently prepared probe and a common isometric evolution, let $\Psi_j$ be the joint output from input number $j$. The coefficient is $\langle\Psi_1|b|\Psi_0\rangle$. Orthogonality allows subtraction of the empty mean and Cauchy–Schwarz gives the bound. An experimental check must estimate the two sides using distinct observations.

## 2. Displacing one optical mode and measuring the other

Yoshikawa and colleagues used squeezed auxiliary beams, homodyne measurements and feedforward to make a two-port amplifier. They measured both outputs with empty inputs, then displaced each of the four input quadratures in turn. Their phase scans show the reflected idler displacement. [Yoshikawa et al., Physical Review A 83, 052307 (2011)](https://doi.org/10.1103/PhysRevA.83.052307), [Figs. 2–5](https://arxiv.org/pdf/1101.1139#page=8), [Figs. 6–7](https://arxiv.org/pdf/1101.1139#page=9).

For $b=X+iP$ the vacuum variances are $1/4$ each. Let $V_X,V_P$ be the empty-output noise powers in units of the corresponding shot noise. In matched quadrature modes, $n_c=(V_X+V_P-2)/4$. The subtraction removes the vacuum contribution. For a zero-mean empty output, $n_c=n_0$.

Let $M$ be the real two-by-two map from input means to idler means. For drive $j$ and output $i$ the finite-displacement estimate is

$$
\widehat{M_{ij}^2}=\frac{P_{i,\rm excited}-P_{i,\rm empty}}{P_{j,\rm input}-1}.
$$

All powers here are linear ratios to shot noise. This step assumes coherent inputs with vacuum noise, unchanged output noise under a displacement, and the same signal normalization in both measurements. The experiment measured the inputs by changing the beam splitter settings and disabling feedforward. The spectra are at 1.34 MHz with 30 kHz resolution bandwidth. [Experimental settings and calibration](https://arxiv.org/pdf/1101.1139#page=7).

From $X+iP$ the conjugating term obeys

$$
4|\beta|^2=(M_{Xx}-M_{Pp})^2+(M_{Px}+M_{Xp})^2
\le 2\sum_{ij} M_{ij}^2 .
$$

The phase scans support opposite signs on the diagonal. Neglecting cross-quadrature mixing gives the estimate $(\sqrt{\widehat{M_{Xx}^2}}+\sqrt{\widehat{M_{Pp}^2}})^2/4$. The replay uses the measured powers throughout, without inserting the nominal gain of two.

| Signal → idler | $V_X$ | $V_P$ | $n_c$ | Estimated $\lvert\beta\rvert^2$ | Ratio to $n_c$ |
|---|---:|---:|---:|---:|---:|
| 1 → 2 | 3.401 | 3.260 | 1.165 | 0.993 | 0.853 |
| 2 → 1 | 3.437 | 3.146 | 1.146 | 1.021 | 0.891 |

**A second readout disagrees on magnitude.** The centres of the measured phase-space ellipses give signed ratios of idler to input displacement of $(0.897,-0.874)$ and $(1.008,-1.080)$. With the same diagonal assumption they imply squared conjugating responses of 0.784 and 1.090. The signs support conjugation, but the first magnitude differs appreciably from the power estimate. Each phase scan uses just one input vector, so it cannot separate a small axis rotation from a gain change. We retain both results and do not combine the lock-in means with the spectrum analyzer's noise as if the filters were identical. [Figs. 3(a) and 5(a)](https://arxiv.org/pdf/1101.1139#page=8).

**A sign-independent check.** All four estimated off-diagonal squared responses have magnitude below 0.0033. Two are slightly negative after subtraction, indicating measurement scatter. If every squared response is within 0.01 of its estimate, the inequality above bounds $|\beta|^2$ by 1.015 and 1.043 respectively, still below the measured empty estimates. This is a sensitivity example with the empty estimates held fixed. The paper does not establish a 0.01 error bound.

**What remains conditional.** There is one nonzero drive per input direction. A local derivative needs linearity or additional small drives of both signs. A coherent tone and a noise spectrum must refer to the same normalized temporal and sideband modes. The calculation assumes the reported shot-noise calibration and effective linear power averaging. The authors identify propagation loss, imperfect visibility and electronic dark noise. They do not provide the complete covariance of the power differences. Increasing the estimated conjugating powers relative to the inferred occupations by only 0.69 or 0.50 dB respectively would reach equality. These results give a conditional consistency check, with no significance level. [Apparatus](https://arxiv.org/pdf/1101.1139#page=7), [discussion of signs and linearity](https://arxiv.org/pdf/1101.1139#page=10).

## 3. A separate check using spontaneous downconversion

Migdall and colleagues illuminated a crystal with an argon laser and opened or closed a shutter on infrared light from an arc. They measured the visible output and separately compared the arc with a blackbody using an infrared spectrometer. Let $R=(C_{\rm open}-C_{\rm closed})/C_{\rm closed}$ for background-corrected visible counts, $\tau$ be infrared throughput including overlap, and $n$ the conventional, band-averaged arc radiance in photons per mode. [Migdall et al., Applied Optics 37 (1998), Eqs. 6–8](https://physics.nist.gov/Divisions/Div844/publications/migdall/applopt37.pdf#page=2), [Table 2](https://physics.nist.gov/Divisions/Div844/publications/migdall/applopt37.pdf#page=6).

In the ideal pair model the visible mean is $g(1+\tau n)$, with $g$ the spontaneous occupation. Thus $R=\tau n$. The independent input is the conventional radiance column. Reusing the radiance inferred from the correlated counts would force agreement.

| Infrared wavelength | Measured $R$ | Predicted $\tau n$ | $R/(\tau n)$ |
|---|---:|---:|---:|
| 3.415 μm | 0.4381 | 0.4502 | 0.9731 ± 0.0170 |
| 4.772 μm | 0.9380 | 0.9717 | 0.9654 ± 0.0359 |

Widths propagate Table 2's fractional standard uncertainties in quadrature to first order, treating the three inputs as independent. The 3.415 μm filter transmission used a relative in-place downconversion measurement, and spectral weighting matters. The calibration is partly shared. Omitting throughput would give misleading ratios of 0.723 and 0.570. [Transmission measurements](https://physics.nist.gov/Divisions/Div844/publications/migdall/applopt37.pdf#page=6), [conventional calibration](https://physics.nist.gov/Divisions/Div844/publications/migdall/applopt37.pdf#page=8).

This second result checks a **population ratio**. To see the limitation, follow an ideal converter by an unrecorded output phase flip with probability $1/2$. Every count and both ratios remain identical, while the mean conjugating derivative falls to zero. Moreover, the arc fills many modes. These data cannot identify $|\beta|^2$ for a particular coherent packet.

## Reproduction and decisive next observation

Run `python check.py` offline. Pass a local copy of [Yoshikawa's PDF](https://arxiv.org/pdf/1101.1139) as the optional sole argument to verify the power table. The script reads all 56 vector traces of Fig. 7, removes repeated joins, converts 401 coordinates per trace from dB to linear power, averages, and divides by the corresponding cyan shot trace. Blue empty traces are reused by the paper. The plotted coordinates are neither independent trials nor raw voltages. The second comparison uses Table 2 directly.

The decisive measurements would use the same packet filter for an empty run and for several decreasing displacements $\pm s,\pm i s$. Record both output quadratures and subtract the empty mean. If $m(z)=\langle b\rangle_z$, estimate $[m(s)-m(-s)+i(m(is)-m(-is))]/(4s)$ and check convergence against the independently measured empty variance. Both experiments used external power. Neither measures an isolated clock's energy loss, its residual coherence or a persistent record.
