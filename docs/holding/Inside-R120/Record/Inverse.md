[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Record/Inverse.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What the family of records can reconstruct

[Finite tracks and a volume scan](Sweep.md) · [Experiment and notation](README.md) · [Calculation](../../../../papers/records-2026-12-25/Inside-R120/Record/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R120/Record/check.txt) · [Algebra](../../../../papers/records-2026-12-25/Inside-R120/Record/Clock.lean)

A settled single bit gives only one probability. A family of repetitions at different relative placements and volumes contains much more. The information comes from the time dependence of the writing process. Let $P(x,R)$ be the probability of the $11$ record in the exact well, with the same incoming state on every repetition. For pure states it is

```math
 P(x,R)=\int h(r-R)^2\left|
     \frac{1}{\sqrt{2\pi}}\int m(p) f(p)\,e^{ipr-i\omega(p)x}\,dp
                         \right|^2dr .
```

Here $h(u)=(1+\tanh(\lambda u))/2$, $m(p)=-i\lambda/(p-i\lambda)$ and $\omega(p)=\sqrt{p^2+b^2}$. Use $\lambda>0$, $b^2>2\lambda^2$ and the convention $b>0$. The inverse proof only needs $b>0$ in the dispersion. The stronger inequality keeps the chosen matter model regular.

**Scope.** Take any normalized density operator supported on a compact interval of strictly positive incident momenta. The axes $x$ and $R$ are calibrated. The complete response as a function of both arguments is assumed available in the ideal identification theorem. Repetitions require the same incoming density operator in a common origin convention. A trial-dependent time shift can dephase the state being reconstructed.

1. With the two scales $b,\lambda$ specified, the response uniquely determines the entire incoming density operator.
2. Even if $b$ is unspecified, the response determines $b/\lambda$ and the normalized distribution of $p/b$. One known scale is enough for full reconstruction.
3. If the preparation is known to be pure, both scales can be recovered without prior numerical values in the chosen coordinates.

This is an exact injectivity result with potentially severe instability. It gives no ability to reconstruct an unknown state from a single sample. Time-dependent position measurements as a route to state reconstruction have prior art. See [Brown et al. on time-of-flight tomography](https://arxiv.org/abs/2203.03053). The response kernel, relativistic square-root dispersion and scale calibration below pertain to this model.

## 1. Spatial response

Set $M=-\partial_R P$ and $\widehat M(s,x)=\int e^{-isR}M(x,R)dR$. For the incoming density $\rho$ define $\sigma=m\rho m^\dagger$ by momentum multiplication. In a spectral decomposition $\rho=\sum_n a_n|f_n\rangle\langle f_n|$, let $g_n=mf_n$. The filtered population law is $\eta(dp)=\sum_n a_n |g_n(p)|^2dp$ of mass $`z=\mathrm{Tr}\,\sigma`$. These populations are defined by the measure even when the kernel as an $L^2$ equivalence class has no distinguished pointwise diagonal.

Using the convolution in the [packet law](README.md) gives

```math
 \boxed{\widehat M(s,x)=K(s)\int \sigma(q+s,q)
       \exp[-ix(\omega(q+s)-\omega(q))]\,dq .} \tag{1}
```

For rank one, Fourier transformation of the free density gives the product $g(q+s)\overline{g(q)}$. The general integrand is the corresponding sum, with $L^1(dq)$ norm at most $z$ by Cauchy–Schwarz. The spectral series defines that product sum for each $s$ up to null sets in $q$.

The response factor is

```math
 K(s)=\int e^{isu}(h^2)'(u)\,du
      =(1+i y)\frac{\pi y}{\sinh(\pi y)},\qquad y=\frac{s}{2\lambda},\qquad K(0)=1 .
```

Indeed $h(u)=t$ gives $2\int_0^1 t^{1+iy}(1-t)^{-iy}dt$. Use the [Euler beta identity](https://dlmf.nist.gov/5.12#E1), [gamma recurrence](https://dlmf.nist.gov/5.5#E1) and [reflection formula](https://dlmf.nist.gov/5.5#E3). The factor never vanishes at finite real frequency. Its first two derivatives at zero give the moments used for the finite packet test.

## 2. Why the curvature of the dispersion matters

For $s>0$, the function
$$
 \xi=\omega(q+s)-\omega(q)
$$
is strictly increasing in $q$ because $v'(p)=b^2/(p^2+b^2)^{3/2}>0$ for $v=\omega'$. Thus Fourier inversion in $x$ determines the pushforward of $\sigma(q+s,q)dq$ under a one-to-one map. With $p=q+s$, one has
$$
  q=\tfrac12\left(\xi\sqrt{1+\frac{4b^2}{s^2-\xi^2}}-s\right),\qquad
  \frac{d\xi}{dq}=v(p)-v(q).
$$
Subtract the two mass-shell equations to get $\xi(\omega(p)+\omega(q))=s(p+q)$. Their sum then gives the squared formula for $p+q$ with positive root. Recover the kernel by

```math
 \sigma(p,q)=\frac{v(p)-v(q)}{K(s)}\,
     \frac1{2\pi}\int e^{ix\xi}\widehat M(s,x)\,dx .
```

Use Fourier inversion in the sense of measures or distributions with the resulting density taken almost everywhere. No pointwise convergence of an unwindowed finite integral is needed. Hermitian symmetry supplies $s<0$. The omitted diagonal is null for the Hilbert–Schmidt kernel. Trace-class states are Hilbert–Schmidt, so equality of the reconstructed kernels implies equality of their operators. Finally divide out $m(p)\overline{m(q)}$, which never vanishes and has a bounded inverse on the stated band.

A comparison with the strictly linear law $\omega(p)=p$ makes this dependence explicit. In that formal response model the intensity travels as a fixed function of $r-x$. Choose $g_\pm(p)=A(p-c)e^{\pm i\tau(p-c)^2}$ with $A$ a real even envelope of compact support near zero and $c$ large enough for positive momenta. Their position amplitudes are complex conjugates up to the carrier phase. Their intensities are identical for every $x$ and the incident states $g_\pm/m$ have identical norms. A common normalization gives different states with the same full flag data. This comparator lies outside the positive metric model. Its purpose is to isolate the information supplied by the dispersion.

## 3. What if the two scales are unknown?

The value at $s=0$ gives the plateau $z$. For fixed real $t$ take $s\downarrow0$ with $x=t/s$. By continuity of translations in $L^2$,

```math
 \lim_{s\downarrow0}\widehat M(s,t/s)=\int e^{-it v(p)}\,\eta(dp) .
```

For rank one replace $g(q+s)$ by $g(q)$ with error bounded by $`\|g(\cdot+s)-g\|_2\|g\|_2`$. Pass to the limit in the phase by dominated convergence. The general case follows by summing the rank-one terms with their trace weights. The unknown response multiplier drops out since $K(0)=1$. Hence the data determine the positive speed measure $`\nu=v_*\eta`$ of mass $z$, with the notation $`v_*`$ meaning pushforward.

Equivalently one can use scan moments when they exist. For smooth compact pure profiles, $\int R^n M(x,R)dR$ is a polynomial in $x$ of degree $n$ with leading coefficient $\int v^n d\eta$. Apply $(i\partial_p)^n$ to $e^{-ix\omega}g$ in the position moment. Only derivatives all acting on the exponential at first order contribute the top power. Convolution with the position response shifts lower moments only. The cases $n=1,2$ are checked with finite packets. This gives a finite-setting route to individual moments without recovering every coherence.

Now $p/b=v/\sqrt{1-v^2}$. The input has unit trace. Therefore

```math
 1=\int (1+p^2/\lambda^2)\,\eta(dp)
   =z+\frac{b^2}{\lambda^2}\int\frac{v^2}{1-v^2}\,\nu(dv).
```

The final integral is positive and finite. This determines $b/\lambda$, and multiplying $\nu$ by $1+(b^2/\lambda^2)v^2/(1-v^2)$ recovers the unfiltered probability law in $p/b$. One supplied scale now suffices for the inversion in section 2.

For a pure incident state write $p_-,p_+$ for the essential extreme points of its momentum support. The distribution just recovered gives $p_\pm/b$. Let $`s_*`$ be the essential upper endpoint of the positive spatial frequencies where $\widehat M(s,\cdot)$ is not identically zero. This support can be read without knowing either scale. Since $K$ never vanishes and the frequency map in section 2 is injective,

```math
 s_*=p_+-p_- .
```

Indeed the product $g(p)\overline{g(q)}$ has positive squared norm on pairs of arbitrarily small neighborhoods of the opposite endpoints. Fubini in $(s,q)$ detects nonzero slices with $s$ arbitrarily close to the support diameter. No larger $s$ can occur. An $L^2$ state of unit norm cannot have zero support diameter. The ratio of $`s_*`$ to the measured diameter in $p/b$ yields $b$, and hence $\lambda$. For mixed states coherence near both extremes is an extra condition. Positivity of populations alone does not ensure it. A mixture of two wave packets with disjoint supports can lose those cross terms.

## 4. What a finite observer still cannot infer

**Any finite set of probabilities leaves orthogonal pure alternatives.** Fix any nontrivial momentum band and finitely many settings, with effects $E_j$ compressed to that band. Each effect is a positive contraction by (1) of the [packet experiment](README.md). Pick a unit vector $f$ in the band. The span of $f,E_1f,\ldots,E_Nf$ is finite-dimensional. Choose another unit vector $g$ orthogonal to this span, still in the band. The normalized alternatives $(f+g)/\sqrt2$ and $(f-g)/\sqrt2$ are orthogonal, yet all cross terms at the specified settings vanish. Every listed probability agrees exactly. Both profiles can be smooth and compact inside the band by imposing these finitely many linear conditions on a sufficiently large smooth subspace.

**A bounded continuum of settings can be arbitrarily ill-conditioned.** If launch phases are unrestricted, time-shift two orthogonal packets by the same sufficiently large delay. On any bounded rectangle of $x,R$ both flag probabilities then approach zero uniformly by the early-time limit and monotonicity in $R$. The incident states stay orthogonal. Even with a timing calibration, $|K(s)|$ becomes exponentially small at large $|s|/\lambda$ and a finite time range has difficulty resolving nearby frequency differences.

**A single plateau cannot certify motion.** A change of incident spectral phase preserves the terminal probability, all filtered speed moments and the mean inverse speed. The time-dependent response can still change. The [calculation](../../../../papers/records-2026-12-25/Inside-R120/Record/check.py) tests this with a quadratic chirp, opposite phases for the linear comparator, and two translated packets. It also checks the transfer factor by quadrature and reverses the finite-time Fourier integral at 27 off-diagonal entries of a synthetic mixed state. These numerical checks support the written derivation within this model. They do not establish a unique model of nature.
