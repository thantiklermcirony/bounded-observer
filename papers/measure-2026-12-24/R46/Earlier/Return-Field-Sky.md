Earlier programme note · Return-Field/Sky.md · Links to omitted assets shown as archive paths.

# Can the same universe make its own measuring ruler?

Guide (archive file `README.md`) · Field law (archive file `Dynamics.md`) · Frame and cone (archive file `Frame.md`) · Calculation (archive file `sky.py`) · Results (archive file `sky.txt`)

**Retrospective conditional exclusion.** A spatially isotropic universe filled only by the selected $U(2)$ matter and a cosmological constant can fit all thirteen published DESI DR2 baryon acoustic oscillation distance summaries within 1.52 marginal errors if we give it a ruler. Its own causal past is too short to make that ruler by an early drag epoch. There is a three-row certificate even allowing shifts of four quoted marginal errors. The comparison assumes an expanding FLRW history, applicability of the compressed observations, a shared acoustic scale carried with the expansion, and generation of that scale by propagation from the start of this phase. It does not exclude inherited correlations, extra matter, a transition in the early laws, or the larger Bounded Observer programme.

## 1. Every rank of the matter map

Use Dynamics (5) (archive file `Dynamics.md`) with $c_m=\kappa/(2K)>0$ in units with light speed one. Take $ds^2=-dt^2+a^2(t)d\Sigma_k^2$ on an expanding interval, with $k=+1,0,-1$ in normalized spatial coordinates. Write $\gamma=d\Sigma_k^2$. Do **not** require the individual fields to be homogeneous, or assume that they coincide with cosmic coordinates.

The Einstein equation fixes the positive semidefinite pullback of the internal trace metric,

```math
 B_{\mu\nu}=\tau(A_\mu A_\nu)=(\mathrm{Ric}-\Lambda g)_{\mu\nu}/c_m
 =u(t)\,dt^2+v(t)\,\gamma,\qquad u,v\ge0 .
```

The material density and pressure are $\rho=\kappa(u+3v/a^2)/2$ and $p=\kappa(u-v/a^2)/2$. Thus $\dot u+6Hu+3\dot v/a^2=0$, where $H=\dot a/a$.

**Full rank.** If $u,v>0$ the map is a local diffeomorphism onto the four-dimensional target. In the positive metric $B$ it is a local isometry. Locally $U=e^{i\alpha}S$ with $S\in SU(2)$, so $\tau(A^2)=d\alpha^2+d\Omega_3^2$ with unit three-sphere metric. This is obtained directly by writing $S=x_0I+i\mathbf x\cdot\boldsymbol\sigma$, $x_0^2+|\mathbf x|^2=1$. The product Ricci endomorphism has a parallel one-dimensional kernel and three eigenvalues 2. Isotropy of $B$ forces that unique line to be the time direction. Its unit vector $u^{-1/2}\partial_t$ is parallel, so $\dot v=0$ by taking a spatial covariant derivative. The spatial sectional curvature is $k/v=1$, giving $k=v=1$. This is a statement about the positive pullback metric. Its curvature is not the Lorentzian curvature of the universe.

**Lower ranks and changes of rank.** At any time with $v=0$, differentiability and nonnegativity give $\dot v=0$. If $u=0$, then $dU(\partial_t)=0$ everywhere on that slice. Its spatial derivative vanishes there too, hence $\partial_t B_{ij}=0$. Therefore $\dot v=0$ throughout. Conservation gives $u=Q^2/a^6$ for a constant $Q$. This covers ranks three, one and zero without assuming a smooth passage through a constant-rank chart. In fact the ranks cannot change on the interval. No classification of all lower-rank immersions is needed for the test.

At full rank the field $U=e^{i\alpha(t)}S(x)$ with $S$ the identity map of the unit three-sphere and $a^3\dot\alpha=Q$ realizes the result locally. The sphere identity is harmonic and the phase current is conserved. The Friedmann equation and conservation then give both metric equations. A constant scalar field with homogeneous phase is an example at rank one, taking $S$ constant. 

## 2. What radial observations must obey

Set $y=1+z=a_0/a$ where $a_0$ is today's scale factor. For a shared comoving ruler of present length $r_d$,

```math
 \begin{aligned}
 H^2&=\Lambda/3+(c_m v/2-k)/a^2+c_m Q^2/(6a^6),\\
 F(y)&=(H r_d)^2=A+B y^2+D y^6,\qquad D\ge0,\\
 A&=\Lambda r_d^2/3,\quad B=(c_m v/2-k)r_d^2/a_0^2,\quad
 D=c_m Q^2 r_d^2/(6a_0^6).
 \end{aligned} \tag{1}
```

Here the coefficient $B$ is scalar. Equation (1) follows from $3(H^2+k/a^2)=\Lambda+\rho/(2K)$. Neither the size of the ruler in megaparsecs nor a local value of $H_0$ is needed. At full rank, $B>0$ requires $c_m>2$.

Use [DESI DR2 Results II](https://arxiv.org/abs/2503.14738), the [distributed measurement vector](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) and [covariance](https://raw.githubusercontent.com/CobayaSampler/bao_data/master/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt). We use the six radial rows $d_i=D_H/r_d=1/\sqrt{F(y_i)}$ and their diagonal errors. All thirteen entries and their covariance enter the separate example in §4. The two files are archived and hashed. The same data were previously used in a different curvature test. Neither the choice of model nor the choice of triples is a preregistered prediction.

| $z$ | $D_H/r_d$ | Marginal error | Example in §4 |
|---:|---:|---:|---:|
| 0.510 | 21.86295 | 0.42887 | 22.08815 |
| 0.706 | 19.45535 | 0.33387 | 19.71076 |
| 0.934 | 17.64149 | 0.20104 | 17.40380 |
| 1.321 | 14.17602 | 0.22455 | 14.26453 |
| 1.484 | 12.81700 | 0.51801 | 13.15078 |
| 2.330 | 8.63155 | 0.10106 | 8.63126 |

Take indices $i,j,k$ in increasing redshift, using $0.510,0.934,2.330$. Put
$$
 r_p=\frac{y_j^p-y_i^p}{y_k^p-y_i^p},\qquad
 L_p(X)=(1-r_p)X_i+r_p X_k-X_j .
$$
Then $D=L_2(F)/L_2(y^6)$ with positive denominator, and $B=L_6(F)/L_6(y^2)$ with negative denominator. For each quoted error $s_i$ allow $d_i$ to move independently by $t s_i$. Thus the lower and upper values of $F_i$ are $\ell_i=(d_i+t s_i)^{-2}$ and $h_i=(d_i-t s_i)^{-2}$. Minimize $D$ with $(\ell_i,h_j,\ell_k)$ and $B$ with $(h_i,\ell_j,h_k)$. At $t=4$ these three rows alone give $D>1.9\cdot10^{-8}$ and $B>0$. The code also uses $z=1.321$ in place of the middle row for a stronger bound on $B$.

| Allowed marginal errors | Lower bound on $D$ | Lower bound on $B$ using 1.321 |
|---:|---:|---:|
| 1 | $3.0771\cdot10^{-6}$ | 0.0006508 |
| 2 | $2.0457\cdot10^{-6}$ | 0.0005295 |
| 3 | $1.0273\cdot10^{-6}$ | 0.0004084 |
| 4 | $1.9401\cdot10^{-8}$ | 0.0002869 |

The calculation uses rational arithmetic and rounds each marginal error up at the fifteenth decimal. The $D$ bound reaches zero between 4.019 and 4.020 marginal errors for this triple. These are sensitivity boxes. They are not confidence levels or a survey significance.

## 3. The early propagation test

Suppose the ruler was made by a signal with $0\le c_s\le1$ until $y=y_d$ on this same expanding branch, with no initial separation. In units of its own length the propagation condition is

```math
 1=\int_{y_d}^{\infty}\frac{c_s(y)}{\sqrt{F(y)}}\,dy .
```

An earlier finite starting redshift only reduces the available path. Equation (1), $B\ge0$ and $F(1)>0$ imply $F(y)\ge D(y^6-1)$ for $y\ge1$, independently of the sign of $\Lambda$. Hence

```math
 1\le\frac{1}{2\sqrt{D(1-y_d^{-6})}\,y_d^2},
 \qquad D\le\frac{1}{4(1-y_d^{-6})y_d^4}. \tag{2}
```

For $y_d\ge1000$ this gives **$D<2.51\cdot10^{-13}$**. The conservative lower bound from §2 exceeds this limit by a factor greater than 75,000. Even $y_d\ge61$ is incompatible with that four-error box. The expansion before the ruler was made is essential. A later switch to this dynamics is a different hypothesis.

For orientation [Planck 2018 VI, Table 2](https://arxiv.org/pdf/1807.06209#page=16) gives a drag redshift near 1060 in base ΛCDM. That is a model-dependent benchmark. Here the assumed epoch is exposed as a variable, and the test uses a causal upper bound instead of borrowing the sound speed or the inferred physical ruler length. The pure field model has no photon–baryon plasma. The question is whether even a passive signal with the right causal speed could serve the intended purpose.

## 4. Why checking thirteen numbers alone could mislead

For a trial with curvature parameter $w=k r_d^2/a_0^2>0$ the transverse distance in ruler units is $`\sin(\sqrt w\,J)/\sqrt w`$ with $J=\int_1^{1+z}F(y)^{-1/2}dy$. Use $J$ when $w=0$. For the single volume row use $(z D_M^2 D_H)^{1/3}$ with distances in the same units. Use the supplied full covariance $\Sigma$ for the descriptive squared residual $(d_{\rm trial}-d)^\top\Sigma^{-1}(d_{\rm trial}-d)$.

An illustrative parameter vector found by numerical least squares then rounded is
$$
 (A,B,D,w)=(0.00027216,\ 0.00076163,\ 0.00251563/729,\ 0.000013522).
$$
This is a realizable full-rank solution of (1) with $c_m=2+2B/w\simeq114.65$. Its squared residual is **6.2264**. Every entry is within 1.511 marginal errors. Nevertheless a lightspeed signal by $y_d=1060$ covers at most **0.000240 of one ruler**, using $A,B>0$. Fixing this particular failure by better optimization within the family is excluded by the independent inequalities (1)–(2) within the stated boxes.

For comparison use a flat expansion history $F=0.0008063+0.00034097 y^3+9.1\cdot10^{-8}y^4$, with the constant and cubic coefficient fitted and rounded. Its squared residual is 10.2822. A constant speed about 0.50035 suffices to make the shared ruler by $y_d=1060$, by integrating with $x=1/y$. This is a kinematic control with dust and radiation powers. It does not derive the sound speed or solve recombination. These two example residuals have different numbers of adjusted parameters. They are neither a model ranking nor a fit to the full uncompressed observations.

## 5. How much additional expansion is needed?

Allow a new nonnegative term $E(y)$ in the squared expansion rate, retaining the three terms of (1). Suppose the high-redshift history still bounds $`D\le D_* = 2.51\cdot10^{-13}`$, for example if all terms in $F$ are nonnegative there and the ruler is generated by $y_d\ge1000$. The extended model need not obey that bound if negative terms cancel the stiff component or the dynamics changes.

At the two outer nodes let $f$ be the greater of the fractions $E_i/F_i,E_k/F_k$. Since $E_j\ge0$, the chord equation gives

```math
 f\ge 1-\frac{h_j+D_*L_2(y^6)}{(1-r_2)\ell_i+r_2\ell_k}.
```

At two marginal errors the additional component must supply **more than 10.04% of $H^2$** at one or both of $z=0.510$ and $2.330$. At three errors the minimum is above 5.19%. This is a lower bound on an expansion contribution under the stated decomposition. It does not identify the substance or its equation of state.

## 6. A scale check against the particle assignment

With the normalization of Matter (archive file `Matter.md`), the leading pion benchmark would have $\kappa=F_\pi^2$. Under $K=1/(16\pi G)$, the [CODATA value in particle units](https://physics.nist.gov/cuu/Constants/Table/allascii.txt) and [the 92.28 MeV convention](https://arxiv.org/pdf/1710.00824#page=1) give $c_m=8\pi G F_\pi^2\simeq1.436\cdot10^{-39}$. A full-rank pure-field sky with $B>0$ would require $c_m>2$. This is another failure of a direct shared-scale identification. The chiral-limit constant need not equal the measured decay constant. Adding masses, gauge fields and interactions changes the stress and the hypotheses of the sky result.

The data test is conditional on interpreting compressed BAO summaries as common-ruler distances in this model. The observational extraction uses tracer evolution, fiducial distances, templates and finite redshift bins. We did not refit the survey or establish that the exotic early history supports the observed acoustic feature. The exclusion is a mathematical consistency test under an explicit translation of published observations.
