# A finite room, three transverse waves and an unknown gain

**R601 · Deterministic decision bounds for the projected reader**

[Long-wave prediction](../Draft-R600/Ratio.md) · [Sampling](../R600-reader/README.md) · [Finite propagation](finite.txt) · [Checks](decision.py) · [Results](decision.txt)

For the proposed transverse drive, the first accessible wavelength in a room of side 512 already gives a misleading estimate of the long-wave ratio. There are two ways to deal with this. Use **two waves** and compare their pattern to a finite propagation table, or use **three waves** to remove the two leading finite-wavelength terms. Both can tolerate an arbitrary common complex gain *within each wave*. The second procedure does not require the finite propagation table to set the classifier.

These are conditional tests. The table is a numerical calculation. Its assumed error radius, the analytic remainder bounds below and the instrument tolerances are specifications to verify independently. None is an experimental uncertainty inferred from data.

## 1. A contrast with no amplification of bounded row error

Isolate one transverse Fourier mode, with two real drives supplying complex data. Take the known twist origin and incidence along the first transverse axis. Use the 500 axial samples per twist and the reception rule of [R600](../R600-reader/README.md). For an arbitrary signal in the filtered band the complex row values obey $\sum_j(-1)^j y_j=0$. Let $P$ be the central coefficient, $C$ the cosine coefficient, meaning the average of the two sidebands after division by their extra transfer

```math
 W=(1-4/500)\,\mathrm{sinc}(\pi/250).
```

The shared transverse transfer can be included in the gain. For these drives the two sidebands agree after phase alignment. Equal sidebands are unnecessary for reconstructing their average.

**Exactly 496 rows suffice** for the pair $(P,C)$. Omit $1,249,251,499$. Subtract suitable multiples of the alternating sum to get
$$
 P=\sum_j a_j y_j,\quad C=\sum_j v_j y_j,\qquad
 a_j=\frac{1+(-1)^j}{500},\quad
 v_j=\frac{\cos(4\pi j/500)+(-1)^j\cos(4\pi/500)}{500 W}.
$$
Both weights vanish at all four missing positions. For every real $0\le q\le W$ the weights $a_j-qv_j$ are nonnegative and sum to one. On odd rows the cosine is at most $\cos(4\pi/500)$. On even rows the numerator of $500Wv_j$ is at most two. Therefore a complex perturbation bounded by $e$ at each row changes $P-qC$ by **at most $e$**, attained by constant row error. Even observing all 500 rows cannot remove that error.

Suppose the true ratio is real $q=P/C\in[0,W]$. Write hats for measurements. For $\widehat C\ne0$,
$$
 |\widehat P/\widehat C-q|\le e/|\widehat C|.
$$
This disk intersected with the allowed real interval is exact in the arbitrary nuisance class. Given a candidate inside it, subtract the constant $\widehat P-q\widehat C$ from all observed rows and complete the alternating sum. The corrected coefficients obey the candidate ratio. One can also impose zero sine at completion, since changing the two missing rows at $1,249$ by opposite amounts varies their sine contribution while preserving both coefficients. In practice the true ratio range must come from the model or a separately justified bound. An uncalibrated phase offset mixing cosine and sine must be addressed before using this version.

### Other masks and the phase ambiguity

For fixed masks with unrestricted nuisance harmonics each missing row contributes the alternating-adjusted vector
$$
 b_j=((-1)^j,\ (-1)^j\cos(4\pi j/500),\ (-1)^j\sin(4\pi j/500)).
$$
Differences of such vectors are hidden variations of the central, cosine and sine coefficients, up to constant normalizations. The two last coordinates repeat every 125 rows and the full vector every 250. Hence to recover both $P$ and $C$ all missing rows must have the same parity and cosine. There are at most four. Even requiring the sine to vanish does not allow five omissions. Five missing rows contain three distinct vectors. No three are collinear, by intersecting a line with the two parity planes and the circles inside them. Their difference span therefore contains a nonzero variation with zero sine. This precludes universal recovery of the ratio as well, since a generic pair changes slope when moved in that direction.

For unknown axial origin, let the true triple be $g(p,S,\bar S)$ with $p>0$, $S\ne0$ and arbitrary complex $g\ne0$ per tone. An origin change rotates $S$. Its absolute physical phase needs an origin, but relative phases between tones with a common origin are observable.

* **Phase modulo a half-turn.** The quotient of the sidebands gives $S/\bar S$. Exactly 496 rows suffice, omitting $0,125,250,375$ so both adjusted side weights agree on that set. A fifth omission gives a nonzero hidden side change. A real hidden variation alters the angle of a generic $S$, even holding $g$ fixed.
* **Oriented phase modulo a full turn.** The center is needed to fix the remaining sign. The 498-row construction of R600 recovers all three. With at least three omissions there is a nonzero hidden variation. Any side change has the preceding obstruction. A pure central change permits two indistinguishable triples with opposite oriented phase by replacing $(g,S)$ with $(-g,-S)$, keeping $p$ fixed and absorbing the central change in the missing rows. An independent reference tone can be left untouched. Thus 498 is necessary for universal oriented phase recovery.

These mask minima concern arbitrary amplitudes with independent nuisance signals. They are not lower bounds on the number of samples needed to distinguish six already known waveforms with restricted nuisance.

## 2. Two waves can remove static relative calibration as well

Use [the finite calculations](finite.txt) at $L=512$, transverse frequencies $r_m=2\pi m/L$ with $m=1,3,5$. Allow the central and side coefficient in each entry to range independently by $\pm t$ before taking their ratio. For each label form the quotient intervals $I_{jm}=[l_{jm},u_{jm}]$ by dividing positive endpoints outward. Let the actual ratio be $c z_{jm}$ for $z_{jm}\in I_{jm}$, where $1/2\le c\le2$ is an unknown fixed relative transfer between the center and side. Arbitrarily different common complex gains are allowed at the different tones. All possible calibrated ratios in this example are between 0 and $W$.

A deterministic decision uses the disk of section 1 for each tone. Divide the positive candidate interval by $I_{jm}$ and intersect all resulting intervals for $c$ with $[1/2,2]$. Retain exactly the labels with nonempty intersection. Zero survivors means a failed model or calibration check. Multiple survivors are ambiguous. [The example functions](decision.py) use floating arithmetic for this step. Allow explicit rounding tolerance when working near boundaries.

For the following sharp threshold bound the row error by $\eta|\widehat P_m|$ per tone. This is a testable requirement on a separately bounded error and the observed central amplitude. For two labels $j,k$ put
$$
 U=\max_m l_{km}/u_{jm},\qquad V=\min_m u_{km}/l_{jm},
 \qquad D=\frac{1+\eta}{1-\eta}.
$$
A common measurement requires the ratio of their two static transfers to lie in $[U/D,VD]$ by the triangle inequality, also for complex measured ratios. Thus $U/V>D^2$ separates. Conversely if the interval intersects $[1/4,4]$, select the transfers at an allowed ratio. At each tone choose a common positive measured ratio from the two inflated intervals $[c l/(1+\eta),c u/(1-\eta)]$. Match the side amplitudes by the unknown gains and use a constant row perturbation for each required central shift. This gives identical data, including all nuisance harmonics if desired. The transfer range is checked for the closest pair.

| Radius $t$ on each tabulated coefficient | Tones 1 and 3 | Tones 3 and 5 | Tones 1 and 5 | All three |
|---|---:|---:|---:|---:|
| 0 | 573–574 | 121–122 | 695–696 | 695–696 |
| $10^{-11}$ | 572–573 | 121–122 | 694–695 | 694–695 |
| $10^{-9}$ | 529–530 | 108–109 | 656–657 | 656–657 |

Entries bracket the worst-case threshold in parts per million of measured central amplitude. The lower endpoint guarantees separation. The upper admits a collision. The closest labels are $-1/2,-1/3$. The middle tone adds a useful consistency check even when it does not improve the threshold. One tone cannot resolve this unknown static transfer over the stated range. Arbitrary tone-dependent relative transfers would also destroy the two-tone conclusion.

## 3. Removing finite bias without fitting the six waveforms

Let $x=(r/(\pi/4))^2=(8m/L)^2$. The response is even along a transverse axis in this preparation by the twofold rotation about the twist axis. Local analyticity in the signed incidence parameter gives a series in $x$ near zero. The following **numerical envelope is an extra assumption** about the post-calibration central-to-side ratio:
$$
 q(x)=q_0+\sum_{j=1}^{d-1}b_j x^j+x^d h(x),\qquad |h(x)|\le M\quad (|x|<1).
$$
Here $h$ is analytic on the complex disk and real on its real diameter. Lower coefficients are unrestricted. The denominator must remain regular for this assumption to be valid. The selected node values are required to lie in $[0,W]$. We impose no amplitude constraints away from those nodes. The model for the constant $q_0$ uses R600's *inverse* ratio. If $p=-A_\beta/2$ and $s=B_\beta/2$, independently enlarge their positive intervals by relative calibration fractions $\pm\kappa$ before taking $p/s$. In this experiment the relative transfer is bounded more tightly than in section 2.

For $d$ distinct nodes $`0<x_i<1`$ let
$$
 w_i=\prod_{j\ne i}\frac{x_j}{x_j-x_i},\qquad H=\sum_i|w_i|,\qquad B=\prod_i x_i.
$$
If $\prod_i(1+x_i)\le2$ and the row error at each tone is at most $\epsilon|\widehat C_i|$, the extrapolator $Y=\sum_i w_i\widehat P_i/\widehat C_i$ satisfies
$$
 |Y-q_0|\le MB+\epsilon H .
$$
The gain can differ arbitrarily across the tones. As in section 2, accept a label only if its interval is uniquely within the allowed radius. The script also prints the five mid-gap cuts for orientation.

**Proof of the sharp analytic factor.** Interpolation removes powers 1 through $d-1$. For $k\ge0$ the weighted sum of $x_i^{d+k}$ equals $(-1)^{d-1}B h_k$, where $h_k$ is the coefficient of $z^k$ in $\prod_i(1-x_i z)^{-1}$. This follows by partial fractions at $1/x_i$. Write $D(z)=\prod_i(1-x_i z)$. On the unit circle
$$
 2\Re(1/D)-1=\frac{1-|1-D|^2}{|D|^2}\ge0
$$
because $|1-D|\le\prod_i(1+x_i)-1$. This function has mean one and Fourier coefficients $h_{|k|}$. Integrating $h(\rho e^{i\theta})$ against this probability density with normalized angular measure, then letting $\rho\uparrow1$, bounds the weighted tail by $M$ before the factor $B$. The coefficients $h_k$ are summable. A constant tail attains the bound. The row-noise estimate follows from section 1.

**Why a more elaborate decoder cannot beat this bound in the stated class.** Suppose the closest endpoints are $c-\Delta,c+\Delta$. At $MB+\epsilon H=\Delta$ give the two alternatives the true node values $`c\pm\epsilon\,\mathrm{sign}(w_i)`$ and constant tails $\pm(-1)^{d-1}M$. Interpolate the residual values by polynomials of degree at most $d-1$. Their constants are precisely the two endpoints. The node values are positive and below $W$ here. Equal measured ratios $c$ are attained by constant row shifts, and gains can match the sides. Larger budgets include the collision by scaling both perturbations. This lower argument only uses constant tails. It also rules out designs with $MB\ge\Delta$ even when the product condition is unavailable. With fewer than $d$ nodes an unrestricted lower polynomial alone can force identical measurements. Without *any* analytic bound one can add a multiple of $\prod_i(x-x_i)$ to change the intercept without changing the measurements.

### A finite design and a numerical check

Specify $d=3$, $M=500$, $\kappa=.0005$. The smallest half-gap is about $6.20612\cdot10^{-6}$. The [enumeration](decision.txt) tests all 39711 triples of positive harmonics $`m<L/8`$ at $L=512$. Constant-tail collisions rule out all but 22. The product condition holds for every survivor. The optimal triple is **1, 3, 5** with

```math
 w=(150,-25,3)/128,\quad H=89/64,\quad B=225/68719476736,
 \qquad \epsilon_*=(\Delta-500B)/H\simeq3.28559707\cdot10^{-6}.
```

This fraction refers to the measured corrected cosine amplitude, not to the smaller center. For a budget $3\cdot10^{-6}$ the smallest even $L$ in this design class is 484, with tones 1, 3, 4. The best triple at 482 fails. All smaller even rooms also fail by the constant-tail construction, since any available triple has the same $H$ and a larger $B$ there.

As a diagnostic, the raw ratios from [finite.txt](finite.txt) at the first harmonic all exceed .006 and lie above all six predicted zero-wave intervals. At bias zero they are .00673004, .02545577 and .06300084 over the three harmonics. Weighted extrapolation gives .00439151779. Across the six histories the extrapolations are within $6.4\cdot10^{-9}$ of both endpoints of their nominal intercept intervals. These are comparisons to the rounded finite solver output. They do not certify the analytic envelope. The measurement requires three Fourier coefficients per tone or the reduced cosine projection. A total alone lacks that information.

## 4. When all tones really share one complex gain

A different experiment permits extrapolating the **amplitudes** separately. Remove the known wave-dependent drive and transfer factors first. Require one unknown complex gain across tones. Assume the center and corrected cosine amplitudes each obey section 3's analytic model with $d=3$, tail bound 1, and independent relative calibration $\kappa=.0005$ on the constant terms. The error bound per row is $e$ in normalized action units after division by the magnitude of that common gain. Using this budget in practice requires a gain floor.

For adjacent labels in increasing central-to-side ratio let $(p,s)$ be the first's largest center and smallest side after calibration, $(P,S)$ the second's smallest center and largest side. Define
$$
 k=(p+P)/(s+S),\qquad D=P-kS=ks-p .
$$
Write $U,V$ for the two extrapolated amplitudes. Classify relative to this cut by the sign of $\Re[(U-kV)\bar V]$. A sufficient condition for all cuts is

```math
 He+(1+k)B<D
```

together with the phase margin below. At equality for the tightest cut, opposing constant tails and constant row errors with signs given by the weights can bring both extrapolated ratios to $k$. As in section 3, choose the lower coefficients of each amplitude by interpolation so **every** measured tone has its extrapolated amplitude. Real common gains, one per candidate, can make those values identical between candidates. The threshold is therefore sharp.

**Complex row errors.** Normalize the common gain to one for the proof. For a nominal candidate $(p_0,s_0)$ the contrast has sign $d_0=\mathrm{sign}(p_0-ks_0)$ and magnitude $a=|p_0-ks_0|$. Static errors, tails and row perturbations give the signed contrast an additive error $E=\sum_i c_i u_i$ with $|u_i|\le1$ and $`\sum |c_i|=r\le\kappa(p_0+ks_0)+(1+k)B+He<a`$. The corresponding side error $F=\sum_i f_i u_i$ has $|k f_i|\le |c_i|$. All coefficients are real. For row perturbations this follows from $k\le W/2$ and $k|v_j|\le a_j-k v_j$. For the other terms it holds separately. Put $u=r+\Re E$. Since $(\Im z)^2\le2(1+\Re z)$ on the unit disk, weighted Cauchy–Schwarz gives $|\Im E|\le\sqrt{2ru}$ and $|\Im F|\le\sqrt{2ru}/k$. Hence
$$
 d_0\Re[(U-kV)\bar V]\ge (a-r)(s_0-r/k)+(s_0-3r/k)u>0
$$
when $`3r<ks_0`$. The [rational checks](decision.py) verify this margin across all candidates and competitive triples. Here too the optimal triple at 512 is 1, 3, 5, with threshold between $7.267$ and $7.268$ times $10^{-9}$ in normalized units. On the rounded finite calculations, the ratios of extrapolated amplitudes all lie inside their nominal R600 intervals. The two procedures have different gain and remainder assumptions.

## 5. Scope

The mask proofs allow every other retained harmonic as a nuisance. An independently established symmetry reducing that space could reduce the required row count. In particular a few small simulated coefficients are insufficient justification for setting all omitted harmonics to zero. Independent row gain errors acting on large nuisance signals must enter the absolute row budget. An unknown static relative gain can be removed by section 2 only if stable across the tones. None of these conclusions calibrates a detector, bounds a nonlinear drive, certifies the finite propagation, or selects the gravitational model from observation alone.

Run **python -B decision.py** with [finite.txt](finite.txt) here and the R600 [coefficient intervals](../Draft-R600/transverse.txt) in the sibling folder. The decision thresholds and searches use exact fractions. The row reconstructions and synthetic trials are floating checks. [Eleven Lean statements](Decision.lean) cover row inequalities, interpolation algebra, the complex error margin and the index period. The full decision and optimality arguments remain mathematical arguments on paper.
