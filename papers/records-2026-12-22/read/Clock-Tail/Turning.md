[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Tail/Turning.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Ask only which clock is ahead

[Guide](README.md) · [Curvature argument](Curvature.md) · [Enclosure](../../collection/Clock-Tail/light_e.py) · [Interval arithmetic](../../collection/Clock-Tail/envelope.py) · [Enclosed results](../../collection/Clock-Tail/light_e.txt) · [Independent estimates](../../collection/Clock-Tail/drift.txt)

**Prediction for two specified classical designs.** Give the second clock initial slope $\sqrt2$, and divide its displayed value by that slope. At an active clock reading between 6.5 and 7.5, ask whether the active clock is ahead of the corrected second clock. In the weak-expansion, weak-signal regime specified below the answer is **yes for the lighter design, no for the heavier design**. The sign does not require the unknown signal amplitude in the decision rule. Resolving the tiny difference is essential.

## 1. Why a reversal is possible

Use the same unit ball, positive square and two windows as in [Curvature](Curvature.md). The first clock drives the apparatus. The other is passive. Write $s$ for the active clock reading at inspection, $Y(s)=\langle T-S/\sqrt2\rangle_s$ for the local difference at fixed rod labels, and

```math
 E_0=E(3/2),\qquad I=\int_0^{3/2} E(t)\,dt .
```

These two constants refer to the driven unit plateau with labels frozen at their flat motion. $E(t)$ includes positive square interaction energy while the switches are active. Replacing it by the free radiated energy during the windows would give the wrong answers.

Setting the two temporal gradient energies equal in sum to the three rod gradient energies cancels the order $H^2$ coefficient. The first surviving homogeneous curvature term gives
$$
 \boxed{\quad \frac{8\pi Y(s)}{H^3 x^2}
 =I-(s+3/2)E_0+O(H+x^2/H) .\quad} \tag{1}
$$
This follows from [Curvature, sections 2–5](Curvature.md) with $3$ replaced by $s$ in the **clock** readout only. The probe design time stays 3. The insertion weights are $s+t$ and integration by parts uses $\int J_0(t,y)dy=-E'(t)$. The leading term is the same at every point in the central receiver. Averaging or using a point is allowed. The initial design weight in the backwards switch may be either the original smooth radial bump or a unit atom at the centre.

For the longer horizon use a plateau of radius 20 before tapering for the Einstein evolution. This leaves room through time 11 with the same strict causal margins. No switch event changes its flat response. The compact-slab estimates and the differentiated version hold uniformly for $3\le s\le11$ by smooth dependence with spare derivatives. In particular the derivative of the first-insertion term is $-E_0$. Higher insertions and their first time derivatives are bounded by $O(H^4)$ before dividing by $H^3$, either by differentiating the interior expansion or commuting a derivative onto the smooth sources and coefficient. The comparison against the perturbed metric obeys the differentiated estimate (4) of Curvature. The result is uniform along $H\downarrow0$, $x\ne0$, $x^2/H\to0$. Small expansion at fixed nonzero loading is **not** the same limit.

## 2. The two clocks disagree in opposite directions

The following outward bounds enclose the continuum quantities by the calculation in sections 3 and 4. A [second implementation using integer arithmetic](Exact.md) certifies these intervals on a finer grid. Three other estimates check individual sides independently in [LightI](LightI.md), [HeavyI](HeavyI.md) and [HeavyE](HeavyE.md).

| Mass of probes | Final energy $E_0$ | Integrated energy $I$ | Limiting zero $s_0=I/E_0-1.5$ |
|---|---|---|---|
| $1/2$ | 0.00648 to 0.00758 | 0.0696 to 0.0792 | 7.6 to 10.8 |
| $2/3$ | 0.00263 to 0.00282 | 0.0175 to 0.0195 | 4.7 to 6.0 |

On the **whole** inspection interval the lighter limiting coefficient exceeds $0.0696-9(0.00758)=0.00138$ and the heavier one is below $0.0195-8(0.00263)=-0.00154$. Hence for sufficiently small parameters as above the actual normalized differences have opposite signs with absolute margins above $0.001$. The limiting slopes are strictly negative. By the uniform differentiated estimate, for small parameters there is a unique zero in each indicated interval within the slab $[3,11]$. No numerical lower limit for the admissible expansion or upper tolerance on $x^2/H$ is supplied.

## 3. Enclose the source before evolving it

We detail the [calculation](../../collection/Clock-Tail/light_e.py) since an estimate from a refined simulation alone would not establish opposite signs. The switch input profiles are the smooth densities of [Bound](../Autonomous-Reader/Bound.md). Use [Price, section 3](../Autonomous-Reader/Price.md) for the flat fixed point, its positive principal component and the two species. In each active window denote its principal index by $i$. Use $G=0.135$ or $0.095$ for the maximum switch sum norm, respectively. In the following all signal and probe variables are divided by the signal amplitude.

Split each window into 512 time panels, with finer ramps, and the radial interval into 420 shells, finer through the transition. On each box the monotone ramps give lower and upper values $f_-,f_+$ for the active normalized target, using lower and upper volume sums for the spatial normalization. Use $m$ for probe mass, $\beta=m^{-2}$. For the flat advanced tail $v$, set
$$
 p(z)=1-z/8+z^2/192-z^3/9216,\qquad z=m^2[(3-t)^2-r^2].
$$
Before averaging over the radial output weight the argument is $z+\Delta$, with $\Delta=m^2(2y\cdot y'-|y'|^2)$, $r=|y|$. Thus $-m^2/16\le\mathbb E\Delta\le0$ and $|\Delta|\le0.5625m^2$. The function $2J_1(\sqrt z)/\sqrt z$ is decreasing, convex and has first and second derivative magnitudes bounded by $1/8,1/96$ on the full argument interval by its alternating series. Jensen and Taylor give
$$
 v_-=27m^2p(z_{\max}),\quad
 v_+=27m^2\left[p(z_{\min})+\frac{z_{\min}^4}{737280}
            +\frac{m^2}{128}+\frac{(0.5625m^2)^2}{192}\right].
$$
Here the extrema are for $z$ itself on the box. The truncated upper polynomial is decreasing on this range.

Set $K=0.134+\beta U_i$ with $U_i=0.5475,0.09125$ as in Price and $`g_* = f_+/(v_--GK)`$. The norm of the advanced correction $E_g g$ in the switch equation is at most $`e=0.134Gg_*`$. Let $d$ be the greatest time remaining in the current window on this box, $u_s=0.625d^2/2$. The self target's massless advanced weight is at most $u_s$. In the early window an upper bound for the other target's weight is
$$
 u_f=\min(0.3125,\ 0.625(0.625-t_{\min}/2)) .
$$
For the first entry use that a sphere of delay $d'$ sees a fraction of the unit ball support with $d'$ times that fraction at most one. This follows directly for $d'\le1$, and by the angular cap bound $1/(d')^2$ for larger radii. The second entry integrates the delay. The switch equation $v g=f+\beta|g|^2u-E_g g$ gives

```math
 \max(0,(f_--e)/v_+)\le g_i\le(f_++e+\beta u_s g_*^2)/v_- ,
 \qquad -e/v_-\le g_{j\ne i}\le(e+\beta u_f g_*^2)/v_- .
```

The other component is exactly zero in the second window.

Let $b$ be the largest time elapsed in the current window and $D=0$ in the early window, $D=t_{\max}/2-1/8$ in the later one. With $Z=b^2/2+D$, put
$$
 U=[1-Z(\beta+1.23Z)G^2]^{-1},\quad
 2-U\le\Psi\le1+ZG(1.23ZGU).
$$
These are the retarded estimates in Price. Let $p$ be the maximum upper bound for the early spill into species two. Bounds on $\chi_i$ are
$$
 -U(m^2b^4G/24+1.23Dp)\le\chi_i
 \le1.23U(b^2G/2+Dp).
$$
For the lower estimate the direct wave from its own window is nonnegative. The negative massive interior kernel has magnitude at most $m^2/(8\pi)$, whose integral over backward cones through duration $b$ is $m^2 b^4/24$. In the first window $|\chi_2|\le1.23Ub^2p/2$. The inactive first coupling in the late window removes $\chi_1$ from the products of interest there.

These bounds give boxes for the three forces $g_1\Psi,g_2\Psi,g\cdot\chi-\beta|g|^2\Psi$. The interaction correction to the free energy is $\beta|g\Psi|^2/2-g\Psi\cdot\chi$. Integrate its endpoint bounds with the shell volumes and panel durations. The remainder of the calculation treats each forced free field separately.

## 4. Keep every uncomputed mode in the error budget

Through time 1.5 radial disturbance support lies strictly inside radius 3. Impose zero Dirichlet conditions on the disturbances at 3. In radial measure $4\pi r^2dr$ the normalized mode is $\sin(kr)/(r\sqrt{6\pi})$ with $k=n\pi/3$. The coefficient of a box-constant force $z$ is obtained by integrating $`\sqrt{8\pi/3}\,r\sin(kr)z`$ exactly. At time $t$, with $\omega=\sqrt{k^2+m^2}$ or $k$ for the signal, the free field energy is half the squared sequence norm of

```math
 Z_k(t)=\int_0^t e^{i\omega u}F_k(u)\,du .
```

This is the sine and cosine solution with zero initial data for each disturbance.

Choose $z$ as the midpoint template for each force box and $\epsilon$ its covering radius about the stored midpoint. The norm error through an endpoint is at most $`e_*=\sum\Delta t\,\|\epsilon\|_2`$. Let $`p_*`$ be the norm of the first 52 integrated template modes at that endpoint. On a time panel the phase integral is $2e^{i\omega t_{\rm mid}}\sin(\omega\Delta t/2)/\omega$. The omitted integrated modes have norm at most

```math
 h_*=\sum\Delta t\sqrt{\|z\|_2^2-\sum_{n=1}^{52}|z_n|^2}.
```

This is Parseval followed by the triangle inequality. The actual norm lies between $`(p_*-e_*)_+`$ and $`\sqrt{p_*^2+h_*^2}+e_*`$. For a whole panel use its right endpoint and allow $`p_*`$ to change by at most $`\Delta t\,\|z\|_2`$ in either direction. The error and tail bounds already cover every prefix. The free energy is constant in the gap. Square, halve and integrate to get $I$ after adding the interaction correction.

**Numerical assumptions.** [The interval helper](../../collection/Clock-Tail/envelope.py) brackets real arithmetic by directed neighbours for elementary binary64 operations including square root. It assumes IEEE round to nearest, ordinary fully double precision dot products and sums. For inner dimensions at most 2048 the product and addition error factor $4096u/(1-4096u)$ with $u=2^{-53}$ is below $10^{-11}$. Matrix products use the lower endpoints as centres, twice the elementary product error from the interval widths and $10^{-11}$ times the absolute product sum for rounding. Cumulative sums use the same factor. Tiny underflows in these sums have a separate absolute allowance. Each trigonometric argument is reduced to within 0.8 of an integer multiple of $\pi/2$, with $\pi$ bracketed. Taylor through orders 20 and 21 has remainder below $10^{-22}$. For the logistic step use the negative exponential of the absolute exponent, clipped at 48, evaluated after division by 64 by Taylor through order 22 and repeated squaring. The clipped step error is below $10^{-18}$. These are computational enclosures under arithmetic assumptions. The replay does not formally verify the implementation.

## 5. A finer numerical prediction

[The radial solver](../../collection/Clock-Tail/drift.py) instead evolves the flat frozen fields and computes the moment twice. One path integrates the energy history, the other integrates the signed clock source against $3+t$. At the finest of five tested resolutions the estimates of the moment differ by less than $10^{-8}$ for each instrument. [The log](../../collection/Clock-Tail/drift.txt) gives estimates of $s_0$ near **9.10526** for the light design and **5.31785** for the heavier one. Those decimals are numerical predictions for the limiting coefficient. Only the wider intervals above enter the sign proof.

If the passive initial slope squared is $p$ close to two, the first two terms of the normalized trace at time 3 are
$$
 \frac{8\pi Y(3)}{H^2x^2}=
 \frac{p-2}{4+p} E_0+\frac{3p}{4+p}H (I-4.5E_0)
 + O(|p-2|(H+x^2))+O(H^2+x^2).
$$
Here use $Y=T-S/\sqrt p$. Thus in the same limiting regime the local zero in the slope setting moves to $p=2-6H(s_0-3)+o(H)$. The derivative at the limiting root is $E_0/6>0$, so the local branch follows by smooth dependence. The change in $H$ with $p$ at fixed gravitational coupling matters only at second order near this root. A sign test needs no amplitude calibration in its threshold, but an initial clock offset or mistuned slope can overwhelm the signal.
