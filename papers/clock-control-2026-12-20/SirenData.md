# Could GW170817 distinguish the two expansion histories?

[Two skies](TwoSkies.md) · [Calculation and data audit](SirenData.py) · [Replayed numbers](SirenData.txt)

**For this particular comparison, the uncertainty in the distance to the host galaxy NGC 4993 already exceeds the signal.** At a redshift of 0.01 the example predicts that, for the same electromagnetic distance of 40.7 megaparsecs, the two apparent gravitational-wave distances differ by 0.045 megaparsecs. The published host uncertainty used here is 52 times that difference. We checked the comparison against two public analyses of the same neutron-star merger.

## 1. What the two instruments would measure

Let $d$ be electromagnetic luminosity distance and $x$ the distance inferred from gravitational-wave strain using the general-relativistic source template. Suppose that generation, polarization content and detector response keep this calibration, photons propagate transparently and the stellar luminosity calibration transfers unchanged. In the high-frequency tensor approximation with no mode conversion, use the [geometric-optics endpoint rule of Dalang, Fleury and Lombriser, Eq. 69](https://arxiv.org/pdf/1912.06117#page=9). With effective Planck mass squared proportional to $D=f'(R)$, and local values at both endpoints equal to the cosmological ones,

$$
 \Xi(z)=\frac{x}{d}=\sqrt{\frac{D(0)}{D(z)}}.
$$

**[D] Size of the signal.** In [Two skies, sections 2 and 4](TwoSkies.md), $D=1+R^2/162$ and $R(0)=9$. The derivatives of $R$ with respect to redshift are initially 0 and 3, hence $\Xi_A-\Xi_B=z/9+O(z^2)$. Numerical integration at $z=0.01$ gives $\Xi_A=1.00002471$ and $\Xi_B=0.99891266$. The calculation checks the first derivative and repeats with 16 and 32 steps.

This is a benchmark at the event's scale. [Abbott et al., sections II and III](https://arxiv.org/pdf/1805.11579#page=5) use a geocentric redshift of 0.0099. Inferring cosmological redshift needs a velocity model. We keep $d$ free to isolate the distance ratio. This test leaves the expansion rate unspecified and makes no claim about the physical viability of either example.

## 2. Independent distance calibrations

**Light.** The surface brightness of an unresolved galaxy fluctuates with the number and brightness of its stars in each image element. [Cantiello et al., equations 1 and 3 and Table 1](https://arxiv.org/pdf/1801.06080#page=6) calibrated these fluctuations using galaxy colors and a distance scale tied to Cepheids. Combining the two F110W apparent magnitudes by inverse variance, and separately the two absolute calibrations, gives $m-M=33.0463$ mag. Thus $d=10^{(m-M-25)/5}$ Mpc gives 40.67 Mpc. The published distance is $40.7\pm1.4$ Mpc with a further 1.9 Mpc systematic uncertainty. We use the same single-event Gaussian approximation as Abbott et al., section III A, with mean $\mu=40.7$ and width $\sigma=2.36$ Mpc. A shared calibration error remains correlated across events. Combining both infrared bands as independent distances would count some data twice.

**Waves.** We used both PhenomPNRT posterior files in [LIGO–Virgo release P1800061-v11](https://dcc.ligo.org/LIGO-P1800061/public/). The wave analyses fix the optical sky position and use a distance prior proportional to $x^2$. We avoid the version already conditioned on the host distance in [Figure 4](https://arxiv.org/pdf/1805.11579#page=7). Calibration uncertainty is included in the original analysis. In the low-spin samples the median $x$ lies between 35.5 and 35.6 Mpc for $0.7\le|\cos\theta_{JN}|<0.8$, and between 44.0 and 44.1 Mpc for $0.9\le|\cos\theta_{JN}|<1$. Here $\theta_{JN}$ is the angle between total angular momentum and the line of sight. Orientation changes how much strain reaches the instruments for the same distance. The two files use different limits on the dimensionless component spins, which affect the allowed precession and the inferred orientation.

## 3. Replaying the comparison

**[D]** Assume the two measurements of the same source distance are conditionally independent given the true distance and the fixed calibrations. Hold the other waveform priors fixed. Let $L(x)$ be the marginalized wave likelihood. The released draws sample $p(x)\propto x^2 L(x)$. To average $L(\Xi d)$ over the Gaussian host distance distribution restricted to positive distances, substitute $x=\Xi d$ and divide out the original prior. On the sampled support the resulting score, up to common normalization, is

$$
 S(\Xi)=\frac{1}{N}\sum_i
 \frac{\exp[-(x_i/\Xi-\mu)^2/(2\sigma^2)]}{\Xi x_i^2}.
$$

| Component spin cap | Draws | $S(\Xi_A)/S(\Xi_B)$ using bin centers | Range allowing motion inside bins |
|---|---:|---:|---:|
| 0.05 | 3,952 | 0.99929 | 0.99844 to 1.00012 |
| 0.89 | 9,117 | 1.00133 | 1.00051 to 1.00218 |

**Empirical result.** Neither analysis meaningfully separates the two amplitude factors. Even moving the assumed host mean by 1.9 Mpc in either direction at fixed width keeps the score ratios within 0.004 of unity. These are sensitivity checks on one event. The scores omit population and detection selection, changes to the source physics and the expansion histories' other predictions. They cannot supply odds for the full theories.

**[P] A limit even with perfect wave amplitude and orientation.** For an idealized test fix the same exact $x=40.7$ Mpc in both alternatives and give them equal prior probability. The only further datum is a Gaussian optical distance with common width $\sigma$ and means $x/\Xi_A$ and $x/\Xi_B$. The optimal rule chooses the nearer mean because that maximizes the density at every reading. Integrating to their midpoint gives success probability $\Phi(x|1/\Xi_A-1/\Xi_B|/(2\sigma))=0.50383$ with $\Phi$ the standard normal cumulative distribution. Reaching 95% success would require $\sigma\le x|1/\Xi_A-1/\Xi_B|/(2\Phi^{-1}(0.95))$, about 0.01377 Mpc or 0.034%. This bound concerns that conditional experiment alone.

## 4. What would break the ambiguity?

An unknown common multiplicative strain gain $g$ changes the inferred ratio to $x/d=\Xi/g$. A gain ratio $g_A/g_B=1.00111326$ makes the alternatives coincide here. With a shared gain, two redshifts can remove it by dividing their measured ratios. Independent gains or a redshift-dependent source amplitude can mimic the signal again. The comparison needs independently checked source physics, stellar calibration and detector stability. If local screening restores the same effective Planck mass at both endpoints, [the propagation signal itself can vanish](https://arxiv.org/abs/1906.12333) even for a varying background.

**Reproduction.** Run `python -B SirenData.py` offline. The script includes the derived 0.1 Mpc histograms and inclination summaries. It bounds the difference of the two scores bin by bin using the extrema of the quadratic log weight ratio and bounds on the positive denominator. The ranges describe bin placement only. Sampling and model uncertainties are separate. Add `--archive` to verify both source hashes, reconstruct all counts and check the unbinned ratios against those ranges. Both files passed. The calculation starts from released posterior samples and published photometry.
