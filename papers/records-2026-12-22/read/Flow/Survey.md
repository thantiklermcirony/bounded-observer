[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Survey.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can the initial pattern be written in velocities?

[Guide](README.md) · [Signed transfers](../../collection/Flow/survey.txt) · [Calculation](../../collection/Flow/survey.py) · [Transport equations](../../collection/Departure/evolve.py) · [Galaxy test](../Departure/Test.md)

**Yes for the tested galaxy summaries.** Start at $Y=10600$ with zero initial loading perturbations, zero total momentum and zero initial potential, but let different kinds of matter move relative to one another. The motions alone can generate enough structure to fit both BOSS regions with the same smooth tracer law. Allow a perturbation of expansion as well and a constant tracer bias can work.

These examples were selected after examining the galaxy data. They use prescribed coherent initial spectra. They do not explain how the velocities were prepared, or show that the same mixtures give acceptable microwave skies.

## 1. Initial states that obey the constraint

Keep the [previous calibration](../Imprint/Plasma.md), conformal expansion rate $\mathcal H$, frequency $b=k s_V$ and [transformed variables](../Imprint/Angular.md). The subscript $p$ denotes the plasma of photons and baryons with equal initial velocity and adiabatic density relation. The other two components are cold matter $c$ and free radiation $\nu$. In the solver's units define

$$
 W_p=3BY+4GY^2,\quad W_c=3C_0Y,\quad W_\nu=4NY^2,\quad J=\sum_i W_i.
$$

At the selected start these weights are 28.72909, 9.07992 and 18.66612. Write the density contrasts of nonrelativistic components as $3(P+\zeta_i)$ and the radiation temperature monopoles as $P+\zeta_i$. Use $V_i$ for scalar velocity amplitudes with radiation dipoles $V_i/\sqrt3$ in the solver's convention. The density source is $3\sum_i W_i(P+\zeta_i)/2$ and the momentum source is $\sum_i W_i V_i/2$. Substitution in the [energy constraint](../Departure/Accuracy.md) fixes

$$
 P=-\frac{3}{2b^2+3J}\left(\sum_i W_i\zeta_i+
 \frac{\mathcal H}{b}\sum_i W_i V_i\right).
$$

Define $e=(1,1,1)$, $p=(1,0,-W_p/W_\nu)$ and $c=(0,1,-W_c/W_\nu)$ in this species order. The last two vectors have zero weighted sum. The three together span the possible common and relative patterns in each triplet. All seven states have zero initial marker perturbation and marker derivative. The other radiation multipoles and polarization vanish initially except as listed.

| Column | $\zeta$ | $V$ | Neutrino quadrupole |
|---|---|---|---:|
| 0 | $e$ | 0 | 0 |
| 1 | 0 | $p$ | 0 |
| 2 | 0 | $c$ | 0 |
| 3 | 0 | $e$ | 0 |
| 4 | $p$ | 0 | 0 |
| 5 | $c$ | 0 | 0 |
| 6 | 0 | 0 | 1 |

Column 0 reproduces the earlier [seed](../Imprint/Seed.md) at linear order. Column 3 has $P=-3\mathcal H J/[b(2b^2+3J)]$ with perturbed expansion. Column 6 has zero $P$ at that instant, while radiation shear enters the slip and hence the evolution. The basis is restricted to these states and leaves out other initial stresses and relative modes.

## 2. Add signed responses before squaring

The [table](../../collection/Flow/survey.txt) contains the signed matter contrast $\Delta$, cold infall response $u_c$ and baryon infall response $u_b$ at $1+z=1.61$ per unit input. For a coherent mixture sum each response against the coefficients. The density, cross and velocity powers are

```math
 (M,F,D)=\frac{2\pi^2}{k^3}\exp(3.044)\,10^{-10}
 \left(\frac{k s_V}{0.05\,r_d}\right)^{-0.0351}
 (\Delta^2,\Delta u_c,u_c^2),
```

with $s_V=100.75851888$, $r_d=147.76460497$ Mpc and numerical $k$ in fiducial $`h\,{\rm Mpc}^{-1}`$. This assumes one shared random field. Opposite signs can cancel. A covariance of independent inputs would instead require propagating their covariance.

Use the [existing DR12 response and mock covariance](../Selection/Multipoles.md) for the [Beutler and McDonald products](https://arxiv.org/abs/2106.06324). Apply the [previous eight-node test](../Departure/Test.md), including the nominal shot subtraction. For a bias $b_g$ the multipole inputs are $(b_g^2 M,b_g F,D)$. The chosen tolerance is $Q\le36$ in each cap, with no calibrated probability attached.

## 3. Two instructive velocity mixtures

**Balanced motion.** Use coefficients $(0,-1,-2,0,0,0,0)$. The velocity triplet is $(-1,-2,(W_p+2W_c)/W_\nu)$, about $(-1,-2,2.51)$. All $\zeta_i$ and $P$ vanish, as do the initial density perturbations and total momentum at linear order. The continuity equations still contain the separate velocities. For example the initial derivative of the cold density contrast in conformal time is $-b V_c$ since $P'=0$. Radiation streams and experiences pressure while cold matter does not. The cancellation on the first slice need not persist.

**Motion with perturbed expansion.** Set the velocity triplet to $(-1,-2,5)$ with all $\zeta_i=0$. Its weighted mean is $v=0.822337911$. The coefficients on columns 1–3 are $(-1-v,-2-v,v)$. The constraint now supplies an initial potential and density perturbations. The integers are transfer coefficients, not speeds in units of light. With the input spectrum above the largest initial species rms per natural log interval is $2.34\times10^{-4}$ over the sampled nodes. The initial potential rms per log interval ranges from $7.29\times10^{-6}$ to $5.50\times10^{-5}$.

| Input | Separate best constant biases, north / south $Q$ | Smooth bias fitted in north, applied to both, north / south $Q$ |
|---|---:|---:|
| Original density seed | 804.79 / 253.23 | 19.17 / 26.91 |
| Balanced motion | 109.51 / 80.92 | 27.99 / 32.57 |
| Motion with perturbed expansion | 25.07 / 24.62 | 24.28 / 26.82 |

The smooth bias is $b_g(k)=b_0+(b_{\rm high}-b_0)(k/0.10)^2$. Its fitted endpoints in the balanced example are 3.617 and 2.931. For the other velocity mixture the northern best constant bias 3.0233 gives **25.07 / 25.14** when carried unchanged to the south.

Even a common round value $b_g=3$ gives 26.71 / 24.62 for the second mixture. Hold this value, $V_p=-1$, $V_c=-2$ and the spectrum fixed. Vary only $V_\nu$. Each cap has a whitened residual quadratic in $V_\nu$ because the signed responses are linear. The squared distance minus 36 is a quartic. Solving for all real crossings yields the intervals 4.50393–5.53151 north and 4.28243–6.18649 south. The interval is conditional on every fixed input. Choosing simple numbers after inspecting the data does not turn them into independent predictions.

## 4. Accuracy and replay

The eight nodes each contain seven independently integrated responses, with angular order 48, relative tolerance $10^{-9}$ and [the same matter and radiation equations](../../collection/Departure/evolve.py). Sampling the normalized constraint at 49 points per integration stage gives a maximum below $9.7\times10^{-9}$, with terminal errors below $4.5\times10^{-12}$. The original seed powers agree with the archived [motion table](../../collection/Departure/motion.txt) to within $4.6\times10^{-8}$ fractionally.

At both band edges the replay also evolves the two velocity mixtures and a combination using all seven states directly with an [undamped, extended hierarchy](../Departure/Accuracy.md). It uses 80 orders early, then at least 323 after the switch, with relative tolerance $10^{-10}$. The largest fractional difference from the signed sums in these six comparisons is below $6.1\times10^{-9}$. This checks linearity and numerical stability at the selected points. It does not bound modeling errors or errors for finely tuned cancellations.

Run `python survey.py` in this directory with NumPy, SciPy and Numba to print the table and diagnostic comments. Reading the archived table and fitting the galaxy data only need NumPy and SciPy. For example,

```python
import survey

T = survey.columns()                       # (8, 7, 3), k then basis then response
P = survey.powers([0, -1, -2, 0, 0, 0, 0])
qn, qs, qn_smooth, qs_smooth, b0, b_high = survey.assess(P)
```

The input to `assess` is a $(3,8)$ array of raw fiducial powers $(M,F,D)$ before the internal division by 10,000. The table is plain text with diagnostic lines beginning with `#`. It can be read with `numpy.loadtxt`.
