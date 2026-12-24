[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R120/Meter/Scale.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# If the ruler grows too, what reveals the change?

[Apparatus](README.md) · [Scattering check](../../../../papers/records-2026-12-25/Inside-R120/Meter/check.py) · [Output](../../../../papers/records-2026-12-25/Inside-R120/Meter/check.txt) · [Rational bounds](../../../../papers/records-2026-12-25/Inside-R120/Meter/bounds.py) · [Harmonic proof in Lean](../../../../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean)

In a purely kinetic, homogeneous classical universe, rescale all canonical momenta at a fixed initial configuration. The trajectory through configuration space is the same up to change of parameter. Can the families be distinguished when the reference momenta change too?

**One additional harmonic gives a test against every integer enlargement in this model.** It uses only whether the scalar reverses, with the expanding volume as the continuing clock.

## 1. What is being compared?

Keep the same action, periods, profile width $1/\lambda$ and $\hbar=1$. At constant lapse our kinetic constraint is quadratic in all momenta. For any classical solution $q(t),P(t)$, the pair $q(Mt),M P(Mt)$ solves the same equations. At fixed log-volume $x$ the field coordinates agree. Absolute energies and proper durations can differ. Since $W\le0$, the interacting branch has $p_r(r)^2=p^2-n^2W(r)\ge p^2>0$. No classical incoming ray reverses.

Use preparations $n=1,2$ and compare to $n=M,2M$ with all angular charges and incident momenta multiplied by $M>1$ and the same relative blank prescription at the new harmonic. The first preparation requires $M$ to be an integer. The volume frequency scales by $M$ and the ratio $p/\omega$ is unchanged. The angular wavefunctions themselves differ. The output test deliberately ignores the sector label. The comparison is between quantum analogues of a *ray* similarity. A change of units is a different operation.

## 2. A discrete transparency sequence

Write $k=p/\lambda$, $\ell(\ell+1)=2n^2$, $\ell>0$. Set $z=(1-\tanh[\lambda(r-R)])/2$. Factoring out $e^{ipr}$ in the interacting equation for $W=-2\lambda^2\mathrm{sech}^2[\lambda(r-R)]$ gives
$$
 z(1-z)f''+[1-ik-2z]f'+\ell(\ell+1)f=0.
$$
The solution outgoing to the right with unit amplitude uses $`f={}_2F_1(-\ell,\ell+1;1-ik;z)`$. At the left, the two terms of the hypergeometric connection formula give incident coefficient $1/t$ and a backward coefficient of modulus
$$
 \left|\frac{\Gamma(1-ik)\Gamma(ik)}{\Gamma(-\ell)\Gamma(1+\ell)}\right|
 =|\sin(\pi\ell)|/\sinh(\pi k).
$$
Use [DLMF 15.10.21](https://dlmf.nist.gov/15.10#E21) and [the gamma reflection identity](https://dlmf.nist.gov/5.5#E3), taking limits at integer $\ell$. Conservation of current yields
$$
 t=\frac{\Gamma(1+\ell-ik)\Gamma(-\ell-ik)}
          {\Gamma(1-ik)\Gamma(-ik)},\quad
 \boxed{P_{\rm back}(n,p)=\frac12\frac{s_n}{\sinh^2(\pi p/\lambda)+s_n}},
 \qquad s_n=\sin^2(\pi\ell).
$$
The factor $1/2$ accounts for the free half of the input. The two records still agree after a reversal. No reflected runs are dropped.

Exact transparency occurs precisely when $\ell$ is an integer. This is the square-triangular condition $(2\ell+1)^2-8n^2=1$. Write $a=2\ell+1$. All nonnegative solutions with $a>0$ start at $(1,0)$ and iterate $(a,n)\mapsto(3a+8n,a+3n)$. If $n>0$, the inverse $(3a-8n,3n-a)$ has positive first entry and strictly smaller nonnegative second entry since $`8n/3<a\le3n`$. It preserves the equation. The positive transparent harmonics start
$$
 1,\ 6,\ 35,\ 204,\ 1189,\ 6930,\ 40391,\ 235416,\ldots
$$
The [Lean file](../../../../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean) proves exhaustiveness, growth and the recurrence after the scattering reduction. The [calculation](../../../../papers/records-2026-12-25/Inside-R120/Meter/check.py) also enumerates through $10^6$. This familiar integer equation comes from the quadratic harmonic scaling and the selected well. It has no established connection to elementary particle masses. Beyond the first harmonic a transparent well has several poles and loses the one-to-one reading of the [apparatus paper](README.md).

## 3. A second harmonic separates all integer enlargements

At the first harmonic, reflection alone cannot distinguish $M=6,35,\ldots$. At the second harmonic $s_2>0.84$. For $M\ge2$ and $p>0$,

```math
 \sinh^2(M\pi p/\lambda)\ge M^2\sinh^2(\pi p/\lambda),\qquad
 s_{2M}\le1<M^2s_2.
```

The first inequality follows by convexity on the positive axis. Cross multiplication gives

```math
 \boxed{P_{\rm back}(2M,Mp)<P_{\rm back}(2,p).}
```

This survives averaging over any common positive input distribution with the specified scaling. At large momentum both probabilities can be tiny. A strict inequality alone supplies no uniform practical separation.

## 4. Give the interaction finite extent

Let $W_L$ equal the exact well through $|\lambda(r-R)|\le L$, then taper monotonically in magnitude to zero by $L+1$, with $|W_L|\le |W|$. Keep the kinetic determinant constant as in the [apparatus](README.md). This preserves charge sectors and the free channel. A nonzero compactly supported potential cannot meet the exact two demands of the selection theorem.

**Uniform reflection bound.** Use the local wavenumber $K=\sqrt{p^2-n^2W(r)}>0$ in the interacting channel. The transfer matrix in flux-normalized travelling coordinates has form

```math
 \begin{pmatrix}\alpha&\bar\beta\\ \beta&\bar\alpha\end{pmatrix},\quad
 |\alpha|^2-|\beta|^2=1 .
```

Set $u=\mathrm{arsinh}|\beta|$. Its operator norm is $|\alpha|+|\beta|=e^u$ and reflection probability is $\tanh^2u$. Transfer along concatenated intervals obeys the triangle inequality for $u$, also for inverses. Put $`a_\pm=(\sqrt K\,y\pm y'/(i\sqrt K))/2`$ for the scalar solution $y$. Differentiating gives diagonal entries $\pm iK$ and off-diagonal entries $K'/(2K)$ in the first order system. The diagonal part preserves norm. Thus $u\le\int |K'|/(2K)$. Free propagation phases have unit norm.

For either well the bound on each outer tail is $\frac12\log(K_L/p)$ with $K_L^2=p^2+2n^2\lambda^2\mathrm{sech}^2L$. Compare both transfers to the identical central transfer. All four tails together change $u$ by at most $2\log(K_L/p)$. Taking the limit from finite endpoints is valid because the integrable potential has scattering asymptotes. Since the derivative of $\tanh^2 u$ is bounded by one, including the free half gives

```math
 \boxed{|\Delta P_{\rm back}|\le\tfrac12\log\!\left(1+
       \frac{2n^2\lambda^2}{p^2}\mathrm{sech}^2 L\right).}
```

The ratio inside stays fixed under the joint scaling. No increasingly long tails are needed to separate larger integer alternatives in the specified band.

**First harmonic flag.** At $n=1$ the exact incoming solution has magnitude at most one for incidence from either side. For the cut well the corresponding left-incident solution has magnitude at most two. Follow it from each outer end toward the center. The ratio $(|y'|^2+K^2|y|^2)/K^2$ decreases as $K$ increases, by direct differentiation along that path. At infinity the ratio is at most $2(1+|\rho|^2)\le4$. Integrate the derivative of the Wronskian between this left-incident solution and the uncut right-incident solution. The boundary terms give $2ip$ times the difference of transmission amplitudes up to sign. Therefore

```math
 |t_L-t|\le\|W_L-W\|_1/p\le 4\lambda(1-\tanh L)/p,\qquad
 |\Delta P(11)|\le |t_L-t|/2 .
```

This controls late probabilities for momenta bounded away from zero. It gives no uniform accuracy at threshold.

## 5. A finite rejection test

Take $L=6$, any smooth monotone taper as above, and the following two hypotheses. The momentum distribution may vary arbitrarily within the indicated range.

| Family | Harmonic | Momentum range | Probability of reversal, both channels counted |
|---|---:|---|---:|
| Baseline | 2 | $0.2\le p/\lambda\le0.3$ | at least 0.204 |
| Any integer enlargement $M\ge2$ | $2M$ | $0.2M\le p/\lambda\le0.3M$ | at most 0.142 |

Indeed $s_2>0.84$, $\sinh^2(0.3\pi)<1.19$, $\sinh^2(0.4\pi)>2.59$ and $\cosh6>200$. The tail error is below $1/400$ by $\log(1+z)\le z$. The [rational checks](../../../../papers/records-2026-12-25/Inside-R120/Meter/bounds.py) use the alternating series for Machin's formula for $\pi$, $\cos x\ge1-x^2/2$ near zero and power series with a geometric bound on the positive remainder. The [Lean algebra](../../../../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean) propagates those inequalities to a gap of at least 0.062, including arbitrary finite mixtures.

For 1,000 independent trials classify as baseline when at least 173 clocks return to the incident side. The two worst-case classification error probabilities are below 0.006 and 0.0035 respectively by exact binomial sums in the [script](../../../../papers/records-2026-12-25/Inside-R120/Meter/check.py). The count includes every trial. These are model discrimination errors conditional on the input band, charge multiplicities and reliable access to the outgoing direction. Calibration drift, late arrivals and losses must be bounded before assigning these error rates to data. A finite-range interaction and finite sample count alone imply no uniform observation deadline over all spectral phases. See the distinct [finite-time test](../Record/README.md) for prepared packets. No such field experiment is reported.

The [numerical replay](../../../../papers/records-2026-12-25/Inside-R120/Meter/check.txt) integrates the differential equation directly for nine cases and compares the complex transmission and reflected power with the formulas. It repeats the calculation for 45 smooth cutoffs and momentum settings. These calculations validate an implementation of the test. They supply no empirical evidence that this is a matter sector of our universe.
