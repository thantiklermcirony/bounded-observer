# Measuring the triangle without imaginary clocks

**R211 · A finite error budget for [the comparison theorem](Triangle.md)**

The Laplace tilt need not be a device that evolves in imaginary time. Ordinary translations of a real smeared probe suffice as an ideal limit. The assumptions are access to centered second moments of real sums of smearings, translation invariance, a stable range of labels and the ability to reduce the smearing width. Each is a condition on a laboratory. Constructing those controls from a Hamiltonian remains open.

## 1 · Recover the quantity from a real record

Take a nonnegative smooth unit-mass compact pulse $f_\delta$ supported in a coordinate ball of radius $\delta$. The pulse is a spacetime averaging function, with dual norm chosen for $p$. The smeared connected measure $d\mu_\delta=|\widehat f_\delta(p)|^2d\mu$ is finite with all polynomial moments. Measure the real covariance

```math
C_\delta(a)=\int\cos p(a)\,d\mu_\delta(p).
```

The difference of the centered variances of the sum and difference of the shifted and original probes, divided by four, gives this quantity. These are separate runs. They need no simultaneous sharp measurement of noncommuting operators. The prescription requires the combined smears as observables.

The Fourier integral of the Cauchy density is $e^{-|u|}$, by closing the contour at the pole with positive or negative imaginary part according to the sign of $u$. Fubini and stability therefore give

```math
Z_\delta(z)=\int_{\mathbb R}\frac{C_\delta(sz)}{\pi(1+s^2)}\,ds
=\int e^{-p(z)}\,d\mu_\delta(p).
```

Take the difference $[Z_\delta(x-hy)-Z_\delta(x+hy)]/(2h)$. As $h\downarrow0$ this gives $b^\delta_x(y)$. As $\delta\downarrow0$, dominated convergence gives the desired $b_x(y)$ for the unsmeared spectrum. A fixed compact detector can break the symmetry of a perfectly invariant field. Testing its raw finite spectrum indiscriminately would reject the very theory used as the control.

## 2 · A finite implementation

Assume $h>0$ and $h p(y)\le p(x)/2$ on the support, available from a known stability margin. For each sign use the positive half-line up to $L$, divided into bins of maximum width $\Delta$. Use each midpoint $s_j$ with exact mass $2(\arctan s_{\rm right}-\arctan s_{\rm left})/\pi$. Let $\epsilon$ bound the simultaneous absolute covariance errors at the sampled translations. Put $M=C_\delta(0)$ and $m_z=\int |p(z)|d\mu_\delta$. One can bound $m_z$ by $\sqrt{M\int p(z)^2d\mu_\delta}$ with the second factor measured from the derivative pulse. Use independent upper bounds if those measurements are uncertain.

Each of the two estimates of $Z_\delta(z)$ then has absolute error at most

$$
E_z=M[1-2\arctan(L)/\pi]+\tfrac12\Delta m_z+\epsilon .
$$

The terms use the missing probability mass, Lipschitz continuity of the cosine and the sum of the positive weights. The total reading error obeys

```math
|\widehat b_x(y)-b_x(y)|
\le \frac{E_{x-hy}+E_{x+hy}}{2h}
+\frac{h^2}{6}\int p(y)^3 e^{-p(x)/2}\,d\mu_\delta
+\delta^2\int p(y)\|p\|^2 e^{-p(x)}\,d\mu . \tag{1}
```

The second term follows from $\sinh u-u\le u^3 e^u/6$ for $u\ge0$. For the third, $1-|\widehat f_\delta|^2$ is a phase variance, at most the mean squared distance of the phase factor from 1, hence at most $`\delta^2\|p\|^2`$. The third term concerns the **unsmeared** spectrum. An upper bound on unseen spectral weight is extra information. Temperateness alone gives convergence for each fixed model and no uniform finite rate across all models. A known envelope $`\int (1+\|p\|)^{-N}d\mu\le A`$ and $`p(x)\ge c_x\|p\|`$ suffice by taking the supremum of the remaining polynomial times exponential. Smaller $\delta$ can greatly increase $M$. The limits must be planned together.

For a triangle with six strictly positive reading intervals, multiply the three lower endpoints on one side and compare with the three upper endpoints on the other. Disjoint product intervals exclude exact balance at the stated coverage. Equivalently compare the log ratio to zero. If every reported reading is within relative error $\eta<1$ of its true value then the log ratio differs by at most $3\log((1+\eta)/(1-\eta))$. No independence assumption is needed for simultaneous bounds. Passing finitely many tests establishes consistency on those tests.

## 3 · Recovering coordinates despite unknown gains

Separable gains cancel in the triangle but affect the fitted matrix. Write the basis labels as rows of $X$ and take the observed basis matrix $R$. In the exact model with recovered form $G$ it has the form $R=\mathrm{diag}(s)XGX^T\mathrm{diag}(d)$, with positive factors. Its invertibility follows from the theorem. Add a column measuring $`y_*=\sum\lambda_i u_i`$ with all coefficients positive, for example a convex combination inside a small ball of stable labels. Let $w$ be that column. Linearity gives

```math
(R^{-1}w)_i/\lambda_i=d_*/d_i.
```

Multiply the original columns by these corrections to obtain $A$. Form $H_{ii}=A_{0i}/A_{i0}$. Then $X^{-1}HA X^{-T}$ is proportional to $G$. No clock calibration can be inferred from a purely algebraic symmetry of a matrix without known relationships among the label settings. Ill-conditioned inversions can make recovery unreliable even when the uncalibrated rejection test is accurate.

[cycles.py](cycles.py) checks this reconstruction with drift, unequal scales and independent gains. [screen.py](screen.py) checks the real-time formula and finite budget on a finite spectrum with a known pulse. Neither calculation uses patient or laboratory data.

## 4 · A tighter finite test with a spectral gap

A first-order continuity bound can hide a real failure. The executable example uses ordinary midpoint quadrature on $g(s) C_\delta(sz)$ with $g(s)=2/[\pi(1+s^2)]$ for positive $s$. For a bin of width at most $\Delta$, Taylor's formula about the midpoint bounds the error by $\Delta^2/8$ times the integral of the absolute second derivative on the bin. The linear term integrates to zero. Use $\int g=1$, $\int|g'|=2/\pi$ and $|g''|\le2g$. On the omitted tail integrate each cosine by parts once to obtain a bound $2g(L)/p(z)$ using monotonicity of $g$. Thus one can replace $E_z$ in (1) by

```math
\frac{4}{\pi(1+L^2)}\int\frac{d\mu_\delta}{p(z)}
+\frac{\Delta^2}{8}\int [p(z)^2+4p(z)/\pi+2]\,d\mu_\delta
+\epsilon_{\rm sum}.
```

This requires a finite inverse moment, supplied for example by a gap. The last term bounds error of the weighted sum. In [the five-frequency simulation](screen.txt), the known spectrum supplies the moment bounds and only the sampled real covariances enter the estimates. Use a box pulse with the max norm, $\delta=0.002$, $h=0.02$, $L=1200$, $\Delta=0.002$ and $10^{-6}$ allowance per weighted sum. The forward product lies above 4.217 and the reverse lies below 4.020. This rejects balance on one triangle in the synthetic example. The arithmetic is floating point with an explicit allowance, not a rigorous computer interval proof. The example has finite moments even without smooth pulses.
