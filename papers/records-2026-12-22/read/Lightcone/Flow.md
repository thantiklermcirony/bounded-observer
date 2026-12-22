[All studies](../../ORDER.md) · [Original source](../../collection/Lightcone/Flow.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Does the earlier growth solution supply the missing motion?

[Overview](README.md) · [The failed directional test](Anisotropy.md) · [Calculation](../../collection/Lightcone/flow.py) · [Output](../../collection/Lightcone/flow.txt) · [SDSS extract](../../collection/Lightcone/anisotropy_sdss.txt)

**It supplies a plausible conditional repair.** Use the pressureless growing mode of [Chapter 29](../Structure/Growth.md) and a population whose initial number excess is proportional to the same spatial field. One fitted constant at redshift 0.38 transfers the average and directional curves to 0.51 and 0.61 without fitting any further coefficients. The large directional discrepancy is greatly reduced. This uses the established linear theory of coherent motion and measured starting correlations. The samples overlap. There is no evidence here of a unique law of gravity.

## 1. Change the physical preparation

Pure spatial marker waves leave the phase contrast zero at first order. An **independently seeded** growing phase solution can coexist with them by [linear separation](../Structure/Split.md). The following calculation takes that growing solution to dominate the galaxy pattern. It replaces the three frozen waves in [Fossil](Fossil.md). Treating the same measured average as both a pure frozen signal and a growing signal would count it twice.

Use the locally plane-parallel, linear pressureless approximation of [Growth](../Structure/Growth.md) with growth $D(0)=1$ today and $v=dD/d\log a$. The [density](../Structure/Bound.md) and [velocity](../Structure/Velocity.md) results control specified large-scale modes of this reference. No result extends their accuracy to an arbitrary measured small-scale spectrum. Take a common spatial amplitude field $F$. If matter and a conserved test population share peculiar velocities, the difference of their linear number contrasts in the cold limit is conserved. Assume this difference is $BF$ with a single constant $B$. Then

$$
 \delta_m=DF,\qquad \delta_g=(D+B)F,\qquad b_g=1+B/D,\qquad
 \beta=v/(D+B).
$$

This is [passive bias evolution](https://iopscience.iop.org/article/10.1088/0004-637X/767/2/122). Conservation alone leaves an arbitrary initial field. Taking it proportional to $F$, neglecting independent decaying velocities, and treating the three samples as one population are additional assumptions.

Let $\mu_k$ be the line-of-sight cosine of a Fourier mode. Continuity and the radial velocity gradient in the observed counts give $(D+B+v\mu_k^2)F$. Projecting the square into angular orders zero and two gives

$$
 a_0=(D+B)^2+\tfrac23(D+B)v+\tfrac15v^2,\qquad
 a_2=\tfrac43(D+B)v+\tfrac47 v^2.
$$

The [Kaiser–Hamilton relation](https://academic.oup.com/mnras/article/393/4/1183/1005486) for the correlation monopole $m$ and quadrupole $q$ follows from $-j_2(x)=j_0(x)-3j_1(x)/x$ and the spherical average of $j_0$. It reads

$$
 q(s)=R(\beta)\left[m(s)-\frac3{s^3}\int_0^s m(u)u^2du\right],
 \qquad R=\frac{a_2}{a_0}=\frac{4\beta/3+4\beta^2/7}{1+2\beta/3+\beta^2/5}.
$$

For $\beta\ge0$ this is one-to-one wherever the shape difference is nonzero. The cross-multiplied difference of two ratios factors as $(y-x)[4/3+4(x+y)/7+4xy/35]$. Thus a common spatial field makes a testable demand on how density and motion agree.

## 2. Fix the inner integral or remove it

Use the same pre-reconstruction monopole, quadrupole, inferred bin compression and covariance as [Anisotropy §2](Anisotropy.md). In this additional diagnostic neglect the small difference between radial and transverse fiducial conversion, spatial curvature in the short-wavelength mode relation, wide angles, survey window, selection, nonlinear flows and optical corrections. It is a different approximation from the preceding frozen bound.

Set each monopole bin $[a_i,b_i]$ to a constant $m_i$. With $d_i=b_i^3-a_i^3$, $k_i=3\log(b_i/a_i)/d_i$, and $C_0$ the integral $3\int u^2m(u)du$ below the first bin, exact volume averaging of this interpolant gives

```math
 q_i=R k_i\left(a_i^3 m_i-\sum_{j<i}d_jm_j-C_0\right).
```

The portion of the integral in the current bin cancels the local constant except for the $a_i^3$ term. Take the release's first 25 unit rows as a direct proxy for $C_0$ below 25, then use the five-unit bins through 145. Test the 19 quadrupole bins from 50 to 145. At fixed $R$ write the residual as a linear combination of the 48 released compressed measurements plus an offset for $C_0$. Propagate the full 48-by-48 covariance including cross terms. The rows below 25 have no matching covariance here. The calculation conditions on their values. Extending the integral into the nonlinear region is a significant physical approximation.

Minimize the squared covariance norm over $\beta$ in sample one, giving $\beta=0.32340$ and $B=0.96429$. Keeping this $B$ and using each sample's own monopole gives

| Redshift | Predicted $\beta$ | Individually fitted $\beta$ | Squared residual | Squared residual with $B=0$ |
|---:|---:|---:|---:|---:|
| 0.38 | 0.32340 | 0.32340 | 20.37 | 128.59 |
| 0.51 | 0.33325 | 0.33008 | 19.87 | 151.99 |
| 0.61 | 0.33768 | 0.31700 | 16.24 | 176.91 |

These scores use the covariance at each trial value. They are consistency diagnostics, with no significance assigned to score differences. Reducing or increasing all sub-25 integrals by 25% changes fitted $B$ to 0.659 or 1.275, with similarly modest residuals. Setting the integrals to zero changes $B$ to −0.177 and raises the scores to 37.53, 25.61 and 24.86. The loading is not precisely determined.

Alternatively drop the inner measurement and project out an arbitrary $s^{-3}$ term per sample. This absorbs **any** inner integral, including nonlinear changes confined there. The preferred $B$ changes to 1.187. Even a pure $s^{-3}$ template without predicted motion now scores 24.95, 30.38 and 22.90 against 20.31, 20.39 and 15.97 for passive growth. The smooth part of the signal is influential. A free inner term at zero growth is a nuisance control, not the physical no-motion prediction. The reference tails in the [output](../../collection/Lightcone/flow.txt) are fixed-coefficient illustrations on 18 dimensions, inapplicable as fitted or joint probabilities.

## 3. Remove the target monopoles too

Keep the first sample's measured monopole $m_1$, its inner proxy and fitted $B$. For later samples use

$$
 \widehat m_i=\frac{a_{0i}}{a_{01}}m_1,\qquad
 \widehat q_i=\frac{a_{2i}}{a_{01}}(m_1-\bar m_1).
$$

Here $\bar m_1$ is the spherical average implemented above. No later data enter these curves. Each target supplies 38 numbers for comparison. For a descriptive distance use the target covariance plus the first sample's monopole covariance propagated by this linear map, conditioning on $B,C_0$ and dropping unknown cross-sample covariances.

| Target | Monopole multiplier | Directional multiplier | Squared distance on 19 monopoles | On 19 quadrupoles | Joint on 38 |
|---:|---:|---:|---:|---:|---:|
| 0.51 | 0.948530 | 0.387066 | 15.98 | 24.35 | 37.47 |
| 0.61 | 0.911157 | 0.376313 | 14.40 | 17.04 | 30.81 |

The joint column includes within-sample covariance. These are retrospective transfers between overlapping samples, after seeing the discrepancy. Their apparent agreement is compatible with ordinary gravitational infall. A defensible next comparison needs an independently selected population, its actual selection and velocity model, a well specified window and a prediction of the initial correlation. The original aim of deriving all of that from bounded records remains open.
