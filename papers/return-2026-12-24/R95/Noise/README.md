# How large a memory step could a real interferometer resolve?

[R95 overview](../README.md) · [From a decay to a clock reading](../Signal/README.md) · [Replay script](check.py) · [Results](results.txt)

**Knowing when a signal rises can substitute for knowing its exact shape.** In a noise model estimated from 24 seconds of public Hanford strain, one fixed filter reaches a signal-to-noise ratio (SNR) of one for any monotone strain step of magnitude $4.52\times10^{-22}$ completed inside a known 5 millisecond window. A precisely known linear ramp needs $3.69\times10^{-22}$. These are ideal response scales. We exclude the recorded merger and make no detection claim.

**A severe physical obstacle remains.** For the microscopic mass scale used in the R94 infrared example, independent isotropic events add in mean square. Even an extremely generous compact source of those events would be many orders of magnitude too quiet in this model.

## 1. The actual records

The [Gravitational Wave Open Science Center release of GW150914, version 3](https://gwosc.org/eventapi/html/GWTC-1-confident/GW150914/v3/) lists the merger at GPS 1126259462.4. We use its [Hanford 4 kHz text file](https://gwosc.org/eventapi/html/GWTC-1-confident/GW150914/v3/H-H1_GWOSC_4KHZ_R1-1126259447-32.txt.gz) as a short example of detector noise. The record starts at GPS 1126259447 and lasts 32 seconds. Only seconds $[0,12)$ and $[20,32)$ enter the comparison. No search of the intervening eight seconds was made.

In each nonoverlapping one-second block subtract the block mean, multiply by the periodic Hann window $w_j=\sin^2(\pi j/N)$ with $N=4096$, then take the Fourier transform with sample spacing $1/N$ seconds. The one-sided strain power spectral density estimate at positive frequencies away from Nyquist is

```math
S_k=\frac{2\,\mathrm{mean}_{\rm blocks}|\widetilde{w d}_k|^2}
                 {(1\,{\rm s})\,\mathrm{mean}_j(w_j^2)} .
```

Use bins 20 through 500 Hz inclusive with $\Delta f=1$ Hz. The median amplitude spectral densities within 5 Hz of 30, 100 and 200 Hz are respectively $4.38\times10^{-23}$, $8.46\times10^{-24}$ and $7.76\times10^{-24}$ per square root Hz. The [observatory's technical notes](https://gwosc.org/techdetails/) describe high-pass filtering and calibration limitations. A constant post-event strain cannot be read directly from these data.

The comparison treats these estimates as fixed diagonal noise weights. In the short record, windowed bins can be correlated, the spectrum is uncertain and narrow lines and transients matter. We did not estimate a false-alarm probability, vet data quality for an event claim, or include timing searches, calibration posteriors or detector networks.

## 2. Compare the rise without inventing a second jump

Assume the far-zone, long-wavelength, detector-projected strain changes by $\Delta h$ during $[-T/2,T/2]$ relative to a known trigger. The normalized increments of a monotone rise form a probability measure $p$ there, including jumps as limits. Take the sign of $\Delta h$ separately. For positive frequencies,

```math
\widetilde h(f)=\Delta h\,H_0(f)\,\phi_p(f),\qquad
H_0(f)=\frac{1}{2\pi i f},\qquad
\phi_p(f)=\int e^{-2\pi i f t}\,dp(t).
```

This follows by transforming the derivative. The term at zero frequency is irrelevant to the retained bins. The code includes the phase for a trigger at the center of a one-second record. Transforming a finite untapered step as if periodic creates a spurious return jump at the edge. For our 5 ms ramp this multiplies the apparent SNR by **1.94**. Compare [Mind the step](https://arxiv.org/abs/2406.16636) on memory in a finite transform.

Use the positive-frequency inner product of [Allen et al., Eq. 4.1](https://arxiv.org/pdf/gr-qc/0509116#page=4). Define

```math
w_k=\frac{4\Delta f\,|H_0(f_k)|^2}{S_k},\qquad
W_k=\frac{w_k}{\sum_jw_j},\qquad h_0=(\sum_j w_j)^{-1/2}.
```

Here $h_0=2.2105\times10^{-22}$. For a known profile the ideal SNR is $`|\Delta h|\|\phi_p\|_W/h_0`$, where $`\|x\|_W^2=\sum W_k|x_k|^2`$. Since $|\phi_p|\le1$, an instantaneous step sets an upper response for any monotone rise. A linear ramp gives $\phi_p(f)=\sin(\pi f T)/(\pi f T)$.

## 3. A single filter for every monotone rise in the window

Minimize the weighted norm over the profiles and call the result $d$. This minimum gives the best worst-case signed response of any filter of norm at most one, relative to an instantaneous step. For unknown sign the same filter can be used with an absolute-value statistic, whose noise distribution changes.

Use the real inner product $`\mathrm{Re}\,\sum W_k\bar x_k y_k`$. Possible $\phi_p$ form the compact convex hull of the single-jump vectors. If $v$ is its nearest point to zero, no unit filter can exceed $`\|v\|_W`$ on $v$. Differentiating $`\|v+s(y-v)\|_W^2`$ at $s=0$ for any other feasible $y$ gives

```math
\langle v,y\rangle_W\ge\|v\|_W^2 .
```

Thus $`v/\|v\|_W`$ attains that guarantee when $d>0$. If zero belongs to the hull, no positive guarantee is possible. Time reversal lets us take $v$ real by averaging with its conjugate. We only need the cosine vectors $c_k(t)=\cos(2\pi f_k t)$ for $0\le t\le T/2$. The actual rise can be asymmetric.

**Short-band check.** Restrict to frequencies $f_kT\le1/2$. Every cosine is then nonnegative and smallest at $T/2$. Half the jump at each endpoint minimizes each coordinate simultaneously. This is exact on the restricted band, but discards useful higher frequencies.

**Bounds with the whole band.** For any candidate mixture $v$ of cosine vectors, put $`b=\|v\|_W`$, $g=v/b$ and $D(t)=\langle g,c(t)\rangle_W$. With uniform grid separation $\delta$ including both endpoints,

$$
a=\min_{\rm grid}D(t)-\frac{\delta^2}{8}\sum_k W_k |g_k|(2\pi f_k)^2
\ \le\ d\ \le\ b .
$$

The correction bounds linear interpolation error by the maximum absolute second derivative. Thus $a$ protects every jump time and, by averaging, every allowed history. The unit-noise template is $h_0 H_0 g$. Checking the bounds does not depend on trusting an optimizer.

At 5 ms put total weight about 0.373617 on a reflected pair of jumps at $\pm0.75252$ ms and the rest at $\pm2.5$ ms. Each pair divides its weight equally. For each trial interior time the script projects zero onto the segment between the interior and endpoint vectors, then refines the interior time. This gives $0.48989420\lesssim d\lesssim0.48989423$ using 4,096 subintervals. The digits measure agreement in the fixed numerical model. Roundoff is not interval-certified and detector uncertainty is much larger.

| Known window | Known linear ramp | One filter for all monotone rises | Short band only |
|---:|---:|---:|---:|
| 1 ms | 2.303 | 2.476 | 2.476 |
| 3 ms | 2.862 | 3.491 | 3.901 |
| 5 ms | 3.687 | 4.512 | 6.170 |
| 10 ms | 6.562 | 7.671 | 19.320 |
| 20 ms | 16.038 | 18.868 | 222.192 |

Entries are strain steps in units of $10^{-22}$ at unit SNR, rounded for display. The all-profile column uses $h_0/a$, within 0.03% of the optimum across these examples. Raising the low-frequency cutoff from 20 to 50 or 100 Hz raises the 5 ms scale to $5.50$ or $12.98$ in the same units. Timing uncertainty $\pm e$ can be covered by widening the window to $T+2e$.

**A failure if increments can change sign.** For each retained frequency $f_k$ take

```math
\frac{\delta_{-s}+\delta_s-2\cos(2\pi f_k s)\,\delta_0}
     {2[1-\cos(2\pi f_k s)]}.
```

This signed measure has total mass one and zero transform at $f_k$. Convolve the measures with $s$ small enough to avoid zero denominators and keep their summed support inside the window. The net change survives and all measured bins vanish. Intermediate excursions can be enormous. Even a monotone ramp lasting exactly a second vanishes at every positive integer frequency, a failure specific to the sampled bins.

## 4. Test on separate stretches of real strain

Fit the noise and 5 ms filter on the first 12 off-event seconds and score the last 12, then exchange the roles. In each held-out block inject a time-domain linear ramp of height $4.51215\times10^{-22}$ and duration 5 ms at the middle sample. Taper and process the record again. Compare the change with the analytic transform.

| Training data | One-SNR step | Held-out mean | Held-out sample SD | Added score | Predicted score |
|---|---:|---:|---:|---:|---:|
| Earlier half | $4.290\times10^{-22}$ | −0.068 | 1.080 | 1.09662 | 1.09656 |
| Later half | $4.547\times10^{-22}$ | −0.118 | 0.965 | 1.03539 | 1.03533 |

The shifts agree to better than 0.0001 for this taper and injection. Linearity makes the shift independent of the noise realization. The two held-out dispersions check the order of the normalization with just 12 scores each. Software injection into calibrated strain bypasses the optical and control systems. The continuous-time guarantee concerns the analytic positive-frequency model.

## 5. From a detector number back to matter

For a nearby source use the [leading signal](../Signal/README.md)

```math
\Delta h=\frac{4GM}{r c^2}\,C,
```

where $M$ is the parent mass, $r$ the distance, and $C$ includes polarization and the antenna projection. Take an optimally placed detector reading one polarization. For uniform rotation about the propagation axis, with polarization tensors of squared norm two, $\mathbb E C^2=\mathbb E(H:H)/4$. The R95 angular calculation gives the same $\mathbb E(H:H)=0.146079082138$ for both R94 pairings. The root-mean-square coefficient **0.19110** is a scale, with no guaranteed minimum for a particular orientation. Using the [IAU nominal solar mass parameter](https://arxiv.org/abs/1510.07674), it gives $3.658\times10^{-20}$ strain for one solar mass at 1 Mpc.

* The angular cap $|C|\le15/32$ and the instantaneous upper response require at least **0.00246 solar masses per Mpc** for unit ideal SNR from a single such monotone event, even before losses.
* For fixed projection magnitude 0.19110, the 5 ms all-profile scale is **0.01234 solar masses per Mpc** at unit ideal SNR. A target SNR of eight takes about 0.0987 solar masses per Mpc. Eight is illustrative without a claimed false-alarm rate. Many events would need coherent projected changes to use their total mass here.

**Independent orientations give a different scaling.** Consider independent equal-mass parents of mass $m_p$ at essentially the same distance. Each event has a monotone projected step, arbitrary arrival phase and normalized spectral factor $|\phi_j|\le1$. Assume each signed complex contribution $C_j\phi_j e^{-2\pi i f t_j}$ has zero mean and different events are uncorrelated in each bin. For example random rotations can randomize the sign independently of timing and shape. Then cross terms vanish in the expected squared norm. Even if a filter knew each realized aggregate waveform, with $M_{\rm tot}=N m_p$,

```math
\sqrt{\mathbb E\,\rho_{\rm ideal}^2}\ \le\
\frac{4G C_{\rm rms}}{r c^2 h_0}\sqrt{m_p M_{\rm tot}} .
```

The sum need not be monotone. This bound covers the specified emissions alone. Collective gravitational motion and correlated orientations can evade it.

Use one illustrative R94 upper transition with daughter mass one quarter of the parent and parent rest energy equal to Planck's constant times $c$ times 48 cm⁻¹. This gives $m_p=1.061\times10^{-38}$ kg. Assume a single pass through a compact region of radius $R\le cT$ with $`2GM_{\rm tot}/c^2<R`$. These are extra source restrictions. A 5 ms observer window alone does not prove them. Even allowing the full ceiling $c^3T/(2G)\simeq508$ solar masses gives only **3.27 grams** for the effective random mass $\sqrt{m_pM_{\rm tot}}$. A controlled weak-field source would stay well below that ceiling.

At 1 Mpc the resulting upper scale for root-mean-square ideal SNR is $2.73\times10^{-31}$. Evaluating the leading radiation model as close as $100cT$ gives $5.61\times10^{-17}$. The latter is a scaling illustration without finite-distance corrections. We have no evidence that such microscopic emitters exist. Sensitivity to a net step also does not establish sensitivity to the distinction between the two pairing laws.

## Reproduction and attribution

Run `python -B check.py` with Python and NumPy. The [unchanged gzip file](H-H1_GWOSC_4KHZ_R1-1126259447-32.txt.gz) is 1,286,320 bytes. Its SHA-256 is `fefe8717306109460b6c9cff74da6beb9e80ee624824b4b09bdd2c54ce9b4dfc`. The script checks this and the decompressed text, and runs offline. Windowing, spectra, software injections, filters and calculations here are our own derived analysis.

Data credit goes to LIGO and Virgo, [GWTC-1 data release](https://doi.org/10.7935/82H3-HH23), through the Gravitational Wave Open Science Center, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [Abbott et al., SoftwareX 13, 100658 (2021)](https://doi.org/10.1016/j.softx.2021.100658) and [GWOSC acknowledgements](https://gwosc.org/acknowledgement/).

We used the GWOSC service of the LIGO Scientific Collaboration, Virgo Collaboration and KAGRA. We acknowledge the US National Science Foundation and LIGO Laboratory, UK STFC, Max Planck Society, Lower Saxony and the Australian Research Council for support of LIGO and GEO600. We acknowledge EGO, CNRS, INFN, Nikhef and the contributing Virgo institutions, and the support of KAGRA by MEXT and JSPS in Japan, NRF and MSIT in Korea, and Academia Sinica and NSTC in Taiwan. The analysis and conclusions are ours.
