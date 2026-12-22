[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Stream.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Could all the motion have been present at the start?

[Guide](README.md) · [Data model](Power.md) · [Field bound](Ceiling.md) · [Code](../../collection/Origin/stream.py) · [Results](../../collection/Origin/stream.txt) · [Numerical witnesses](../../collection/Origin/stream_duals.txt)

**A free initial velocity does not close the gap in the linear theory.** Let the initial tracer motions be arbitrary within the speed limit. Allow arbitrary initial density, arbitrary later concentration and any physically admissible density–velocity correlation at each of eight wavelengths. Under the observation and propagation assumptions below, fitting the survey still requires a subsequent source of motion. At the primary tolerance the inferred minimum root-mean-square speed for pure linear coasting would exceed the speed of light in each sky region. This is where the proposed approximation fails. There is no measurement of a superluminal object.

## 1. Observation and transport

Use the [Beutler and McDonald DR12 products](https://arxiv.org/abs/2106.06324), [local extracts](../Selection/Multipoles.md) and [response and covariance in Power](Power.md) at $y=1.61$. Write $k$ for the survey wavenumber, $b=s_V k$ in inverse rulers, and $Y=10600$ for the initial redshift factor. Assume the continuum, large-degree, statistically homogeneous local mapping of that chapter. Use dimensionless power per logarithmic wavenumber and the root of its integral as the band rms. The band runs only from $k_l=0.025$ to $k_h=0.095$ in $`h\,\mathrm{Mpc}^{-1}`$. Power outside is not charged.

Assume a population of freely falling nonrelativistic tracers with linear peculiar velocities, or ancestors faithfully transmitting that velocity field. The potential $P$ is the only source. No independent marker, later kick or formation velocity is included. With $N=\log(Y/y)$, the [geodesic equation](../Selection/Motion.md) and local angular response give
$$
 (W_t/H)'=P/H,\qquad u=-b^2y^2 W_t/H^2 .
$$
Here $H$ at observation uses the calibrated background. For a longitudinal wave the signed physical speed amplitude is $by W_t/H$ up to a fixed phase. Thus the velocity multiplied by $Y/y$ is
$$
 S=-\frac{YH}{b y^2}u=v_i+bY\int_0^N\frac{P}{H}dN',
 \qquad v_i=bY W_{ti}/H_i. \tag{1}
$$
This is the initial speed one would infer by linearly extrapolating free motion. The second term is the later gravitational impulse expressed in the same units. For velocity response power $D(k)$ in survey volume units the band mean square is

```math
 \|S\|^2=\frac{1}{2\pi^2}\left(\frac{Y H}{s_V y^2}\right)^2
 \int_{k_l}^{k_h} D(k)\,dk. \tag{2}
```

The factors of $k$ cancel between the three-dimensional power measure and the velocity conversion. Use linear interpolation of the three true multipoles as in the survey reconstruction, hence also of $D=35P_4/8$. The trapezoid rule is then exact for (2). In the piecewise constant check with equally spaced centres the weights are the same. The calculation uses the cold $H$ and reduces rms by a factor 0.99999 for the late background error. This margin does not account for errors in the assumed mapping itself.

## 2. A check independent of the optimizer's convergence

For each cap let $d,\Sigma$ be the recovered data vector and covariance, rescaled in units of $10^4$ in power. Let $x=(A_i,B_i,D_i)$ collect tracer, cross and motion powers in the same units, $X$ the three-multipole map of [Power](Power.md), and $c^Tx$ the integral (2) with cold $H$. Require

$$
 (d-Xx)^T\Sigma^{-1}(d-Xx)\le q,\quad A_i,D_i\ge0,\quad B_i^2\le A_iD_i .
$$

Take any vector $l$ such that each triple $(a,b',c')$ of $c-X^Tl$ has $a,c'\ge0$, $(b')^2\le4ac'$. Then $aA_i+b'B_i+c'D_i\ge0$. Sum these inequalities and use Cauchy–Schwarz in the covariance metric,

```math
 c^Tx\ge l^TXx\ge l^Td-\sqrt{q\,l^T\Sigma l}. \tag{3}
```

The replay tests [saved vectors](../../collection/Origin/stream_duals.txt) directly, including both diagonal inequalities and the determinant. Numerical optimization supplied the weights. Their validity depends on the displayed tests. The certificates are checked in double precision, with a positive slack in the matrix inequalities.

## 3. How much later forcing?

| Squared covariance tolerance | North, lower bound on $`\|S\|`$ | South, lower bound on $`\|S\|`$ |
|---|---:|---:|
| 24 | 4.17 | 3.20 |
| 36 | 3.34 | 2.28 |
| 48 | 2.79 | 1.61 |
| 64 | 2.24 | 0.90 |

These are chosen radii squared in a 24-number comparison, without a calibrated probability interpretation. The last southern bound does not exclude coasting. At 36, removing the highest two nodes still gives lower bounds 2.38 and 1.26. The [other checks](../../collection/Origin/stream.txt) vary noise, response interpolation, lower edge and geometric stretch.

If initial velocities have total rms at most one in light-speed units, the band projection has norm at most one. This is already very generous in a linear calculation. The triangle inequality in (1) then gives, for $q=36$, a necessary impulse above 2.34 north and 1.28 south. With no later impulse, coasting could instead start at a **later** redshift factor $Y'$ only if $`Y'\le Y/\|S\|`$. Thus $Y'<3166$ north and $Y'<4638$ south from the unrounded bounds. These are necessary conditions.

A potential bound independent of its starting shape follows too. Let $`p_*`$ bound the dimensionless rms per logarithmic interval of $P$ everywhere in this band and throughout the interval. By [Repair](../Return-Field/Repair.md), $\int dN/H<18$. Hence

```math
 \|S\|-1\le 18Y s_V\sqrt{(k_h^2-k_l^2)/2}\ p_* .
```

This requires $`p_*>1.88\cdot10^{-6}`$ north, $`p_*>1.03\cdot10^{-6}`$ south for the same fit radius. The bound needs neither a growing-mode calibration nor an initial velocity correlated with the measured tracer density.

## 4. Does the candidate field supply this impulse?

Use the linear separated phase as the sole gravitational source, the [Ceiling](Ceiling.md) conversion and the larger cutoff $H_s\le3\cdot10^{59}$. Let $Z$ bound $\sqrt{2\mathcal N_s+1}$ across the band. Then $F_Y<3\cdot10^{-14}Z/b^2$. By [Attractor (4)](../Selection/Attractor.md) and the projection bounds in Ceiling, uniformly from $Y$ to observation,

```math
 \|P(b,N)\|_{\log}\le
 \left[0.4+\frac{3.21\cdot10^7}{b^2}\frac{y(N)H(N)}{Y H_i}\right]F_Y .
```

Indeed $p\le0.6$, $`\|A_g\|\le0.65F_Y`$ and $`\|B_d\|\le(3.2\cdot10^7/b^2+0.348)F_Y`$. The margins include the errors of Attractor for $b\le30$. The $H$ in the second term cancels inside (1). Since $H_i>20000$, $b>2.5$ and $\log(k_h/k_l)<1.34$,

```math
 \|S-v_i\|\le3\cdot10^{-14} ZY\sqrt{1.34}
 \left(\frac{0.4(18)}{2.5}+\frac{3.21\cdot10^7}{20000(2.5)^3}\right)<5\cdot10^{-8} Z.
```

Under these assumptions the fit at 36 is impossible if $\mathcal N_s\le3\cdot10^{14}$ everywhere in the band. Unlike [Ceiling §5](Ceiling.md) this bound permits any initial tracer velocity field with total rms at most one. It uses the stated band interpolation and a uniform bound throughout the band. With the [quiet state](Kinetic.md) replace $3\cdot10^{-14}Z$ by $8\cdot10^{-48}(1.1m/Y)^2<9\cdot10^{-34}$, so this prescription also fails the impulse test.

## 5. What can change the answer?

The extrapolation $v\propto1/a$ uses the linear, nonrelativistic law. An initially relativistic free particle redshifts **momentum** as $1/a$ in the homogeneous metric. Its initial momentum divided by mass can exceed unity while its physical speed remains below unity. For example a momentum-to-mass ratio 3.35 corresponds to speed $3.35/\sqrt{1+3.35^2}<1$. Such a population needs a different transport and clustering calculation. A pointwise early speed bound by itself does not exclude it. Nor do these calculations prove that the galaxies at redshift 0.61 inherited an unbroken velocity field from $Y=10600$. Late formation, other forces, errors in the angular response, failures of linear evolution or different early contents change the test.

Run `python stream.py` with NumPy and SciPy. The optional `python stream.py --refit` regenerates the numerical vectors and overwrites the local witness file. Use an extracted copy for that optimization. The direct test is the archived one.
