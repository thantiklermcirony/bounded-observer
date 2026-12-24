[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Cost/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What happens when the other electromagnetic modes are counted?

[R106](../README.md) · [Relative histories](../Leak/README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R106/Cost/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R106/Cost/results.txt)

**The prescribed R105 switch fails a backreaction check.** Apply its fixed-cone coupling to the quantum transverse modes of the three electric fields. At the central pulse, the classical background density is below 4.54 at either endpoint. The predicted outgoing excitation density from vacuum exceeds 275 in one finite range of modes. Even allowing an arbitrary initial state, at least one endpoint exceeds 21. Those numbers use the same units. Treating the omitted modes as a small correction is inconsistent under these assumptions.

The calculation quantizes the free field on a supplied trajectory, conditional on each selector label. It tests that approximation. A self-consistent evolution could change the trajectory, switch and readout. This result does not apply to a model containing only the homogeneous fluxes or to a different response of short waves.

## 1. A specified experiment

Adopt R105 Fixed with $6\pi G_{\rm N}=\hbar=1$, unit coordinate periods, scale factor $a$, charge $q=2^{36}$, $V=a^3=qv$, conformal time $\eta$ and

```math
t=q^{1/3}\eta,\qquad
\kappa=\frac{2\pi|\mathbf m|}{q^{1/3}},\quad
\mathbf m\in\mathbb Z^3\setminus\{0\}.
```

Each mode costs physical energy $\kappa/v^{1/3}$ per excitation. The three Abelian fields have $g=6$ transverse polarizations in total. The homogeneous electric flux is separate. Keep $Z=(1+F)^{-1}$ in the action $-Z F_{\mu\nu}F^{\mu\nu}/4$. Here $F$ alone denotes the control amplitude.

Use the **eigenvalue** of the selector control on each history. R105's classical mean source at equal populations used half this amplitude on each active pulse. A coherent quantum control instead has one active and one idle label at each mark. With $h=\log 2$, $w=0.05$, $r=2^{2/3}$, put

$$
A=\frac{2\pi}{(r+1/r)\cosh(h)^{2/3}-2},\qquad
f(u)=\frac4{3w}\cos^4\left(\frac{\pi u}{2w}\right)\quad (|u|\le w)
$$

and zero outside. Label zero drives $F=A[r f(s+h)+r^{-1}f(s-h)]$ and label one drives $F=2Af(s)$, where $s$ is the scalar coordinate. Allow a multiplier $e^{\zeta+ds}$ on these profiles with $|\zeta|,|d|\le0.01$ and initial scalar offset $|\sigma|\le0.006$. The central-pulse label has had no previous electromagnetic switching.

**Background bounds.** Until feedback is included, write $W=-Vp>0$, $w_0=W/q$, $p_s=P_{\rm kin}/q$, with $p$ the gravity momentum. The Einstein equations used in R105 give

$$
p_s^2=w_0^2-(v M+v^{2/3}(1+F))/q,\quad
\frac{d\log v}{ds}=\frac{w_0}{p_s},\quad
\frac{dw_0}{ds}=\frac{v M+(2/3)v^{2/3}(1+F)}{2qp_s},\quad
\frac{dt}{ds}=\frac{v^{2/3}}{2p_s}.
$$

The mass coefficient $M$ and $1+F$ are between one and 600. Start at $s=-1$, $p_s=1$, $v=e^{-1-\sigma}w_0/2$, giving $`1<w_0<1.00001`$. Up to a first exit from $1\le w_0<1.001$, $`0.18<v<1.3`$, one finds $`0.999<p_s<1.001`$, $0\le dw_0/ds<10^{-7}$ and $1\le d\log v/ds<1.000001$ by dividing the first equation by $w_0^2$. Integration excludes exit before $s=0.8$. On the central pulse $`0.47<v<0.53`$ and $`0.30<dt/ds<0.33`$. On the first pulse $`0.18<dt/ds<0.21`$. The classical total density $w_0^2/v^2$ is below 4.54 at the central endpoints. All these estimates use the original background equations, which omit transverse excitations.

## 2. A finite band with an unavoidable energy cost

For one transverse oscillator use endpoint plane waves with time dependence $e^{-i\kappa t}$. The normalized vector potential and scaled electric displacement satisfy

```math
\binom{a_1}{a_2}'=-i\kappa
\begin{pmatrix}0&1+F\\1/(1+F)&0\end{pmatrix}
\binom{a_1}{a_2},\qquad
(a_1,a_2)_{\rm in}=(1,1),\quad \beta=(a_1-a_2)_{\rm out}/2.
```

Primes hereafter denote $t$ derivatives. Origin shifts affect phases. Both endpoints have $Z=1$. The expected occupation from conformal vacuum is $n=|\beta|^2$ **per traveling mode**. With the free endpoint vacuum subtracted, the added density in a band is

$$
\rho_{\rm out}=\frac{g}{qv_{\rm out}^{4/3}}\sum_{\mathbf m}\kappa n(\kappa).
$$

This counts both momentum signs once each. It compares states at identical endpoint geometry and coupling. It does not calculate vacuum polarization during switching.

Write $`P=\int(1+F)\,dt`$, $Q=\int(1+F)^{-1}dt$, $`I=\int F\,dt`$ over one pulse. For a band $\kappa\le H$ with $z=H^2PQ<6$,

```math
|\beta|\ge b\,\kappa,\qquad
b=\tfrac12\left[I-(P+Q)\frac{z}{2(1-z/6)}\right].
```

**Proof.** Keep the imaginary part of the transfer. Its leading magnitude is $\kappa(P-Q)/2\ge\kappa I/2$. Only odd orders contribute. At order $2j+1$ the factors alternate. Drop the ordering *between* the two types but keep the ordering *within* each. The two integrals then sum to at most $(P+Q)(PQ)^j/[(j+1)!j!]$. Starting at $j=1$ the successive ratios are at most $z/6$. Summing this tail proves the bound.

For the area at $s=jh$, let $`I_j^*`$ be $2^{-5/3}e^{2jh/3}$ times the unmodulated coefficient of $f$, and $G_j=0.01(1+|jh|)+0.004$. Integrating the volume bounds and using evenness of $f$ gives

```math
\frac{e^{-G_j}}{1.001}\le\frac{I_j}{I_j^*}\le
\frac{e^{G_j+0.00001}}{0.999}\cosh[(2/3+0.01)w].
```

Indeed $2v e^{-s+\sigma}$ lies between one and $1.00001 e^{0.0000018}$, and the average of $e^{(2/3+d)(s-jh)}$ against the normalized pulse equals the average of its hyperbolic cosine. The same bounds cover the translation trajectory $v=e^{s-\sigma}/2$, $p_s=1$.

On the central pulse $I>6.57$, $P<7.28$, $Q<0.011$. For the last bound, on the central 80 percent in $s$, $F\ge 2A[4/(3w)]\cos^4(0.4\pi)e^{-0.0105}>5.25$. Elsewhere use $Z\le1$. At $H=3$ we get $b>1.79$.

**Allow arbitrary input, including squeezing.** The two signs of each wave vector form a squeezed pair. A change to standing waves and phase rotations reduces the pair to two single-mode squeezes of magnitude $\xi$ with $\sinh^2\xi=n$. For one oscillator with quadratures $X,Y$ and $[X,Y]=i$,

```math
N_{\rm in}+N_{\rm out}+1
=\cosh\xi\,(e^\xi X^2+e^{-\xi}Y^2)\ \ge\ \cosh\xi .
```

This follows from the oscillator ground energy after rescaling the quadratures. It holds in expectation even with correlations across modes. The least total occupation at both ends per mode is $\sqrt{1+n}-1$, attained by a half squeeze. Calling the out vacuum the initial standard moves a cost to the entrance.

**Count the actual torus modes.** Each reciprocal cell has radius bound $\delta=\sqrt3\pi/q^{1/3}$ and volume $(2\pi)^3/q$. Every point of the ball of radius $H-\delta$ belongs to a cell with centre inside $H$. At radius $u>\delta$ the centre has length at least $u-\delta$. Integrating $(u-\delta)^3$ there, using $u^2\ge(u-\delta)^2$ in the radial measure, gives

$$
\frac{1}{q}\sum_{0<\kappa\le H}\kappa^3\ge\frac{(H-2\delta)^6}{12\pi^2}.
$$

For positive $b$ and $H>2\delta$ the vacuum lower bound and the larger-endpoint lower bound for arbitrary input are therefore

```math
R=\frac{g b^2(H-2\delta)^6}{12\pi^2\,0.53^{4/3}},\qquad
R_{\rm either}=\frac{R}{2(1+\sqrt{1+b^2H^2})}.
```

The second uses $\sqrt{1+n}-1\ge b^2\kappa^2/(1+\sqrt{1+b^2H^2})$ before summing. Each row uses its own bound on $b$. Numbers are rounded down.

| Included scaled frequencies | Vacuum exit density exceeds | Larger endpoint exceeds for any input |
|---:|---:|---:|
| $0<\kappa\le1.3$ | 5.1 | 0.5 |
| $0<\kappa\le1.5$ | 11.5 | 1.0 |
| $0<\kappa\le2.5$ | 150 | 11 |
| $0<\kappa\le3$ | 275 | 21 |

Even weighting the central label by one half, the last row forces mean excitation density above 10 at some endpoint if both alternatives have the stated geometry bounds. The model must be trusted up to the indicated frequencies, corresponding to physical momenta $\kappa/v^{1/3}$. A physical cutoff or a different short-wave coupling matters. The calculation diagnoses failure of negligible feedback. It does not predict that the uncorrected high density is attained in a closed universe.

## 3. A record in the field

If one label remains idle, the magnitude of the overlap of the outgoing vacuum histories multiplies the off-diagonal element of the selector density matrix. A squeezed pair has vacuum amplitude $1/\sqrt{1+n}$, by summing the geometric series of pair probabilities. Thus

$$
\mathcal D=-\log|\langle 0|S|0\rangle|
=\frac g4\sum_{\mathbf m}\log(1+n).
$$

The factor one quarter accounts for the pair and the use of amplitude. At the first pulse $I>3.13$, $P<3.69$, $Q<0.021$. In $0.1\le\kappa\le0.2$ the odd-order bound gives $|\beta|>1.55\kappa$. The cell argument counts at least $q[(0.2-\delta)^3-(0.1+\delta)^3]/(6\pi^2)>0.00011 q$ vectors per polarization. At $q=2^{36}$ this soft band alone gives **$\mathcal D>260000$**. This concerns the record immediately after the first pulse. Later coherent operations could in principle erase it.

## 4. A continuum identity and an energy bound

Here take a fixed scaled profile and let $q$ grow. Use $Z=1$ outside compact intervals, positive, piecewise smooth with three continuous derivatives as in these pulses. Put

```math
u=\tfrac12(\log Z)',\qquad U=u'+u^2,\qquad
\mathcal Q=\int U^2dt=\int[(u')^2+u^4]\,dt .
```

The canonical variable $`\sqrt Z\,a_1`$ satisfies $-\psi''+U\psi=\kappa^2\psi$. Its operator factors as $(\partial_t-u)^\dagger(\partial_t-u)$, excluding negative levels. The second scattering trace identity gives

```math
M_2=\int_0^\infty\kappa^2\log(1+n)\,d\kappa=\frac{\pi}{8}\mathcal Q.
```

In the full-line convention this integral is $`\int_{\mathbb R} k^2\log|\alpha(k)|\,dk`$ since $|\alpha|^2=1+n$. See [Christ and Kiselev, equation 37](https://sites.math.duke.edu/~kiselev/ipam.pdf#page=11). The power of momentum in three dimensions is exactly the weight in this identity. Passing to the continuum,

```math
\lim_{q\to\infty}\frac{\mathcal D}{q}=\frac g{64\pi}\mathcal Q,\qquad
\rho_{\rm vac}^{\rm cont}=\frac{g}{2\pi^2 v_{\rm out}^{4/3}}\int_0^\infty\kappa^3 n\,d\kappa .
```

For the specified profiles the sums converge. At large $\kappa$ write the incident solution as $e^{-i\kappa t}m(t)$. The Volterra equation bounds $m$ and $m'$ uniformly, with $`m'(t)=\int_{-\infty}^t e^{2i\kappa(t-s)}U(s)m(s)\,ds`$. One integration by parts gives $m'=O(1/\kappa)$ and then $m''=O(1)$. Two integrations by parts in $`\beta=(2i\kappa)^{-1}\int e^{-2i\kappa t}U m\,dt`$ give $O(\kappa^{-3})$. The transfer at small $\kappa$ is regular. These bounds justify the lattice limit for a fixed profile.

**The sharp bound using only $M_2$.** Write $`E=\int_0^\infty \kappa^3 n\,d\kappa`$. For any $l>0$, maximizing $\log(1+n)-\kappa n/l$ at each frequency gives $`n=(l/\kappa-1)_+`$. Integrating the maximum with weight $\kappa^2$ gives $M_2\le E/l+l^3/36$. Optimize over $l$ to find

$$
\boxed{E\ge(9M_2)^{4/3}/12.}
$$

Equality is possible among unrestricted spectra. The maximizing profile diverges at zero and is not a compact switch spectrum.

**How a phase imposes a cost.** Let $T$ be the scaled duration of one nonnegative switch and $`a_*=\log(1+I/T)`$. At the peak of $F$, $`\tfrac12\log Z\le-a_*/2`$. Therefore $`\int|u|\ge a_*`$ and $`\int u^4\ge a_*^4/T^3`$. On either side of that peak $u$ vanishes at both ends. On a segment of length $l$, integration by parts against $t-l/2$ in segment coordinates gives $\int(u')^2\ge12(\int u)^2/l^3$. Adding the sides and minimizing over peak location yields

```math
\boxed{\mathcal Q\ge(48 a_*^2+a_*^4)/T^3.}
```

For the original homogeneous electric flux the absolute phase contributed by one active branch is $I$, since the energy shift is $q^{1/3}F/a$ and proper time contributes $`a\,d\eta`$. The central pulse has $T<0.033$. Even its area alone implies a continuum vacuum density bound above $7\times10^9$ if the same law extends to all frequencies. The finite table avoids that extrapolation. Disjoint switch contributions to $\mathcal Q$ add exactly, even though the spectrum at individual frequencies can interfere.

**Both labels active.** For a common prescribed conformal chart and two outgoing squeezed vacua use the relative transformation in the overlap. At each frequency its squeeze lies between the difference in absolute value and the sum of the two squeeze magnitudes, by the triangle inequalities on the relative $\alpha$. The function $\sqrt{2\log\cosh \xi}$ is increasing and subadditive for $\xi\ge0$. It is concave since $2\log\cosh\xi\le\sinh^2\xi$. The reverse triangle inequality in the weighted squared-integral norm now gives

$$
\lim_{q\to\infty}\frac{\mathcal D_{\rm rel}}q\ge
\frac g{64\pi}(\sqrt{\mathcal Q_0}-\sqrt{\mathcal Q_1})^2.
$$

Equal costs can make this bound silent. On the limiting Einstein history $dt/ds=(e^s/2)^{2/3}/2$ with zero gain and offset errors, the numerical right side is about $1.64\times10^7$. This concerns the two complete prescribed profiles in the continuum. The finite soft-band result above concerned only the first pulse.

## 5. A way to lower the cost

Multiply the baseline electric displacement **energy** by $R$ and replace every $F$ by $F/R$. The product that gives the controlled phase is unchanged on a fixed background. The baseline density becomes $R/(q v^{4/3})$. To demand visibility at least $e^{-\epsilon}$ against an idle alternative, the continuum formula requires

$$
R\ge \frac{I/T}{\exp\sqrt{64\pi\epsilon T^3/(48g q)}-1}
$$

with $I$ denoting the original area. For the central switch and target 0.995 this continuum estimate at the original charge exceeds $1.47\times10^{11}$. That is already above $q$. It is not a discrete-box impossibility theorem.

There is an asymptotic route. For a fixed smooth profile $\mathcal Q=O(R^{-2})$. The large-frequency bound above gains a factor $1/R$ on $\beta$ since $U$ and its first two derivatives in integral norm shrink at that rate. On bounded frequencies the transfer equation differs from the idle one by $O(1/R)$. Summing over the lattice then gives density $O(R^{-2})$ and vacuum overlap loss exponent $O(q/R^2)$, also for two branches by the squeeze triangle bound. Choosing $R=q^{2/3}$ drives both this exponent and the baseline density down as $O(q^{-1/3})$. Merely increasing $q$ with the original modulation does not do so.

This changes the physical preparation. The background and scalar-clock error budget would have to be recomputed with that larger baseline. Keeping only a controlled electric zero mode, changing the waves' dispersion, or excluding transverse modes by assumption describes a different model as well.

Run **python check.py** with NumPy for the finite inequalities, pulse quadrature and a separate spectral check of the continuum identity. The [output](../../../../papers/observation-2026-12-24/Inside-R106/Cost/results.txt) records synthetic calculations. No experimental data or self-consistent quantum evolution has been used.
