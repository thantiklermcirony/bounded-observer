# Four readings from an actual microwave resonator

**Daniel John Murray · The Bounded Observer · R190 · Instrument check**

[Guide](README.md) · [Offline and full replay](data.py) · [Pinned measurement](https://github.com/scikit-rf/scikit-rf/blob/22d6dc7bda37d14e6f5157686d64b4610b462776/doc/source/examples/qfactor/data/resonator_36mm.s2p)

Can a measured resonance be treated as an exact real response seen through a single unknown fractional-linear detector? **The recorded values miss that ideal even close to the peak.** Whether the discrepancy exceeds experimental uncertainty is unresolved. This frequency sweep tests an instrument assumption. The physical R190 experiment requires independently shifting the levels while keeping the probe and detector fixed.

## 1. Source and selection

The scikit-rf project describes measurements of three stripline resonators on printed circuit board material. Use the first specimen in its notebook, 36 mm, and the same complex transmission channel the authors fit. The exported two-port file calls this $S_{21}$, corresponding to physical $S_{43}$ on a Keysight N5242A. The instrument header is dated 13 September 2019. The sweep contains 401 evenly spaced points from 1 to 5 GHz. [Notebook at the pinned revision](https://github.com/scikit-rf/scikit-rf/blob/22d6dc7bda37d14e6f5157686d64b4610b462776/doc/source/examples/qfactor/Finding_Dk_Df_from_resonance_fitting.ipynb) · [Rendered analysis and fit values](https://scikit-rf.readthedocs.io/en/latest/examples/qfactor/Finding_Dk_Df_from_resonance_fitting.html)

Keep both source windows, 1.75–2.25 and 3.75–4.25 GHz. For a near-peak check take the source's recommended half-width $f_L/Q_L$ using its displayed first-pass fits $`(1960\,{\rm MHz},72.475)`$ and $`(3927\,{\rm MHz},74.018)`$. Include every four-point arithmetic progression with any positive integer stride in each window. No delay correction, smoothing, interpolation, outlier removal or fit to the cross-ratio was used. The windows were informed by the original measurements. This is an exploratory reanalysis, without a held-out sample.

## 2. What the test can exclude

For the four complex readings in increasing frequency order define

$$
 J=\frac{3(Y_2-Y_1)(Y_4-Y_3)}{(Y_4-Y_1)(Y_3-Y_2)} .
$$

If $Y=(aF+b)/(cF+d)$ with one nonsingular set of complex coefficients, each difference acquires a common determinant and two point-dependent denominators. All these factors cancel. Four distinct real latent values therefore yield real $J$. If $F$ itself is a single simple pole in an equally spaced variable, then $J=1$ by the same cancellation. The usual resonance variable $f/f_L-f_L/f$ is only approximately affine in frequency. Nonlinear **real** detuning can change $J$ away from one but cannot explain an imaginary part by itself. [scikit-rf resonance model](https://scikit-rf.readthedocs.io/en/latest/skrf/qfactor.html)

For example, at 1950, 1960, 1970 and 1980 MHz the recorded points give $J\approx1.0073711-0.0052753i$. The whole sweep check uses the following counts. Exclusion columns count quartets for which **no** perturbation up to the stated absolute error in each complex amplitude can make $J$ real, according to the sufficient bound below.

| Window (MHz) | Quartets | Median distance from 1 | Median imaginary magnitude | $10^{-16}$ | $10^{-6}$ | $10^{-5}$ |
|---|---:|---:|---:|---:|---:|---:|
| 1940–1980 | 2 | 0.0077445 | 0.0041786 | 2 | 2 | 0 |
| 3880–3980 | 15 | 0.0064937 | 0.0041248 | 15 | 12 | 0 |
| 1750–2250 | 408 | 0.1201389 | 0.0791555 | 408 | 357 | 38 |
| 3750–4250 | 408 | 0.0615529 | 0.0339509 | 408 | 366 | 127 |

Quartets overlap. The narrow tests are subsets of the wider tests. Counts are descriptive and cannot be treated as independent trials. The error sizes are sensitivity checks, not calibrated uncertainties of the instrument.

## 3. A bound independent of floating-point cancellation

Write $J=A/B$ using the displayed numerator and denominator. Let $m>0$ be a lower bound on the smallest modulus of the four complex differences. Errors of modulus at most $e$ per observation change each difference by at most $2e$. Expand the four-factor product $A\overline B$. The triangle inequality bounds its absolute change by $|A\overline B|[(1+2e/m)^4-1]$. Thus the imaginary part cannot vanish if

```math
 \frac{|\mathrm{Im}\,J|}{|J|}>(1+2e/m)^4-1 .
```

The script computes differences and ratios with exact rationals from the printed decimals. It bounds $m$ from below by flooring the minimum of the four infinity norms to a multiple of $10^{-12}$. It stores only derived quantities for the 17 narrow quartets. The real and imaginary parts of $J$ are floored to the same spacing. For the left side the numerator is decreased by one spacing in magnitude, clipped at zero, and the denominator is bounded above by the sum of the two stored magnitudes plus two spacings. All exclusion comparisons use rational arithmetic. Failure of the bound leaves consistency unresolved.

## 4. Reproduction and meaning

~~~text
python -B data.py
python -B data.py --fetch
python -B data.py --file /path/to/resonator_36mm.s2p
~~~

The default checks the 17 derived summaries offline. The other modes verify the source digest, recompute the summaries and analyze all 816 wide-window quartets. The fetch uses [the pinned Touchstone file](https://raw.githubusercontent.com/scikit-rf/scikit-rf/22d6dc7bda37d14e6f5157686d64b4610b462776/doc/source/examples/qfactor/data/resonator_36mm.s2p) in memory. Its SHA-256 is

~~~text
9fd37c4871cc79aa5aac9934a0c77eac739225c1e2825a393fd7603804ffd1d7
~~~

No raw data are redistributed. The measured trace demonstrates why a future test needs repeated sweeps, independently calibrated complex error bounds and a control for the detector's dependence on the dial. Noise, changing background, losses or other modes could contribute. These data do not discriminate gravitational or clock laws.
