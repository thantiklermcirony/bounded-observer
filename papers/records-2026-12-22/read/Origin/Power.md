[All studies](../../ORDER.md) · [Original source](../../collection/Origin/Power.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much growing power do the galaxy motions require?

[Chapter guide](README.md) · [Cold growth](../Selection/Attractor.md) · [Survey response](../Selection/Multipoles.md) · [Calculation](../../collection/Origin/power.py) · [Output](../../collection/Origin/power.txt)

**Allowing the galaxies to start as concentrated as we like cannot replace the required motion in this linear model.** Give each measured wavelength an independent tracer density power and any physically allowed correlation with motion. To bring the northern BOSS data within a squared covariance distance of 36, at least one of eight tested nodes requires dimensionless growing rms above $3.57\times10^{-6}$. The southern bound is $2.63\times10^{-6}$. A ceiling of $10^{-13}$ at every node gives essentially the same discrepancy as zero velocity.

The **shape** of the required spectrum is less securely determined. With one unknown constant galaxy bias per sky region, the recovered dimensionless growing power declines roughly as the inverse square of wavenumber. Even the best single slope misses structure. Allow a different bias at each wavelength and a much shallower red spectrum becomes competitive. Allow imperfect density–motion correlation as well, and even constant dimensionless starting power is harder to rule out.

This comparison works backwards to the **growing component at the start of the cold calculation**, $1+z=10600$. It does not measure a primordial spectrum before any intervening transfer. It depends on a calibrated relation between the motion of the measured population and the growing field.

## 1. From growing amplitude to measured motion

Use the dimensionless amplitude $A_g$ of [Attractor](../Selection/Attractor.md). In the cold growing solution the potential is $P=p A_g$ with $p_i=3/5$. The dimensionless velocity potential is $(1-p)A_g$. Write $y=1+z$, $C=0.00034124$, $H^2=0.00080594+C y^3$ and $\rho=3Cy^3/(2H^2)$. With expansion time $N=\log(10600/y)$,

$$
 p'=-p+\rho(1-p),\qquad
 \Delta=-\frac{2k_0^2 p}{3Cy} A_g,\qquad
 u=-\frac{k_0^2y^2(1-p)}{H^2}A_g=f\Delta,\qquad
 f=\rho\frac{1-p}{p}.
$$

Here $u$ is the dimensionless infall response multiplying $\mu^2$ in the observed galaxy mode $g+\mu^2u$. This uses the [free-fall and growth assumptions](../Selection/Motion.md), with no independent marker wave, velocity bias or important decaying contribution. It is a local large-degree approximation to the closed spatial geometry. All fitted modes have $k_0$ below 30, in the previously controlled range.

In the BOSS fiducial coordinates let $k$ be in $`h\,\mathrm{Mpc}^{-1}`$. Use $k_0=s_V k$ in inverse ruler units, with $s_V=(101.021839^2\times100.516238)^{1/3}=100.8530$ from the [distance conversion at redshift 0.61](../Lightcone/Anisotropy.md). This is the volume-equivalent scale, with anisotropic stretch tested separately. Use the same fiducial volume convention for all powers, so an isotropic rescaling cancels out of $k^3P(k)$.

At the pivot $`k_*=0.05`$ the cold calculation gives $p=0.550604$, $f=0.781823$, $`k_{0*}=5.04265`$ and $`u_*=-13282.76 A_{g*}`$. If $D(k)$ is the power of $u$ in $(h^{-1}\mathrm{Mpc})^3$, the dimensionless growing power per unit log wavenumber is

```math
 \mathcal P_g(k)=\frac{k^3P_{A_g}(k)}{2\pi^2}
 =3.58925\times10^{-14}\,\frac{k_*}{k}\,D(k).
 \tag{1}
```

The growing **potential** at the starting surface has dimensionless power $0.36\mathcal P_g$. Identifying $A_g$ with a curvature perturbation in an earlier epoch requires a separate matching law. If the actual velocity response is a factor $v_b$ larger than assumed, divide the inferred growing rms by $|v_b|$. Another independent source of angular power could change the inference more fundamentally.

**Matching the normalization in [Ceiling §5](Ceiling.md).** Equation (2) below constrains velocity directly. Even when the decaying mode is important, use (1) to define an equivalent velocity rms by $`\mathcal A_{\rm vel}^2=3.58925\times10^{-14}(k_*/k)D(k)`$, without interpreting it as actual growing power. In terms of the tracer velocity potential this equals the square of $`\|W_t\|H_c^2/[(1-p)H^2]`$ since $u=-k_0^2 y^2 W_t/H^2$ and $H_c$ is the cold rate used in (1). For an isotropic smooth envelope of sphere degrees $j$, changing from power per $\log(j+1)$ to power per $\log k_0$ multiplies it by $j(j+2)/(j+1)^2$ because $k_0\propto\sqrt{j(j+2)}$. The factor is below one and within $2\times10^{-8}$ of one at the eight nodes. Thus using the larger sphere convention as a ceiling is conservative in this local approximation. This comparison assumes the angular response and the smooth interpolation used below.

## 2. The data and the weakest tracer assumption

Use the [previous extraction](../Selection/Multipoles.md) of the [Beutler and McDonald BOSS DR12 products](https://fbeutler.github.io/hub/deconv_paper.html) for the two Galactic caps separately. Keep all three even multipoles, the wide-angle and window matrices and the full transformed mock covariance. The primary band contains eight nodes from 0.025 to 0.095. These tests concern **node values**, with the earlier interpolation between them, and leave the other recovered nodes unrestricted. An arbitrary continuous spectrum with unresolved structure is outside that finite observation model.

Let $A_i,B_i,D_i$ be the tracer auto-power, real cross-power and velocity auto-power. Allow $A_i,D_i\ge0$, $B_i^2\le A_iD_i$ separately at every node. This is the positive-semidefinite covariance condition. The angular model gives

$$
 P_0-N_s=A_i+\tfrac23 B_i+\tfrac15 D_i,\qquad
 P_2=\tfrac43 B_i+\tfrac47 D_i,\qquad P_4=\tfrac8{35}D_i.
$$

The residual shot term $N_s$ is zero in the baseline. The calculation repeats with residual white offsets of both signs passed through the full survey response. A completely unconstrained negative residual could hide a large tracer power and would defeat the amplitude argument below. The supplied covariance is held fixed.

## 3. A lower bound with no assumed spectrum or density bias

Write $d$ for the 24 recovered power estimates after any trial noise correction, $V$ for their covariance, $m$ for a candidate mean and $Q=(m-d)^t V^{-1}(m-d)$. Use $d_a$ for just the angular orders 2 and 4 and $V_a$ for their covariance submatrix. Put

$$
 w=V_a^{-1}d_a,\qquad Q_0=d_a^t w.
$$

With zero velocity the cross-power vanishes too. Profiling the monopole freely gives exactly $Q_0$ because the only constraints are zero mean in the two angular orders. The minimizing tracer powers $d_0-V_{0a}w$ are all positive in the checks.

Suppose $Q\le q$ and $e=\max_i\sqrt{\mathcal P_g(k_i)}$. Let $L$ extract the tracer auto-power by $P_0-N_s-P_2/2+3P_4/8$. Cauchy–Schwarz in the covariance metric gives

```math
 A_i\le a_i(q)=(Ld)_i+\sqrt{q(LVL^t)_{ii}},\qquad
 D_i\le g_i e^2,\qquad
 g_i=\frac{k_i}{k_*\,3.58925\times10^{-14}} .
```

The code uses the unrounded factor in (1). A second application of Cauchy–Schwarz gives $w^t m_a\ge Q_0-\sqrt{Q_0q}$. But $`|B_i|\le\sqrt{a_i(q)g_i}\, e`$. Consequently

$$
 Q_0-\sqrt{Q_0q}\le c_1(q)e+c_2 e^2,\qquad
 c_1(q)=\tfrac43\sum_i |w_{2i}|\sqrt{a_i(q)g_i},
$$
$$
 c_2=\sum_i g_i\max(0,\tfrac47 w_{2i}+\tfrac8{35}w_{4i}).
 \tag{2}
$$

For $`q<Q_0`$ the positive root gives a necessary minimum on the largest growing rms somewhere in the band. It need not be at the pivot, nor at the same node in the two caps. For an upper ceiling $e\le E$, zero velocity is a feasible trial. The optimum is at most $Q_0$, so using $a_i(Q_0)$ in (2) gives

$$
 Q_{\min}\ge\frac{\max(0,Q_0-c_1(Q_0)E-c_2E^2)^2}{Q_0}.
$$

| Cap | $Q_0$ | Lower bound on $Q_{\min}$ at $E=10^{-13}$ | Required $e$ at $q=24$ | At $q=36$ | At $q=48$ |
|---|---:|---:|---:|---:|---:|
| North | 193.51419 | 193.51418 | $4.14\times10^{-6}$ | $3.57\times10^{-6}$ | $3.11\times10^{-6}$ |
| South | 89.63350 | 89.63349 | $3.57\times10^{-6}$ | $2.63\times10^{-6}$ | $1.89\times10^{-6}$ |

The tolerances are choices of fit radius in this measurement space. For instance $q=36$ means radius six over the full 24-number vector. It is not a six-standard-error test of one parameter. These are deterministic inequalities given the response, calibration, powers and covariance. They do not assign a probability to an early-universe theory.

## 4. The pivot and the shape with one bias

Now suppose $g=b_g\Delta$ with a single unknown positive $b_g$ in each cap. Fit $\beta=f/b_g$ and eight independent powers $D_i$. The angular coefficients become

```math
 (P_0-N_s,P_2,P_4)=D_i
 \left(\beta^{-2}+\tfrac23\beta^{-1}+\tfrac15,\,
 \tfrac43\beta^{-1}+\tfrac47,\,\tfrac8{35}\right).
```

The pivot uses the average of the fitted velocity powers at 0.045 and 0.055. These results come from one joint fit per cap, so estimates at different wavenumbers have correlated errors.

| Quantity | North | South |
|---|---:|---:|
| Inferred bias $b_g$ | 2.824 | 2.580 |
| $\mathcal P_g(0.025)$ | $2.60\times10^{-10}$ | $4.00\times10^{-10}$ |
| $\mathcal P_g(0.050)$ | $8.20\times10^{-11}$ | $9.71\times10^{-11}$ |
| $\mathcal P_g(0.095)$ | $2.23\times10^{-11}$ | $2.56\times10^{-11}$ |
| $`\sqrt{\mathcal P_g(k_*)}`$ | $9.06\times10^{-6}$ | $9.86\times10^{-6}$ |
| Pivot power interval at $\Delta Q=3.84$, units $10^{-11}$ | 5.99–10.77 | 5.80–14.76 |

At fixed $\beta$, least squares supplies the fitted pivot $d_\beta$, its standard error $s_\beta$ and distance $Q_\beta$. Constraining the velocity power at the pivot to $`d_*`$ adds $`(d_*-d_\beta)^2/s_\beta^2`$. The code takes the outer endpoints over $\beta$ before applying (1). These are profile distances, without a claim of exact confidence coverage.

**How much comes from velocity alone?** Under the same linear angular law $D=35P_4/8$, independent of the density bias and cross-power. Using just this combination at the pivot gives $11930\pm16402$ north and $62899\pm27462$ south. A one-sided 95% upper reference using a Student quantile with 2,047 degrees of freedom gives $`\mathcal P_g(k_*)<1.40\times10^{-9}`$ north and $<3.88\times10^{-9}$ south. This assumes independent Gaussian data and mocks with the same covariance, and the stated interpolation. The tighter table above owes its precision to using the density and motion together.

## 5. Which power laws survive which assumptions?

Set $`D_i=h(k_i/k_*)^n`$ for a nonnegative fitted amplitude $h$. Since $u=f\Delta$, $n$ is also the slope of dimensional density power. Equation (1) implies that dimensionless growing power scales as $k^{n-1}$. Constant dimensionless power corresponds to $n=1$. Constant dimensional potential power corresponds to $n=4$. The third trial, $n=-0.5825757$, is a specified red alternative.

The table compares three assumptions about the density tracer. Each cell gives **north / south** squared covariance distances for 24 numbers in each cap.

| Trial | One bias | Positive bias at each node | Arbitrary valid density–motion covariance |
|---|---:|---:|---:|
| $n=4$ | 3777.84 / 1477.58 | 71.97 / 42.26 | 33.86 / 17.06 |
| $n=1$ | 1653.87 / 699.69 | 38.87 / 25.94 | 16.83 / 11.60 |
| $n=-0.5825757$ | 156.90 / 98.61 | 20.80 / 19.19 | 11.80 / 11.29 |
| Slope selected by the one-bias fit, separately in each cap | 42.89 / 29.68 | 17.74 / 18.65 | 11.09 / 11.37 |

The last row fixes $n=-0.948$ in the north and $-1.043$ in the south, keeping full numerical precision in the calculation. The one-bias fit there has 21 residual dimensions. The unrestricted eight-node shape in §4 gives 17.83 and 18.05 on 15 residual dimensions. The fitted power-law slopes are therefore rough descriptions over this interval. The red trial with per-node deterministic bias uses 15 residual dimensions and needs biases ranging from 2.60 to 3.31 north and 2.35 to 3.32 south. The blue trial would require biases reaching about 57 and 62 in that fit. No process selecting these functions has been supplied.

The last column allows many more nuisance parameters and inequality constraints. Its lower distances show what the spectra can accommodate with that freedom. They give no evidence for a preferred stochastic model. For example, the red trial in the last column has fitted pivot velocity powers 8,703 and 5,658, well above the one-bias power estimates. For the same fixed red shape a fourth-moment-only upper reference gives $`\mathcal P_g(k_*)`$ below $4.88\times10^{-10}$ and $6.77\times10^{-10}$ respectively. This stronger version of the velocity-only limit uses all eight fourth-moment measurements and assumes the slope.

## 6. Checking that a poor fit is genuine

For the first column let $t=\beta/(1+\beta)$. The density auto-power, cross-power and velocity auto-power are a common positive normalization times $`(k_i/k_*)^n[(1-t)^2,t(1-t),t^2]`$. After profiling the normalization, the decrease in squared distance from zero signal is $\max(0,d(t))^2/z(t)$ with $d$ quadratic and $z$ quartic. The script checks the endpoints and the roots of $2d'z-dz'$. The highest-degree terms cancel. The slope search is numerical. For the second column nonlinear least squares starts at three velocity amplitudes. These fits are numerical examples.

For the last column there is a separate check on the minimum. Set $`s_i=(k_i/k_*)^{n/2}`$. Write the powers as $(a_i,c_i s_i,h s_i^2)$ where

$$
                   a_i,h\ge0,\qquad c_i^2\le a_i h.
$$

This is exactly the positive-semidefinite constraint. It allows scale-dependent cross-correlation of either sign. Let $Z$ map $v=(a,c,h)$ to the three predicted multipoles. A feasible vector gives an upper bound on the minimum squared distance to measured data $d$ in covariance $V$.

For a lower bound take a vector $u$ in measurement space with $Z^t u=(\alpha,\gamma,\eta)$ satisfying

$$
             \alpha_i>0,\qquad \eta\ge\sum_i\frac{\gamma_i^2}{4\alpha_i}.
$$

Then $u^t Z v\ge0$ for every feasible $v$. For $h>0$ this follows by inserting $a_i\ge c_i^2/h$ and completing squares. At $h=0$ all $c_i$ vanish. By Cauchy–Schwarz,

$$
          \min_v Q(v)\ \ge\ \frac{\min(0,u^td)^2}{u^t V u}.
$$

The script constructs such a vector from the numerical residual, adjusts its coefficients to satisfy the inequalities, and rechecks them. The upper and lower values differ by less than 0.001 in all eight cases. This is a floating-point check of the optimization, separate from the reliability of the galaxy model.

## 7. What an earlier mechanism would have to supply

With one bias, let a trial spectrum acquire an amplitude transfer $T(k)$ before the cold calculation. The endpoint requirement follows directly from the recovered powers,

$$
 \left|\frac{T(0.095)}{T(0.025)}\right|
 =\sqrt{\frac{D(0.095)}{D(0.025)}\left(\frac{0.025}{0.095}\right)^n}.
$$

| Input density slope before this transfer | North | South |
|---|---:|---:|
| 4 | 0.040 | 0.034 |
| 1 | 0.293 | 0.253 |
| −0.5825757 | 0.843 | 0.728 |

These are conditional point estimates of an amplitude ratio. The endpoint requirement uses the one-bias model. It can change if scale-dependent tracer selection, velocity bias, additional fields or nonlinear evolution matter. Radiation-era evolution and horizon entry are examples of ways that primordial and late power can differ, as discussed in [the Cambridge cosmology notes, §11.5](https://www.damtp.cam.ac.uk/user/ep551/cosmology_my_lecture_notes_2.pdf#page=140).

The [sensitivity runs](../../collection/Origin/power.txt) vary the fitting band, a constant residual noise of ±20% of the catalogue reference, the input interpolation, high-frequency continuation and the late geometric stretch. Ending the band at 0.08 changes the one-bias best slopes to −0.770 and −0.850, while ending at 0.12 gives −1.094 and −1.116. The maximum-rms requirement at $q=36$ stays above $3.18\times10^{-6}$ north and $2.10\times10^{-6}$ south across these variations. The bands reuse measurements. A physical account must supply both the earlier transfer and how the observed galaxies acquired their density and velocity responses.

## Reproduction

Run `python power.py` here with NumPy and SciPy. It loads the [Chapter 32 reader](../../collection/Selection/multipoles.py) and its [north](../../collection/Selection/multipoles_ngc.txt) and [south](../../collection/Selection/multipoles_sgc.txt) extracts offline. The source and survey acknowledgements are in [Multipoles §1](../Selection/Multipoles.md). The output uses D2 for dimensionless growing power and Q4, Q1 and Qred in the sensitivity section for distances at the three named slopes.
