[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Evidence.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What six expansion measurements can test

**Retrospective numerical comparison · 21 December 2026**  
[Derivation](Sky.md) · [Analysis plan](Plan.md) · [Numerical output](../../collection/Clock-Sky/sky.txt) · [Code](../../collection/Clock-Sky/sky.py) · [Sources](Sources.md)

We used [DESI DR2 Results II](https://arxiv.org/abs/2503.14738) via the [combined BAO likelihood data](https://github.com/CobayaSampler/bao_data/tree/master/desi_bao_dr2). Six redshifts supply both $D_H/r_d$ and $D_M/r_d$. The low-redshift volume-only measurement is excluded. The selected redshifts and an earlier curvature analysis were already known. These are redshift-bin summaries obtained using templates and a fiducial cosmology, treated as point estimates with a common comoving sound horizon. A different physical theory may require a new likelihood extraction.

## The sky quantity

Use the three nodes $0.510,1.321,2.330$. The published transverse ratios at those nodes are $13.58758434,27.60085612,38.98897396$. Take the high-redshift chord slope minus the low-redshift slope. The full covariance propagated through this linear contrast gives

$$\mathcal C_{\rm sky}=-5.99246\ \pm\ 0.91752.$$

This is a dimensionless comparison of transverse distances. The uncertainty is one marginal standard error under the supplied Gaussian approximation. Under the [additional model assumptions](Sky.md) this corresponds to a negative scaled mixed response for one specified pair of loads. **No clock phase or entanglement was measured by DESI.** A nonlinear expansion history is already expected in standard cosmology.

The other possible interior nodes with the same endpoints give $-5.87546\pm1.37969$, $-6.36602\pm0.74175$ and $-7.35591\pm1.80807$ at $0.706,0.934,1.484$ respectively. The contrasts share endpoints and cannot be counted as independent discoveries.

## How much do curvature and the assumed matter law matter?

The main calculation assumes spatial flatness. If the spatial curvature parameter is $k=K r_d^2$, the radial comoving distance in ruler units is $\int_0^m(1-ks^2)^{-1/2}ds$ on the increasing transverse branch. This follows by differentiating the constant-curvature sine or hyperbolic sine distance formula. Taking the same contrast after that transformation gives the following sensitivities with first-order covariance propagation.

| Assumed $k$ | Converted contrast | Error |
|---:|---:|---:|
| −0.0001 | −6.20726 | 0.87609 |
| 0 | −5.99246 | 0.91752 |
| 0.0001 | −5.69517 | 0.96716 |
| 0.0005 | −2.20284 | 1.43053 |

These are examples of conversion sensitivity. No prior or posterior on $k$ is implied. A curvature-dependent constraint also changes the relation between a density variation and an expanding history. This table alone does not extend the matter theorem to such constraints.

## A separate check using the radial observations

Let $x_i=(1+z_i)^3$ and $d_i=D_H/r_d$. In the dust model, a square-root generator with a constant offset inside the root predicts $d_i^{-2}=Ax_i+B$ with $A>0$. For this fit take $B\ge 0$. Ask how far the six observations must move to admit one line. At box size $t$ put

$$L_i=(d_i+t\sigma_i)^{-2},\qquad U_i=(d_i-t\sigma_i)^{-2}.$$

For positive distance intervals the line fits precisely when a common slope exists with

```math
\frac{L_j-U_i}{x_j-x_i}\le A\le\frac{U_j-L_i}{x_j-x_i}\quad(i<j),\qquad 0<A\le\min_i U_i/x_i.
```

Indeed the intervals $[L_i-Ax_i,U_i-Ax_i]$ then have a common nonnegative intercept. The [rational calculation](../../collection/Clock-Sky/sky.py) encloses each marginal standard deviation within $10^{-14}$ using exact integer square roots. The wider intervals still conflict at $t=1.0871498$ and the narrower intervals admit a line at $1.0871499$. The obstruction is the lower slope from 0.934 to 2.330 and the upper slope from 0.706 to 0.934. This minimum worst-coordinate movement has no confidence-level interpretation.

Using a Gaussian least-squares fit in the original distance variables gives the following separate comparison. The six radial rows have zero mutual off-diagonal covariance in the released table. The added transverse contrast correlates with three radial rows. We propagate the full seven-variable covariance by linear transformation.

| Inputs fitted | A | B | $\chi^2$ / degrees of freedom | Implied contrast |
|---|---:|---:|---:|---:|
| Six radial values | 0.00033324 | 0.00090111 | 3.812 / 4 | −6.67603 |
| Six radial and one transverse contrast | 0.00033266 | 0.00090656 | 3.943 / 5 | −6.66627 |

The added misfit after refitting is 0.13147. These data give no strong reason to reject that simple fit. The fitted weights are dimensionless combinations of density, expansion normalization and sound horizon. This is a small subset of DESI's measurements, with no supernova, CMB or structure-growth likelihood. It is not a comparison of the full cosmological models, a preference for this framework or an independent prediction by the authors of the original study.
