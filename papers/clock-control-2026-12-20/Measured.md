# What a satellite can tell us about two routes

[Four directions](FourWays.md) · [Timed accelerations](Inertial.md) · [Calculation and numerical inputs](Measured.py) · [Results](Measured.txt)

**A satellite has tested one consequence of a common gravitational response.** To learn how two materials would compare in a phase experiment, we need a further physical link between falling and accumulating phase. We can state that link, give the number it must respect and exhibit two ways the inference can fail.

## 1. What was recorded

MICROSCOPE compared the electrostatic forces needed to hold nested test masses in place on a satellite. The science pair used a titanium alloy and a platinum alloy. The reference pair used the same platinum alloy twice. The experiment inferred a difference in their accelerations toward Earth. For nonzero mean acceleration the dimensionless comparison is

$$
 \eta(A,B)=\frac{2(a_A-a_B)}{a_A+a_B}.
$$

The [mission's final result](https://doi.org/10.1103/PhysRevLett.129.121102) for Ti minus Pt is $(-1.5\pm2.3\ {\rm stat}\pm1.5\ {\rm syst})\times10^{-15}$. This is consistent with zero. As a scale for comparison, going two quoted statistical errors plus one quoted systematic allowance either way gives $[-7.6,4.6]\times10^{-15}$. This arithmetic range carries no assigned coverage probability. The experiment did not compare interference phases or vary the four directions.

**A check from the published segment fits.** We used the ADAM estimates $x_i$ of the in-phase coefficient $\delta_x$, the associated statistical errors $s_i$ and total systematic budgets $b_i$. The analysis identifies $\delta_x$ with $\eta$ to the relevant accuracy. With $w_i=1/s_i^2$ and $W=\sum_i w_i$, compute $\sum_i w_i x_i/W$, $1/\sqrt W$ and $\sum_i w_i b_i/W$. This last quantity allows systematic effects to add in the same direction. See [Touboul et al., equations 15–17](https://arxiv.org/pdf/2209.15488#page=30). The statistical calculation assumes sufficiently independent segments. We retain both 438 and 748 as printed, despite their equal rounded ADAM values and statistical errors.

| Pair | Segments | Weighted estimate | Statistical | Systematic | Range of estimates when dropping a whole session |
|---|---:|---:|---:|---:|---:|
| Ti/Pt | 19 | −1.789 | 2.202 | 1.450 | −2.808 to −0.437 |
| Pt/Pt | 13 | −0.553 | 1.015 | 2.219 | −4.413 to 1.624 |

All entries after the counts are in units of $10^{-15}$. The [calculation](Measured.py) groups split segments from the same session before deleting them together. Across the 18 Ti/Pt deletions, the largest absolute estimate divided by its remaining statistical error is 1.197. For the nine Pt/Pt deletions it is 3.612. Omitting session 380 removes both of its positive segments. This is a diagnostic of sensitivity to the retained observations. The deletions overlap and the ratios omit systematics. They cannot be treated as independent discoveries.

**An unresolved detail in the reference check.** The Ti/Pt weighted estimate and statistical error reproduce the paper's rounded $-1.8\pm2.2$. For Pt/Pt the paper gives $-0.4\pm1.1$ in this secondary calculation. Increasing or decreasing every printed ADAM statistical error by half its last decimal unit gives a range of 0.99707 to 1.03226 for the combined Pt/Pt statistical error. Monotonicity of $1/\sqrt W$ bounds every independent nearest-tenth rounding in between. The lower threshold for rounding to 1.1 is 1.05. We cannot reproduce that width from those columns and equation 16 alone. The reason is unknown. The mission's principal estimates come from a different, joint Fourier analysis. This check uses its published segment summaries only and leaves the joint results untouched.

**Source and reuse.** Numerical inputs are selected and rearranged from Tables 6, 7, 10 and 11 of P. Touboul et al., [Result of the MICROSCOPE weak equivalence principle test](https://doi.org/10.1088/1361-6382/ac84be), *Classical and Quantum Gravity* 39, 204009 (2022), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). We checked the 32 rows against the [journal PDF](https://inspirehep.net/files/e904f81415f3305951512d0f0954c16c). The deletion analysis and model comparisons below are our own. Run `python -B Measured.py` offline with the standard library to regenerate the output. To check the numerical transcription too, supply the linked PDF as `python -B Measured.py journal.pdf` with `pdftotext` available. This optional check verifies the file digest and expects its original table layout.

## 2. A specific link that can fail

**[P] In the following perturbative model the material contrast in a matched four-route phase response equals the material contrast in acceleration.** Supply an unloaded relativistic calibration, in units with light speed and reduced Planck constant one. On a line, matter of composition $j$ has action

```math
 S_j=-m\int\sqrt{(1+2\epsilon c_j U(z))\,dt^2-dz^2}.
```

Here $m$ is its unloaded rest mass. The positive constant $c_j$ multiplies the same weak potential at every position, for every speed, in the free motion and the phase. The small parameter $\epsilon$ scales the load. The comparison concerns derivatives at zero load.

At matched position and coordinate velocity $v$, the acceleration derivative is $a_j=-c_j U'(1-2v^2)$. Indeed the first variations of the connection coefficients with upper index $z$ and lower indices $tt$, and upper index $t$ and lower indices $tz$ or $zt$, are all $c_j U'$. The last two terms enter through use of coordinate time. Thus the acceleration comparison, when defined, is $2(c_A-c_B)/(c_A+c_B)$.

Now use a straight unloaded leg $`(dt,dz)=u\,ds`$ with $u=(u^0,u^1)$ its energy and momentum and $m^2=(u^0)^2-(u^1)^2>0$. Differentiating the action gives a phase rate $-c_j U(z)(u^0)^2$ per $s$. Assume the entire [network](FourWays.md) can be prepared separately in each material with matched labels, conserved momentum, stationary paths, identical exterior data and vanishing differential contributions from all controls and vertices. A stationary action has no extra derivative from a first-order path shift. The four-route phase derivative $\Phi_j$ is consequently proportional to $c_j$. For example take $U=U_0+gz+Kz^2/2$. Direct integration gives

$$
 \Phi_j=\frac{c_j Kd^3}{6}(p^0q^1-p^1q^0)^2,
 \qquad
 \frac{2(\Phi_A-\Phi_B)}{\Phi_A+\Phi_B}
  =\frac{2(a_A-a_B)}{a_A+a_B}.
$$

Both denominators must be nonzero. The first formula uses diagonals minus sides. Constant and linear potential terms cancel. The equality of the two ratios holds for any common potential giving nonzero responses, since both comparisons factor out the same material coefficients. The exact arithmetic check evaluates 882 leg sums including degenerate and zero-curvature cases.

**[H] Applying this to a physical apparatus.** Suppose the same two constants determine the mission's fitted Earth-directed accelerations and the response of *every* leg in two corresponding material preparations. This includes the energy stored at the conversions. Assume all remaining material-dependent effects, including corrections to the weak-field approximation, are below independently justified error budgets. Under these assumptions the satellite interval above transfers to the phase contrast. A measurement inconsistent with the transferred range after including both error budgets would challenge the joint assumptions. Near a zero denominator, compare $a_B\Phi_A-a_A\Phi_B$ directly. No such paired phase data or implementation with those alloys is provided here. The satellite result alone cannot bound a universal change of $c_j$, supply a material-independent phase calibration or establish either test in [the motion paper](Inertial.md).

## 3. What can escape

* **An unsampled velocity.** In a fixed calibration take an extra phase rate $\lambda (u^0)^2 v^4 b(v)$ where $v=u^1/u^0$. Choose a smooth cutoff zero on a neighbourhood of the sampled velocities and one on the higher speeds of interest. The term and all its derivatives vanish in the sampled band, even if it enters the motion. In a constructed example take $b=0$ for $|v|\le1/100$ and $b=1$ for $|v|\ge1/50$. For $x=(1,-s)$, $y=(1,s)$ with $1/11\le s\le1/8$, the frozen four-direction phase difference per unit size is $-8\lambda s^4/9$. This is a statement about the phase assignment given access to these comparisons. Whether the modified action allows the necessary reactions requires a separate test. The example uses illustrative speed bands, with no fit to the satellite orbit.
* **A supported reference.** A cubic signal can appear in a uniform gravitational field. Take a wave packet launched upward at $gT$ against downward acceleration $g$ and a reference held at $z=0$. In the ideal limit with instantaneous launch and catch and no residual control phase, the ballistic path is $z(t)=gt(2T-t)/2$. Integrating $m(\dot z^2/2-gz)$ from 0 to $2T$ gives $-mg^2T^3/3$. Halving $T$ leaves one eighth despite $K=0$. [Dobkowski et al., Science Advances, equations 2–5](https://doi.org/10.1126/sciadv.aec8045) report a rubidium experiment with a magnetic support and finite pulses. The ideal calculation here omits their finite-pulse corrections. The launch speed changes with $T$, and the reference is supported. Neither feature belongs to the fixed-label neutral curvature comparison.

A useful experimental distinction follows. In the balanced neutral model a spatially uniform change in acceleration contributes zero for every size. The supported example depends on that acceleration even when the tidal field vanishes. A size sweep alone does not distinguish them. Varying the uniform field while tracking the tidal component, the launch momenta and the support response tests which comparison was actually realized.
