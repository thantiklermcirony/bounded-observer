# Four photon lines give a coupling ratio

[Map](../README.md) · [Apparatus](../Exchange/README.md) · [Comparison theorem](../Compare/README.md) · [Angular inverse](../Spectrum/README.md) · [Formal algebra](Lines.lean) · [Log](Lean-log.txt) · [Trials](check.py) · [Results](results.txt)

Consider two internal changes $s=A,B$ in the finite mediator apparatus. The upper and lower states of each can in principle decay to the same final state $G^-$. We assume all four are prepared, each has an allowed radiative channel into exactly two photons and the same daughter, and the dressed energies serve as rest energies. There is no derivation here of the emission probabilities. “Line” refers to a single parent and daughter mass, allowing a distribution of photon energies.

## 1 · Restore what the finite coupling changes

Write $g_0=M_G^->0$ for the final mass, distinct from the coupling $g$. The parent masses are $g_0+(\Omega_G\pm\Omega_s)/2$. If the measured daughter fractions are $\rho_s^\pm$, set

$$
u_s=1/\rho_s^- -1,\qquad w_s=1/\rho_s^+ -1 .
$$

Energy differences give two separate checks,

$$
u_s+w_s=\frac{\Omega_G}{g_0},\qquad
u_sw_s=\frac{\Omega_G^2-\Omega_s^2}{4g_0^2}.
$$

The first forces **equal sums**. The second gives

$$
R_{\rm out}=\frac{u_Aw_A}{u_Bw_B}
=\frac{\xi_G-\xi_A}{\xi_G-\xi_B}.
$$

With the specified apparatus $0<\Omega_A<\Omega_B<\Omega_G$, so $`u_B<u_A<w_A<w_B`$. Even if the four lines have lost their names, the ratio is the product of the middle two divided by the product of the extremes. A sum mismatch rejects this identification. Extra lines or an unknown daughter can invalidate the sorting rule. Unlike the lower branch ratio alone, the four-line statistic is exact at finite coupling.

[Batch](../Batch/README.md) gives a single-window inverse under generic conditions. [Spectrum](../Spectrum/README.md) can separate the four fractions from mixed powers when its finite source and speed assumptions hold. [Poisson](../Poisson/README.md) uses a richer record.

## 2 · A finite numerical route for one shape per preparation

For this calculation only, each preparation has one fixed energy sharing and opening angle, with independent isotropic orientations. The four preparations are measured in separate runs in random order. The observer receives four independently scaled **population spectra** through degree 96. No list of masses or preselected gap ratios enters the reconstruction.

Write $b_\ell$ for the power with its known angular prefactor removed. Up to a common scale the high degrees satisfy $b_\ell=C+BP_\ell(c)+\epsilon_\ell$, where $C=x^2+y^2$, $B=2xy$, $c$ is the opening cosine, and $\epsilon_\ell$ decays geometrically up to polynomial factors by [Spectrum](../Spectrum/README.md). In the trial use $`0<c<1`$ and $x>y$. Fit

```math
\frac{(\ell+1)b_{\ell+1}+\ell b_{\ell-1}}{2\ell+1}
\simeq c\, b_\ell+(1-c)C
```

for degrees 60 through 94 by the Legendre recurrence, and estimate $B$ by projecting the residual $b_\ell-C$ onto $P_\ell(c)$. This estimates $d=(x-y)/(x+y)=\sqrt{(C-B)/(C+B)}$. Infinite precision at a fixed cutoff does not remove the error from ignoring recoil in this fit.

Let $p=(1+d)/2$, $r=1-p$, $k=\sqrt{1-2pr(1-c)}=q/(x+y)$. Then $a_1=-(p+rc)/k$ and $a_2=-(r+pc)/k$. Set $T=p P_2(a_1)+r P_2(a_2)$. It is positive for $c>0$, since $p a_1+r a_2=-k$ and $k^2>1/2$. The low degree gives

$$
\frac{b_2-C-BP_2(c)}{C+B}=2T U+U^2,\qquad U=k f_2(v)/v .
$$

Take the positive root. Expanding $(1-vt)^{-3}$ in the recoil integral and collecting powers gives

$$
f_2(v)/v=\sum_{j\ge1}\frac{12v^{2j-1}}{(2j-1)(2j+1)(2j+3)} .
$$

It is strictly increasing for $`0<v<1`$, giving a unique speed for consistent data. Then $z=k/(v+k)$ and $m=z\sqrt{1-v^2}$. The remaining two energies follow from $p,r$.

## 3 · Failure with imperfect angular powers

The [trial](results.txt) uses $g=1$, detuning drawn from 7 to 40 and $g_0$ from 50 to 130. Each of the four spectra gets its own scale and shape. Use 100 four-line comparisons per mechanism. Success means absolute error below 0.01 on the recovered ratio.

| Independent multiplicative Gaussian noise on each power, standard deviation | $R=1.5$ | $R=4.5$ |
|---|---:|---:|
| 0 | 100 | 100 |
| 0.000001 | 100 | 100 |
| 0.0001 | 9 | 6 |
| 0.001 | 0 | 0 |

Every noiseless error was below $10^{-5}$. In contrast, the weak lower transitions make subtraction very sensitive to small errors. This tests one estimator on simulated population powers with artificial errors. A finite instrument has to estimate the powers themselves, with correlations between errors and a potentially large noise floor. The numerical example has no efficiency guarantee for mixed spectra.

The [formal statements](Lines.lean) check extracting energy and mass fractions from specified coefficients, recovering a photon energy from its angle and the mass shell, the sum and product identities, and the ratio when the differences of squares obey the coupling law. The spectral fit and the leading gravitational equations remain separate.
