[All studies](../../ORDER.md) · [Original source](../../collection/Departure/Test.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the galaxy motions can and cannot date

[Guide](README.md) · [Initial constraint](../Imprint/Seed.md) · [Evolution](../../collection/Departure/evolve.py) · [Input powers](../../collection/Departure/motion.txt) · [Survey sources](../Selection/Multipoles.md) · [Calculation](../../collection/Departure/test.py) · [Replay](../../collection/Departure/test.txt)

**All seven starting slices supply enough velocity power at the prescribed amplitude and slope if galaxy clustering can vary with scale.** At the latest start, $Y=10600$, there is a measurable cost. In the northern sample the galaxy fluctuation amplitude relative to matter has to rise by at least **43%** between a low-frequency and a high-frequency group. Even a generous constant residual noise allowance leaves a required rise above **37%**. An independent measurement of that scale dependence could rule out this start and its assumed initial spectrum.

At the same start, one constant galaxy bias gives a squared covariance distance of 805 in the north. A two-parameter smooth bias fitted in the north gives 19.2 there and 26.9 in the south with the same coefficients. None of those three calculations changes the initial spectrum. Inferring the starting epoch from the constant-bias failure alone would be misleading.

## 1. Inputs and comparison

Use the [seven evolved transfers](../../collection/Departure/motion.py) at $1+z=1.61$ with the common loading, vanishing initial velocities and initially isotropic radiation as specified in [the solver](../../collection/Departure/evolve.py). The radiation monopole has the initial compression. The initial dimensionless power for the unit seed response is supplied as

```math
 {\cal P}(k_{\rm phys})=\exp(3.044)\,10^{-10}
 \left(\frac{k_{\rm phys}}{0.05\,{\rm Mpc}^{-1}}\right)^{0.9649-1}.
```

This is an external amplitude and slope from the [calibrated control](../Imprint/Plasma.md), used here without optimizing either against the galaxies. The conversion $`k_{\rm phys}=k\,100.75851888/147.76460497`$ uses the control's fiducial scale and ruler. For responses $t_i,t_j$ the table contains $`2\pi^2 {\cal P}\,t_i t_j/k^3`$ in fiducial volume units. No additional volume factor is applied.

Take the [Beutler and McDonald](https://arxiv.org/abs/2106.06324) pre-reconstruction BOSS DR12 products for $`0.5<z<0.75`$. Use the same [offline extracts, window, wide-angle response and mock covariance](../Selection/Multipoles.md) as the control. Recover 25 nodes for each multipole, then keep eight from 0.025 to 0.095 in $`h\,{\rm Mpc}^{-1}`$. The test uses the linear interpolation and tail of that recovery. It scores 24 numbers in each Galactic cap. We require squared covariance distance $Q\le36$ in **each** cap as in [Stream](../Origin/Stream.md). This chosen tolerance has no calibrated significance. The two caps need no independence assumption for intersecting their acceptance sets.

For a tracer mode $g+\mu^2 u$, let $A,B,D$ be the tracer power, cross-power and velocity power. The true multipoles at one node are

$$
 (P_0,P_2,P_4)=
 (A+2B/3+D/5,\ 4B/3+4D/7,\ 8D/35).
$$

Write $M,F,D$ for evolved matter, matter–velocity and cold velocity powers. A coherent bias $b$ uses $A=b^2M,\ B=bF$. The flexible fit keeps $D$ and allows all $A\ge0,\ B^2\le AD$. Thus it tests what the velocity alone requires. It gives up the prediction of the tracer density. The baryon velocity substitution changes fixed flexible scores by less than 0.005 throughout the supplied grid.

## 2. Fixed primordial normalization

Entries show $Q$ north / south. The first and third columns of scores fit nuisance parameters separately in each cap. The middle column uses $b(k)=b_0+(b_{.1}-b_0)(k/0.10)^2$ with two nonnegative endpoint values estimated in the north alone and carried unchanged to the south.

| Starting $Y$ | Constant $b$ | Smooth $b(k)$ | Flexible covariance |
|---|---:|---:|---:|
| 10,600 | 804.79 / 253.23 | 19.17 / 26.91 | 15.50 / 16.89 |
| 21,200 | 163.49 / 49.33 | 25.11 / 26.46 | 13.37 / 12.35 |
| 42,400 | 59.06 / 25.49 | 35.20 / 28.84 | 13.20 / 11.65 |
| 84,800 | 47.64 / 25.33 | 38.78 / 29.75 | 13.15 / 11.57 |
| 169,600 | 46.11 / 25.66 | 39.60 / 29.95 | 13.14 / 11.55 |
| 339,200 | 45.85 / 25.74 | 39.75 / 29.99 | 13.14 / 11.55 |
| 1,000,000 | 45.80 / 25.75 | 39.78 / 30.00 | 13.14 / 11.55 |
| [CAMB case 1](../Imprint/Plasma.md) | 45.76 / 25.76 | 39.78 / 30.00 | 13.14 / 11.55 |

At $Y=10^6$ the maximum fractional difference from case 1 in the eight velocity powers is 0.113%. At $10600$ it is 64.18%. These are comparisons of two calculations with shared physical inputs. They cannot establish observational preference for the marker model.

The fitted smooth endpoints for $10600$ are 2.006 and 3.867. A second check uses stepwise reconstruction and gives 19.92 / 26.98 after fitting in the north. At $42400$ the northern smooth score changes from 35.20 to 36.14. Dropping the last two nodes reduces the constant-bias score at $10^6$ to 19.31 / 15.10 for the shorter vector. At $10600$ that shorter test still gives 217.03 / 76.14. The smooth law was explored after seeing the survey. Its transfer between caps is an internal consistency test.

**An exploratory shape from the constraint.** The absolute initial potential for a unit seed is $1-m$ with $m=2b_k^2/(2b_k^2+3J)$, $b_k=100.75851888 k$ and $J=3CY+4RY^2$ in the solver's notation. Try a tracer bias proportional to $1/(1-m)$ with just its normalization fitted in the north. At $21200$ the coefficient of $(k/.10)^2$ relative to the constant is 0.3313, close to the smooth fit's 0.315. The result is 25.38 / 27.75. But at $10600$ the same rule gives 45.25 / 47.88 and at $42400$ gives 36.88 / 26.45. No galaxy formation law here requires the inverse potential factor. The coincidence at one start is a hypothesis to test.

## 3. A necessary rise in tracer amplitude

Let $W$ whiten the recovered covariance and let $U$ be the whitened design for the freely varying $(A,B)$. Subtract the fixed velocity contribution from the whitened data to obtain $y$. Permit a residual $\nu z$, where $z$ is the whitened response to a constant monopole equal to the nominal shot subtraction over the full input range, and $|\nu|\le\eta$. This varies an additional residual around the catalogued subtraction. The covariance stays fixed.

Put $L=U^+$, the left pseudoinverse, and $`q_0=\min_{|\nu|\le\eta}\|(I-UL)(y-\nu z)\|^2`$. Denote squared tracer-to-matter rms ratios by $a_i=A_i/M_i$. For any real weights $w_i$ define $u^T=(w_i/M_i,0)^T L$ in row notation. Orthogonal projection and Cauchy–Schwarz give a bound valid even with unrestricted cross-powers,

```math
 w^T a \ge u^T y-\eta |u^T z|-\sqrt{36-q_0}\,\|u\| .
```

Pick $w=h-r^2 l$ with nonnegative, separately normalized weights $h,l$. A positive right side forces $\sqrt{h^T a/l^T a}>r$ for positive low-band power. This compares weighted mean **squared** ratios and does not assume a monotone bias. The frequencies increase from node 1 to 8.

| Region at $Y=10600$ | $l$ on nodes 1–3 | $h$ on nodes 7–8 | $r$, nominal | $r$, $\eta=0.20$ |
|---|---|---|---:|---:|
| North | 0.615, 0.340, 0.045 | 0.02, 0.98 | 1.4366 | 1.3749 |
| South | 0.12, 0.43, 0.45 | 0.13, 0.87 | 1.2344 | 1.1722 |

The weights were selected for a strong contrast. The replay checks positivity directly. The inequality holds for **every** point of the chosen covariance region, including stochastic tracers. It does not attach a discovery probability to selecting these weights.

Allowing $\eta=0.20$ also changes the separately fitted constant-bias results. At $10600$ the best scores remain 642.39 / 197.35. At $84800$ they fall to 35.48 / 25.02, and at $10^6$ to 35.32 / 25.67. The northern fit in these cases uses the full positive allowance. That allowance is a sensitivity choice.

## 4. Which common power multipliers are possible?

Now release the initial **power** by one common multiplier $\alpha\ge0$ with slope fixed. The rms multiplier is $\sqrt{\alpha}$. With flexible tracer covariance put the predicted velocity powers at $\alpha D_i$. The feasible range is an interval by convexity of the positive semidefinite cone and the covariance balls. Intersect the north and south intervals. Values below show approximate boundaries at the nominal shot treatment and the lower boundary when residual shot is allowed.

| $Y$ | Lower $\alpha$ | Upper $\alpha$ | Lower with $\eta=0.20$ |
|---|---:|---:|---:|
| 10,600 | 0.49185 | 14.84953 | 0.46649 |
| 21,200 | 0.32044 | 10.14183 | 0.30429 |
| 42,400 | 0.27721 | 8.76267 | 0.26339 |
| 84,800 | 0.26728 | 8.42696 | 0.25400 |
| 169,600 | 0.26524 | 8.35671 | 0.25207 |
| 339,200 | 0.26486 | 8.34390 | 0.25172 |
| 1,000,000 | 0.26480 | 8.34166 | 0.25166 |
| CAMB case 1 | 0.26475 | 8.34102 | 0.25161 |

The extremely broad upper ranges allow arbitrary tracer covariance, including negative cross-power. Large extrapolations need separate checks of linearity. These ranges describe this angular model only.

**Verification.** Let $d$ be whitened data before subtracting velocity and $G$ the whitened design for velocity power. For a witness $v$ write $U^Tv=(p_i,t_i)$ with all $p_i>0$. Completing the covariance square and minimizing over the allowed tracer pairs as in [Plasma §3](../Imprint/Plasma.md) gives a lower bound valid for every $\alpha$,

```math
 Q(\alpha)\ge -2v^Td-\|v\|^2-2\eta|v^Tz|
  +\alpha\left(2v^TGD-\sum_i D_i t_i^2/(2p_i)\right).
```

At each boundary the code finds a feasible point for both caps and a line from one cap excluding the exterior half-line. The enclosing numerical gaps are below $0.00001$ in the archived run. At $\alpha=1$ the analogous upper and lower flexible scores differ by under 0.001. These are floating-point checks on the supplied tables.

**Could amplitude alone repair constant bias?** In each cap at nominal shot, write the whitened prediction as $\alpha v(b)$, quadratic in $b$. At fixed $b$ minimize with $`\alpha=\max(0,d^Tv)/\|v\|^2`$. Optimize over $b\ge0$ by testing the boundaries and the real stationary roots of $2p'r-pr'=0$ for $p=d^Tv$, $`r=\|v\|^2`$. Even allowing separate powers, the northern minima at $10600,21200,42400$ are 804.22, 157.94 and 44.46. For every sampled $Y\ge84800$, a common trial $\alpha=0.60$ gives both scores below 30 with separate constant biases. This last test changes the prescribed primordial power.

Run `python test.py` with NumPy and SciPy from the chapter directory. It uses the archived [motion table](../../collection/Departure/motion.txt), [case 1](../../collection/Imprint/plasma.txt) and adjacent Origin and Selection files. The comparison inherits the local linear angular model, isotropic distance conversion, cold-tracer velocity assumption, survey recovery and fixed mock covariance. It does not model nonlinear velocities, detailed galaxy selection, uncertainty in the transfer calculation or a joint microwave and galaxy likelihood.
