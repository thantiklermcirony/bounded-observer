# Which photon should a bounded detector keep?

**Daniel John Murray · The Bounded Observer · R199 · Conditional measurement theorem**

[Guide](README.md) · [Simulation](inclusive.py) · [Replay](inclusive.txt)

If the instrument can store only one direction per accepted transition, keep the direction of the most energetic detected photon in a fixed band. Under the assumptions below that one record has the same angular distribution as counting all the photons in the band. A device that simply reports whether *each sector* fired can give a different answer.

There is a second way to check the model. A calorimeter can collect the energy in each sector without separating photons. The variation of the angular energy fractions predicts the exponent obtained by varying the total allowed energy. The two measurements respond differently to model failures.

## 1 · The transition and the physical inputs

Use the wave-calibrated coordinates of R198 with radiation speed one. Condition on a prescribed change of one charge from rest to velocity $v$, $0<\beta=|v|<1$. The rest of the apparatus supplies the impulse. Assume its transverse radiation is negligible. In the leading soft approximation the change in transverse current gives the angular measure

```math
 a(du)=\kappa A_v(u)\,d\Omega,\qquad A_v(u)=\frac{\beta^2-(u\cdot v)^2}{(1-u\cdot v)^2},\qquad
 B=\int a(du)=8\pi\kappa\left(\frac{\mathrm{atanh}\,\beta}{\beta}-1\right).
```

For the conventional unit-charge normalization $\kappa=\alpha_{\rm em}/(4\pi^2)$. This is input from the soft current. For incoming velocity $w$, the amplitude is proportional to the transverse projection of $v/(1-u\cdot v)-w/(1-u\cdot w)$. Constant velocity gives zero radiation. With other moving charges their amplitudes must be combined before squaring. The transition studied here is distinct from measuring a ground-state cloud or a return amplitude.

Take a Poisson random measure of real emissions in a common lab frame with intensity

```math
 d\lambda=a(du)\,\frac{d\omega}{\omega},\qquad 0<\omega\le\Lambda .
```

This idealization keeps the leading soft factor at fixed hard kinematics. The same multiplicity and energy-angle factorization occurs in [Schönherr and Krauss, equations 48–52](https://arxiv.org/pdf/0810.5071#page=16), before recoil reconstruction and additional weights. The total soft-energy exponent is familiar from [Weinberg, equations 19–22](https://arxiv.org/pdf/1903.11168#page=8). The mathematics below is exact for the specified process. Applying it to measured radiation requires validating that approximation, the energy selection and the detector.

## 2 · What a single record preserves

The energy sum $S=\sum_j\omega_j$ has finite mean $B\Lambda$, although there are infinitely many photons almost surely for $B>0$. Condition on acceptance $S\le D$ with $D>0$. In a lab band $`0<l<b\le\Lambda`$ only finitely many photons occur. Given all energies, their directions remain independent with law $p(du)=a(du)/B$. This follows by assigning independent marks to the one-dimensional energy process. The selection uses no marks.

More generally, for any nonnegative integrable weights depending only on the energy list, and sector probabilities $p_i$,

```math
 \mathbb E\left[\sum_j w_j\,1_{\{u_j\in i\}}\,\middle|\,\{\omega_j\}\right]
 =p_i\sum_j w_j .
```

Thus the mean count in each sector has a common multiplier. Selecting the largest energy in the band gives the same direction law conditional on a nonempty band. The argument also works for correlated energies whenever the conditional direction law holds. With independent photon detection probability $e(\omega)g(u)$, condition on the energies and which photons were detected. Each detected mark has law proportional to $g(u)p(du)$. The total-energy selection here is on the true energies. An acceptance cut on detected energy alone needs its own check if the detection process is more complicated.

For opposing rays with matched gain and positive expected intensities $M_+,M_-$ this gives

$$
 z=\frac{\sqrt{M_+}-\sqrt{M_-}}{\sqrt{M_+}+\sqrt{M_-}}=u\cdot v .
$$

For matched antipodal apertures average the **counts** first. The count ratio is a weighted average of $[(1+u\cdot v)/(1-u\cdot v)]^2$ with weights from the opposite rays. Monotonicity bounds the inferred projection between the smallest and largest projections in the aperture. If each positive mean subsequently incurs a relative error at most $\delta<1$, its paired estimate changes in $`\mathrm{atanh}\,z`$ by at most $\frac14\log[(1+\delta)/(1-\delta)]$. This follows by taking one quarter of the log count ratio. Parallel rays have zero transverse signal and cannot yield this estimate.

**Saturation failure.** With exactly $n$ photons in the band, the expected click for sector $i$ is $1-(1-p_i)^n$. At $n=2$ it becomes $p_i(2-p_i)$. The brighter sector loses a larger fraction of its counts, compressing the inferred projection. If $l>D/2$ at most one band photon can occur and there is no such compression. The hardest-photon method requires resolving a winner, which a bank of binary counters alone cannot do.

## 3 · A second check using the fluctuations

For a sector of intensity $a_i>0$, the sum $S_i$ has distribution function

```math
 F_i(s)=c(a_i)(s/\Lambda)^{a_i},\qquad 0<s\le\Lambda .
```

Indeed there must be no point above $s$ and the remaining process after scaling by $s$ has the same law on the unit interval. For completeness, the Laplace transform of $S_i/\Lambda$ is $\exp[a_i\int_0^1(e^{-tx}-1)dx/x]$. Its large-$`t`$ equivalent is $e^{-a_i\gamma}t^{-a_i}$, with Euler's constant $\gamma$. Transforming the power-law density below one gives $c(a_i)\Gamma(1+a_i)t^{-a_i}$ to leading order. Thus $c(a)=e^{-a\gamma}/\Gamma(1+a)$. This is the scale-invariant Poisson sum studied by [Arratia, Barbour and Tavaré, sections 2–3](https://www.columbia.edu/cu/simontavare/STpapers-pdf/ABT99a.pdf#page=3).

Take a finite partition into positive sectors including all unobserved directions as a remainder if necessary. Before selection their energies are independent. For $S\le D\le\Lambda$, substitute $S_i=S X_i$ in their joint density. The Jacobian $S^{k-1}$ for $k$ sectors gives the product $S^{B-1}\prod_i X_i^{a_i-1}$ on the simplex $\sum_i X_i=1$. The shares have the Dirichlet distribution with parameters $a_i$, independent of the selected total. Hence within **any** total-energy bin below $\Lambda$,

```math
 \mathbb E X_i=p_i,\qquad
 \mathrm{Cov}(X_i,X_j)=\frac{p_i\,1_{\{i=j\}}-p_i p_j}{1+B},\qquad p_i=a_i/B .
```

For two cuts $`0<D_1<D_2\le\Lambda`$ the same exponent must satisfy

```math
 \frac{\log[\Pr(S\le D_1)/\Pr(S\le D_2)]}{\log(D_1/D_2)}
 =B=\frac{p_i(1-p_i)}{\mathrm{Var}(X_i)}-1,\qquad 0<p_i<1 .
```

This comparison needs the full calibrated energy sum, including any remainder, and a stable ensemble of hard transitions. It gives separate ways to estimate $B$ without fitting the angular velocity. At small electromagnetic coupling the spread is close to its limiting value, so precision may be poor. For a finite threshold the measured energy shares can have different variances. With fixed measured weights $w_j$ and a nonempty sample the exact conditional covariance of weighted shares is $`(p_i1_{\{i=j\}}-p_ip_j)\sum_jw_j^2/(\sum_jw_j)^2`$ by the independent marks argument. This offers a check when the full energy sum is unavailable.

## 4 · An energy budget that changes the answer

A recoil-sensitive instrument may cut on $T=\sum_j h(u_j)\omega_j$ with $h>0$ bounded above and away from zero. The choice $h=1-u\cdot v$ corresponds to a linearized energy cost. Let $D\le\Lambda\inf h$. In transformed energy $x=h(u)\omega$, the same intensity applies up to the varying ceiling $h(u)\Lambda$. Points with $x>D$ must be absent. Below $D$ the intensity is again a product. Consequently

```math
 \Pr(T\le D)=c(B)(D/\Lambda)^B\exp\left[-\int\log h\,da\right].
```

For a fixed **lab** band the conditional mean number in direction $du$ is

```math
 a(du)\,J(h(u)),\qquad
 J(h)=\int_l^b (1-h\omega/D)_+^B\,\frac{d\omega}{\omega}.
```

To see this, single out one photon of cost $h\omega$ in a Poisson sum. In a finite band the factor $n/n!=1/(n-1)!$ leaves the remaining process unchanged, with all outside-band photons independent. Its available budget is $D-h\omega$. Dividing by the original acceptance probability gives the integrand. The common lab cut $h=1$ preserves the ratio. Different costs generally distort it even at the same gains.

If $`h_{\max}b<D`$, every $J/\log(b/l)$ lies in $[(1-h_{\max}b/D)^B,1]$. Thus the distortion in the inferred inverse hyperbolic tangent is bounded by $-B\log(1-h_{\max}b/D)/4$. A common band in $x$ within $(0,D]$ restores factorization if the cost law is independently known. Using the unknown velocity itself to set that band would require a joint inference and an independent check. The slope from two energy cuts alone cannot distinguish these two budget rules.

**Recovering an unknown directional cost.** The budget law itself can be tested without entering a velocity. Determine $B$ from the slope for two cuts on the same recorded $T$. At fixed $D$, take two strictly ordered, disjoint lab bands within $`h_{\max} b<D`$. On each sufficiently resolved ray assume a common positive response factor across bands after relative calibration. Its high-to-low count ratio is $J_{\rm high}(h)/J_{\rm low}(h)$. In either band

$$
 \frac{d\log J}{dh}=-B\left\langle\frac{\omega}{D-h\omega}\right\rangle ,
$$

where the average uses the normalized integrand defining $J$. The averaged function increases strictly with energy, so the high-to-low ratio decreases strictly with $h$. A compatible ratio identifies exactly one cost in the allowed range. Dividing the counts by the fitted $J$ restores the angular coefficients up to gain. Predict a third band before using the result to test $h=1-u\cdot v$. Wide sectors can mix costs, and at small $B$ or very low energies the ratio changes little, making the inversion sensitive to noise. [The calculation](inclusive.py) tests 150 noiseless costs with a third band held out.

## 5 · Numerical stress test

[The replay](inclusive.txt) samples 240,000 unconditioned transitions with three angular marks. They carry probabilities proportional to $(1+z)^2,(1-z)^2$ in a pair taking 62% of the weight, with a third residual sector. This is a discrete test at $z=0.36$ and deliberately large $B=0.8$ to expose multiple hits. Energies are in units of $\Lambda$. Use $D=0.45$, band $[0.04,0.23]$ and weighted costs $(1-z,1+z,1)$.

| Observable | Expected | Simulated |
|---|---:|---:|
| Lab acceptance | 0.35719 | 0.35771 |
| Exponent from two cuts | 0.800 | 0.796 |
| Exponent from sector spread | 0.800 | 0.798 |
| Projection from photon counts | 0.3600 | 0.3578 |
| Projection from one winning photon | 0.3600 | 0.3616 |
| Projection from energy shares | 0.3600 | 0.3584 |
| Projection from sector clicks | biased | 0.3144 |
| Projection from lab counts under the weighted cut | 0.4003 | 0.3988 |

The simulation truncates the soft tail below $10^{-8}$, omitting mean energy $8\times10^{-9}$. The share comparison excludes total energies below 0.01. The script also checks 300 finite-aperture and gain perturbations. These synthetic checks concern a conditional readout. Deriving the assumed current and the selection rule from one dynamics with recoil, multiple interacting charges and an actual detector remains open.
