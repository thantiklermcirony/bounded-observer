[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Sky/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A distant thermometer and a clock inside one ion

[R105](../README.md) · [Line measurements](../../../../papers/observation-2026-12-24/Inside-R105/Sky/methanol.csv) · [Reproduction](../../../../papers/observation-2026-12-24/Inside-R105/Sky/check.py) · [Numerical results](../../../../papers/observation-2026-12-24/Inside-R105/Sky/results.txt)

The galaxy in front of quasar PKS 1830−211 lets us ask two questions about the same sky direction. Do different molecular frequencies shift together? Does the microwave background have the temperature expected from their redshift? **Both comparisons can succeed even when every material frequency changes by the same arbitrary factor.** The records constrain which standards can drift relative to one another. They do not determine the absolute history of a common mass scale.

One check below uses 22 measured velocities. A second uses a radiation temperature obtained by a different team. A third uses two transitions of trapped ytterbium on Earth. The last two use published estimates. No telescope spectra or laboratory time series were refitted here.

## 1. What a spectrum and a thermometer determine together

In R104 Volume the proposed signal was a light frequency divided by a material gap. Separate three factors at an absorption event.

* $P$ transfers a locally imprinted frequency to the receiver. Assume a common multiplicative transfer for the lines compared, after correcting any differential effects.
* $G$ multiplies the local transition frequencies relative to their laboratory values. First take a uniform multiplier for all the gaps, including those used as a thermometer.
* $\Theta$ is the ratio of the local characteristic thermal photon frequency to its present value, with both expressed in the same theoretical units.

A line of laboratory frequency $\nu_i$ arrives at $PG\nu_i$. A level population ratio in radiative equilibrium depends on energy spacing divided by temperature. With fixed dimensionless line physics, analyzing the population using today's spacing gives an inferred temperature ratio $\widehat\Theta=\Theta/G$. Consequently

$$
1+z_{\rm spec}=\frac{1}{PG},\qquad
\frac{\widehat\Theta}{1+z_{\rm spec}}=P\Theta .
$$

Thus this comparison tests the relation between thermal radiation and photon transport. It also tests any mismatch between the material scales used in the two measurements. For separate multipliers $G_z,G_T$ the final product becomes $P\Theta G_z/G_T$.

**Exact ambiguity.** At each event send

$$
(G,P,\Theta)\longmapsto(\lambda G,P/\lambda,\lambda\Theta),\qquad \lambda>0 .
$$

Both readings remain fixed. The same holds for every additional line sharing this scale. In logarithms the two independent records have null direction $(1,-1,1)$ in the displayed order. Even imposing $P\Theta=1$ does not remove it. This is a statement about the observation equations. A physical model realizing an arbitrary $\lambda$ while retaining the same dimensionless line physics still needs a separate argument.

Three equally spaced scalar ticks in R104 cancel a constant and a linear drift in log gain. A common multiplicative gap change contributes $-\Delta^2\log G$ to the log frequency ratio statistic at fixed light history. Repeating only the two spectral measurements above at more epochs cannot bound this term separately. A successful additional measurement must respond along the null direction, or a derived matter law must remove that freedom.

## 2. Radiation at a measured redshift

[Kotani et al.](https://doi.org/10.3847/1538-4357/ae0a1e) used four HCN transitions along the southwestern image of the quasar. Their [excitation analysis](https://arxiv.org/pdf/2509.20760#page=5) inferred $5.13\pm0.06$ K for the absorber at $z_{\rm spec}=0.88582$. Use the local temperature $2.72548\pm0.00057$ K from [Fixsen](https://arxiv.org/abs/0911.1955). Holding that redshift fixed and propagating the two temperature uncertainties independently gives

$$
T_0(1+z_{\rm spec})=5.139765\ {\rm K},\qquad
\frac{\widehat T}{T_0(1+z_{\rm spec})}=0.99810\pm0.01168.
$$

In the one-parameter description $\widehat T/T_0=(1+z_{\rm spec})^{1-\beta}$ this point gives $\beta=0.00300\pm0.01844$ by first-order propagation. It tests the product above to about 1.2 percent in that model. The absorber redshift is a supplied spectroscopic reference. The result describes one sightline and one epoch.

**What the thermometer assumes.** [Kotani et al., equations 4–6](https://arxiv.org/pdf/2509.20760#page=3) fit an excitation temperature and a column density from optical depths. They assume local thermodynamic equilibrium and negligible collisional excitation and identify the excitation temperature with the background temperature. The fit depends on level energies divided by temperature and on line factors proportional to $\nu^3/A$ for spontaneous decay rate $A$. Scaling all energies with $G$ has the effect used in section 1 if those line factors change only by a common multiplier that the free column density can absorb. Differential changes of line strengths, collisional excitation or a nonthermal population could invalidate that interpretation. The reported uncertainty also depends on how source coverage, saturation and temporal variability were handled.

## 3. How much relative drift can the lines hide?

[Muller et al., Tables 1, 2, A.1 and equation 4](https://arxiv.org/pdf/2105.08015#page=9) observed methanol in the same foreground system. Different transitions respond differently to the proton to electron mass ratio $\mu$. They also illuminate somewhat different columns of gas as the quasar changes. We use the southwestern sightline without assuming that HCN and methanol trace identical parcels. Joint temperature and mass-ratio analyses on this sightline predate this project, including [Ferreira et al., Table IV](https://arxiv.org/pdf/1405.0299#page=5).

The [data file](../../../../papers/observation-2026-12-24/Inside-R105/Sky/methanol.csv) joins the published fitted velocities, uncertainties and laboratory calibration uncertainties in metres per second to the [tabulated response coefficients and energies](https://arxiv.org/pdf/2105.08015#page=17). Rows follow Table 2. Dates are whole days after 10 July 2019. We use all 22 rows including both isotopes and repeat observations. There are 16 distinct frequencies. Lower level energies use the common reference printed in Table A.1.

Let $m$ denote $\Delta\mu/\mu$ in parts per million (ppm), using the sign in the paper's equation 4. The velocity term is $d_i m$, where $d_i=299.792458 K_i$ metres per second per ppm. This is the linear sensitivity model with fixed $K_i$. Giving every line the same extra velocity merely changes the intercept.

### Statistical replay

Weight by the inverse sum of the velocity and catalogue variances. Scale coefficient errors by the square root of reduced chi-square. Each row below retains the preceding terms. For the last row the frequency is the laboratory frequency divided by $1+z_{\rm spec}$.

| Additional terms beyond the response coefficient | Fitted $m$ (ppm) | Scaled standard error (ppm) | Reduced chi-square |
|---|---:|---:|---:|
| Constant | +0.299 | 0.315 | 27.05 |
| Add observing day | −0.132 | 0.147 | 5.26 |
| Add lower level energy | −0.185 | 0.120 | 3.46 |
| Add frequency | −0.116 | 0.258 | 3.64 |

The third fit closely reproduces the authors' [Table 3](https://arxiv.org/pdf/2105.08015#page=13) using the printed inputs. The day slope is $-8.05$ m/s per day. A single line at 303.367 GHz moved by $-310$ m/s between visits 38 days apart. Most of the apparent disagreement in the first row comes from ignoring when the measurements occurred.

If each repeated laboratory frequency shares the same catalogue error, the third fit gives $-0.150\pm0.127$ ppm. Including frequency as well gives $-0.022\pm0.272$ ppm. The data do not tightly separate a smooth frequency bias from the response to $\mu$. The poor residual fit and unknown correlations of the input line fits make Gaussian tail claims unreliable.

### A sharp conditional interval with no Gaussian assumption

Give every tuning and visit its own arbitrary velocity offset $b_j$, including separate offsets for the two visits to band 4. Allow an unknown linear energy slope $g$ and an unknown frequency slope $h$ common to all visits. Let $s_i$ be the fitted velocity uncertainty and $f_i$ the catalogue uncertainty, both from Table 2. With $\nu_i$ the laboratory frequency, impose

$$
v_i=d_i m+b_{j(i)}+g E_i+h\nu_i+L_{\nu_i}+\epsilon_i,\quad
|L_{\nu_i}|\le B f_i,\quad |\epsilon_i|\le B s_i+u .
$$

One catalogue shift $L$ serves every observation of the same line. The box multiplier $B$ and extra allowance $u$ in m/s are declared tolerance choices. They have no assigned probability. The rounded tabulated numbers are the input.

* At $B=2,u=0$ **no value fits**. One contrast requires $m\ge-0.06668$ ppm and another requires $m\le-0.60116$ ppm. This rejects that error and nuisance model, including its best possible mass variation.
* At $B=3,u=0$ the **entire feasible interval** is $[-1.661235345,\ 1.298895475]$ ppm to the shown precision. Zero and both signs of one ppm fit. Both signs of two ppm fail.
* At $B=3$, admitting $-2$ ppm needs an additional allowance of at least **7.52538 m/s** per row. For $+2$ ppm it takes **39.53014 m/s**. Both thresholds are attained. These small margins explain why a larger unmodelled velocity distortion matters.

**Certificate.** For three pairs observed within their respective visits, write $D$ for the three pair differences. Form $w=(DE)\times(D\nu)$ and choose its sign so $w\cdot Dd>0$. This cross product is only a way to compute three signed minors. It assumes no physical spatial geometry. The visit offsets and both slopes cancel. With $(i_p,j_p)$ the pair for component $p$,

```math
\left|w\cdot Dv-m\,w\cdot Dd\right|
\le\sum_p |w_p|\left[B(s_{i_p}+s_{j_p}+f_{i_p}+f_{j_p})+2u\right].
```

A search through triples of within-visit differences produced these short certificates. The CSV data rows start at one.

| Bound | Row pairs |
|---|---|
| Lower at both multipliers | (8,10), (13,14), (17,20) |
| Upper at three | (7,9), (7,10), (16,20) |
| Incompatible upper at two | (7,8), (8,10), (13,14) |

Each inequality is necessary by the triangle inequality. Necessity alone could overestimate the interval. For sufficiency the [script](../../../../papers/observation-2026-12-24/Inside-R105/Sky/check.py) solves for the two slopes at each proposed endpoint, constructs five offsets and one error per catalogue line, then checks all 22 residuals using rational arithmetic. Convex combinations give every intermediate solution. The same construction verifies both additional error thresholds. The interval is exact for this model of the printed data. Additional line-dependent shifts aligned with $K_i$ can mimic any $m$ if left unrestricted.

### Check the units before using the interval

The [published Table 2](https://www.aanda.org/articles/aa/pdf/2021/08/aa40531-21.pdf#page=9) lists a velocity allowance for each laboratory frequency. The [rest-frequency errors in Table A.1](https://www.aanda.org/articles/aa/pdf/2021/08/aa40531-21.pdf#page=17) permit a separate check. At fixed observed frequency, $1+z=\nu_{\rm rest}/\nu_{\rm obs}$ gives two distinct conventions,

```math
c\,\sigma_z=(1+z)c\frac{\sigma_{\rm rest}}{\nu_{\rm rest}},\qquad
\frac{c\,\sigma_z}{1+z}=c\frac{\sigma_{\rm rest}}{\nu_{\rm rest}}.
```

The first reproduces **all 22 printed allowances** when rounded to metres per second at the adopted redshift. The second measures the fractional frequency uncertainty appropriate to a small velocity in the absorber frame. For 12 kHz at 302369.773 MHz these give 22.44 and 11.90 m/s. The factor of 1.88582 matters.

As a sensitivity check, change only the catalogue allowances to the second convention. The day and energy fit becomes $-0.218\pm0.099$ ppm with reduced chi-square 4.61. At $B=3,u=0$, the new exact feasible interval is $[-0.403613093,\ 0.124234347]$ ppm rounded for display. The lower certificate uses (8,10), (13,14), (16,20). The upper uses (7,8), (13,14), (15,20). The script checks all 22 residuals at each endpoint again.

Both conventions admit zero. Whether one ppm is admissible depends on the error budget. This comparison fixes the velocity column and equation 4 as printed. Establishing a revised physical limit would require checking the original spectral velocity convention, the line fits and their covariance together.

## 4. A comparison in the same ion

[Filzinger et al., equations 4 and 10](https://arxiv.org/pdf/2301.03433#page=5) compared the E3 and E2 transitions in ytterbium ions and reported a solar potential sensitivity of the fine structure constant of $(-2.4\pm3.0)\times10^{-9}$. With their differential coefficient $-6.95$ and the [annual potential amplitude convention of Lange et al.](https://arxiv.org/pdf/2010.06620#page=4), $1.65\times10^{-10}$, the inferred fractional ratio cosine amplitude is $(2.75\pm3.44)\times10^{-18}$.

For a cosine sampled at its positive basis maximum and half a period either side, the predicted log second difference is $-4$ times its fitted amplitude to first order. This gives $(-1.10\pm1.38)\times10^{-17}$ for the differential annual component. It is a projection of a published fit onto a three-reading statistic. It is not three newly extracted clock samples. This constrains one periodic difference between material responses. A common shift cancels in their ratio, and an arbitrary nonlinear drift need not follow the solar template.

## 5. What would remove the ambiguity?

A proposed second standard can be tested on paper before building it. Assume two simultaneous lines have independently established responses $Z_1=PG$ and $Z_\kappa=PG^\kappa$, normalized by their respective laboratory frequencies. Here $\kappa$ is a response to the missing common factor. Different $K_i$ for $\mu$ do not supply such a response. For $\kappa\ne1$,

$$
\log P=\frac{\kappa\log Z_1-\log Z_\kappa}{\kappa-1},\qquad
|\delta\log P|\le\frac{|\kappa|e_1+e_\kappa}{|\kappa-1|},
$$

where $e_i$ bounds the individual absolute log error. In a homogeneous model with a fixed comoving receiver, no peculiar velocities and the usual photon transfer, $P$ is proportional to the scale factor at emission. Thus $1/P$ supplies the frequency factor in R104 with the material drift removed.

For the ideal zero-load R104 comparison, the log separation is $\log(2)/3$ at the specified centred ticks. The log second difference has coefficients $1,-2,1$, so two independent worst-case ranges separate if the bound above is below $\log(2)/24$. With $\kappa=1.1$ and equal per-line errors this requires each below $0.0013753$ in log units. At $\kappa=1$ no precision suffices. The numerical example is a design tolerance. The archive has no such established extra response, and the scalar marks and assumptions on propagation would also need to be tested.

### Keep the material cycles as well as the spectrum

The [source calculation](../Source/README.md) suggests a different measurement. It does not require a second chemical species. Suppose the same drifting gap emits the line and drives a cycle register. Let $x$ be scalar marks with $dx/d\tau=A/V$, independent of $G$, for proper time $\tau$ and constant $A>0$. Take the usual homogeneous transfer to a fixed reception scale $V_R$. For registered cycles $N$ and line reading $Z$,

$$
\frac{dN}{dx}=C G V,\qquad Z=G(V/V_R)^{1/3},\qquad
\boxed{\frac{dN/dx}{Z}=C V_R^{1/3}V^{2/3}} .
$$

The same power appears in the radiation phase of [Echo](../Echo/README.md). The unknown material factor cancels pointwise, even if its drift is nonlinear. At finite resolution $`\Delta N_I/\int_I Z\,dx`$ is the positive $Z$-weighted average of the rightmost expression. It lies between that expression's minimum and maximum on the window. If every volume in two outer windows exceeds every volume in the central window, the central reading must be smaller for **every** positive drift history. A monotone volume cannot produce that ordering on disjoint ordered windows. The [check](../../../../papers/observation-2026-12-24/Inside-R105/Sky/check.py) exercises this identity with two synthetic gain patterns.

This needs synchronized scalar labels and a cycle record from the emitting matter itself. Delivering all signals to a common reception scale requires a suitable arrangement of emitters on a light cone or an independently calibrated transfer between reception times. A free scalar rate unaffected by the drifting gap and a shared emission and counting response are substantive assumptions. A changing physical gap also changes source energy and possibly the history of $V$. The cancellation holds for the resulting kinematics and supplies no new field equation. None of the published spectra used here includes the required cycle record.

## Scope and replay

Run `python check.py` with Python 3.10 or later and NumPy. The [saved results](../../../../papers/observation-2026-12-24/Inside-R105/Sky/results.txt) reproduce the weighted fits, exact certificates, thermometer ratio and annual clock projection offline.

The observations constrain relative spectral changes, a radiation transfer product and one periodic clock response. They have no measured free scalar clock ticks across a minimum, no isolated comoving light mode sampled three times and no independent volume history. They provide **no evidence for a cosmic bounce**. An instrument proposal for R104 must explain what fixes the shared material scale relative to the light history before these tests can discriminate its candidate volumes.
