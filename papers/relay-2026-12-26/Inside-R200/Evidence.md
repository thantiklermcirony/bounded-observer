# Which velocity scale belongs to the momentum law?

**Daniel John Murray · The Bounded Observer · R200 · Historical data and a proposed reversal test**

[Guide](README.md) · [Reproduce](evidence.py) · [Recorded run](evidence.txt)

A counterexample in R199 has the familiar hyperbolic geometry of velocity records, yet its charge has a different energy law. Does any measurement distinguish the two? Three electron lines measured in 1940 already supply a useful comparison. Calibrating one momentum scale on the first line, the relativistic square root predicts the next two electric readings within 0.29%. The entire classical mixture tested below misses the reported error boxes, **provided the velocity scale is fixed by light**. Allow a new speed scale and that exclusion disappears.

A separate moving-ion result probes the scale left over by a direction-dependent change of frame. It gives a reason to measure **both directions of ion motion** even when each run already uses two opposed lasers.

## 1 · Start with two physical readings

[Rogers, McReynolds and Rogers, Physical Review 57, 379 (1940)](https://journals.aps.org/pr/abstract/10.1103/PhysRev.57.379) used electric and magnetic deflections of the same spectral lines. We use the [scanned equations 1–6](https://ivanik3.narod.ru/Vacuum/p379_1Rogers.pdf#page=2) and [Table I and error discussion](https://ivanik3.narod.ru/Vacuum/p379_1Rogers.pdf#page=4). The magnetic values came from previous work. These are reported summaries, without access to the underlying counts or field calibrations.

Assume the transverse electromagnetic force law, isotropic motion with momentum parallel to velocity, and a packet whose momentum turns at angular speed $v/R$. In the paper's electromagnetic units, write $P=H\rho$ for magnetic rigidity and $Z=XR/10^{13}$ for the scaled radial electric reading. Equating transverse force to momentum times angular speed gives

$$
 P=p/|e|,\qquad 10^{13} Z=pv/|e|,\qquad
 \beta=v/c=\frac{Z}{C P},\quad C=c_{\rm cm/s}/10^{13}.
$$

No formula for $p(v)$ was needed. This is why it matters to use the electric and magnetic columns, instead of using kinetic energy inferred from a mass shell. The identification with an isolated charge's dispersion additionally assumes the observed packets follow that branch in the analyzing fields.

| Line | Magnetic $P$ | Electric $Z$ | Recomputed $\beta$ | Enlarged speed range |
|---|---:|---:|---:|---:|
| 1 | 1410.0 | 2.671 | 0.631879 | 0.626082 to 0.637329 |
| 2 | 1676.1 | 3.487 | 0.693955 | 0.687623 to 0.699906 |
| 3 | 1937.0 | 4.341 | 0.747549 | 0.740751 to 0.753935 |

The central conversion uses [the modern value of light speed](https://physics.nist.gov/cuu/Constants/Value/c.html). It reproduces the paper's printed speeds within 0.0002. For the interval comparison allow $0.00299792458\le C\le0.003$ to cover rounding to $3\times10^{10}$ cm/s. This widening is a sensitivity choice, not an uncertainty in the modern constant.

Use the authors' stated maximum fractional errors of $1/3000$ for $P$ and $0.008$ for $Z$, adding half a printed unit in the last place. A reading $Y$ with rounding radius $r$ and fractional bound $d$ gives $[(Y-r)/(1+d),(Y+r)/(1-d)]$. Allow the endpoints to vary separately, even the common conversion factor. These are deliberately enlarged deterministic boxes. The comparison remains conditional on the historical calibration and cannot exclude an unrecognized systematic error. The same rigidity appears in both columns of an inferred momentum versus speed graph. Treating those two axes as independent statistical measurements would double count information.

## 2 · Calibrate once and predict two electric readings

Take the isotropic square-root dispersion in light units. Its group velocity gives $P=A\beta/\sqrt{1-\beta^2}=A\sinh\chi$, where $`\chi=\mathrm{atanh}\,\beta`$ and $A$ is a single unknown momentum scale. Set $A$ from line 1 only. At the measured rigidity of another line the predicted electric reading is

$$
 Z_{\rm pred}=\frac{C P^2}{\sqrt{A^2+P^2}} .
$$

| Line excluded from calibration | Predicted $Z$ | Measured $Z$ | Relative difference |
|---|---:|---:|---:|
| 2 | 3.496928 | 3.487 | +0.285% |
| 3 | 4.331589 | 4.341 | −0.217% |

Both predictions are inside the electric intervals at central magnetic values. This is a retrospective check, not a blind measurement.

## 3 · Exclude a whole family with the endpoints

The classical R199 model has bare kinetic energy quadratic in mechanical momentum, with a radial transverse field. In units with wave speed one, minimizing energy at fixed total momentum gives $p=M\beta+K s'(\beta)$, for $M,K\ge0$ and

```math
 H_b=\frac{\mathrm{atanh}\, b}{b},\qquad
 s(b)=\frac{1-(1-b^2)H_b}{2},\qquad
 f(b)=s'(b)=\frac{(1+b^2)H_b-1}{2b}.
```

For context see [Spohn's field-energy calculation, section 3](https://www.maphysto.dk/oldpages/events/SummerMP2000/notes/Spohn.pdf#page=40), with a different bare term. The shape $f$ is exactly the momentum shape obtained by multiplying the Abraham transverse mass in the **scanned** Rogers equation 5 by speed. The printed factor there is $1+\beta^2$. A transcription with $(1+\beta)^2$ would change the test.

Allow any nonnegative constants $a,k$, not both zero, absorbing the charge and mass scales. Then $P=a\beta+k f(\beta)$. The positive series for $H_b$ implies that $f(b)/b$ increases strictly for $`0<b<1`$. Consequently for two ordered speeds the ratio of the two rigidities cannot exceed the pure-field ratio. It is a weighted average of the two basis ratios. Using the least allowed first speed and greatest allowed last speed gives

$$
 \frac{P_3}{P_1}\ge 1.37275,\qquad
 \frac{a\beta_3+k f(\beta_3)}{a\beta_1+k f(\beta_1)}
 \le \frac{f(\beta_{3,\max})}{f(\beta_{1,\min})}<1.36595 .
$$

The [replay](evidence.py) bounds the positive series with rational arithmetic. After $n$ terms the remaining tail of $H_b$ is at most $b^{2n}/[(2n+1)(1-b^2)]$. The inequality stops separating at an electric fractional width of about 0.9449% with the other choices unchanged. Loss of this inequality alone would not prove a fit.

**A failed stronger inference.** If the rival may change its own speed scale, $P=k f(\beta/r)$ with $r=0.9320664$ fits both central endpoints by construction and predicts $Z_2=3.502990$ within the middle electric box. The independent link to the radiation speed does real work. This fit is a diagnostic alternative, not a proposed second speed of light.

## 4 · Does the particular quantum counterexample survive?

R199 used a spinless translation-invariant Pauli–Fierz model with bare mass one, $`K=8\pi\int g(r)^2\,dr=1`$, $`J=8\pi\int r g(r)^2\,dr=10^{-8}`$ and a constant transverse coupling coefficient $g$ below a sharp cutoff $2J$. Here the magnetic-to-model momentum scale is still arbitrary. We ask conditionally whether the measured velocities could be derivatives $w=E'(p)$ of that model's lowest energy. The separate R199 coherent field theorem was local in momentum. The following variational bounds apply for all $p$ where the derivative exists.

For clarity, write the fiber Hamiltonian as $|p n-P_f+G|^2/2+H_f$, with $n$ a unit vector, $P_f,H_f$ the sums of photon momenta and energies, and $G$ the transverse vector potential with coefficient $g(r)\epsilon/\sqrt r$ on each mode and polarization. Put $p_b=b+f(b)$, $D(p,b)=p b-b^2/2-s(b)$. Completing the field square after taking out the supporting line of the kinetic term at $b n$ gives $E(p)\ge D(p,b)$. At $p_b$ the coherent displacement with amplitude $-g(r)\epsilon\cdot bn/[r^{3/2}(1-u\cdot bn)]$ on photon direction $u$ yields

$$
 E(p_b)\le D(p_b,b)+J H_b/2 .
$$

Use a vanishing lower cutoff on the displacement before taking the energy limit. The mean of $P_f-G$ is $f(b)n$ and the sum of component variances is $J H_b$ by transverse angular integration. The cross term vanishes since $u\cdot\epsilon=0$. Concavity of $E(p)-p^2/2$ as an infimum of affine functions implies

$$
 E(p)+tw+t^2/2\ \ge E(p+t)\ge D(p+t,b).
$$

At $p=p_b$, setting $t=b-w$ gives $(b-w)^2\le J H_b$. This local bound needs care near $b=1$ because $H_b$ diverges.

**Removing the large-momentum loophole.** Suppose $p\ge p_{0.99}$. Take the preceding trial state at $s_0=0.98$ and add one photon packet tightly concentrated at momentum $(p-p_{s_0})n$. Its magnitude exceeds 0.01, outside the interaction cutoff. The uncoupled packet adds energy tending to $p-p_{s_0}$, with vanishing momentum variance, so

$$
 E(p)-(p-1)\le
 (1-s_0)^2/2+1/2-s(s_0)-(1-s_0) f(s_0)+JH_{s_0}/2 <0.01 .
$$

On the other hand $D(p,1)=p-1$ by continuity. The same concavity inequality with $b=1$ and $t=1-w$ forces $(1-w)^2/2\le E(p)-(p-1)$. Hence $w>0.858$, above every enlarged speed range.

All relevant $p$ must therefore have $p=p_b$ with $b<0.99$, since $b+f(b)$ is continuous, strictly increasing and unbounded. Thus $|w-b|\le\sqrt{J H_{0.99}}<0.00017$. Widening the speed intervals by this much on either side still gives an upper ratio below **1.36710**, short of the measured minimum 1.37275. This excludes the displayed model parameters **as a model of these packets under the specified identification**. It does not test whether these measurements accessed the true energy minimum. It does not exclude general interacting or relativistic electrodynamics.

## 5 · A moving clock tests another freedom

R103 and R135 already checked the optical frequency product. Here we ask which orientation of a preferred null direction it cannot detect. [Botermann and colleagues, Table I and equation 4](https://arxiv.org/pdf/1409.7951#page=4) give two lithium rest frequencies 546455143.0 and 546474960.7 MHz, with opposed laser frequencies 384225534.98 and 777210326.98 MHz. Their reported velocity is $\beta=0.338$. The replay gives

$$
 D=\sqrt{\nu_a\nu_p/(\nu_1\nu_2)},\qquad
 D-1=(1.47\pm2.30)\times10^{-9}
$$

using diagonal propagation of the table errors, consistent with their rounded result. Opposed lasers probe the same ion motion. The following interpretation adds a hypothesis.

For the branch $`-1<b<1`$ of [the anisotropic family](Anisotropy.md), suppose both atomic rates in lab time scale by the same direction-dependent clock factor $\gamma^{-1}[\gamma(1-\mu\beta)]^b$ with $\gamma=(1-\beta^2)^{-1/2}$ and $\mu$ the cosine between the ion motion and a fixed preferred direction in lab coordinates. This is the form obtained by normalizing the [Gibbons, Gomis and Pope line element, equation 13](https://arxiv.org/pdf/0707.2174#page=3) to a clock at rest, using a null covector with spatial part opposite that direction. This assumes the atomic transitions realize this line element, light phases have the usual speed, the same preferred direction applies across the data and no additional transition or recoil shifts survive. Those assumptions do not follow from collision symmetry alone.

There is a specific reason to try that clock factor. Suppose all levels realize the same branch and exponent, with the same additive four-vector offset, and differ only in the positive scale $c_i$ in the shell $P_i$. Put $U=\gamma(1,v)$, $N=(1,n)$ and $q=[N,U]=\gamma(1-\mu\beta)$ using the time-positive Lorentz pairing. With the common offset removed, the level phase per lab time along the path is

$$
 E_i-v\cdot p_i=[U,P_i]/\gamma=
 \frac{c_i q^b}{(1-b)\gamma}.
$$

The difference between levels at common velocity divided by the corresponding rest difference is exactly $q^b/\gamma$. This gives the rate for a co-moving phase comparison. A finite photon absorption changes momentum, so extending this comparison to the experiment still needs a treatment of recoil and of how the rest frequencies were calibrated.

**Collinear check with recoil.** In the special case $\mu=\pm1$ even a finite absorption has this scaling if the rest comparison uses the same incident direction. Let $L=(1,\sigma \hat v)$ for a photon moving along or opposite the beam, $D_\sigma=[U,L]=\gamma(1-\sigma\beta)$ and $T=[N,L]/q$. In frequency units for energy, the exact ratio of final to initial scale for absorption is obtained by applying the dispersion to $P_i+\nu L$,

$$
 \frac{c_f}{c_i}=
 \left[1+2x\frac{(1-b)D_\sigma+b T}{1+b}\right]^{(1+b)/2}
 (1+x T)^{-b},\qquad x=\nu/(c_i q^b).
$$

For collinear $n$, $T=D_\sigma(1-\sigma\mu)$, so the right side depends only on $xD_\sigma$ for that fixed transition and direction. Matching the same resonance branch at rest gives $\nu D_\sigma=\nu_{0,\sigma}q^b$. A change in orientation during data taking or a rest frequency determined using another convention needs separate treatment.

The two laser phase rates along the trajectory include $1-\beta$ and $1+\beta$. Multiplying the two resonance equations therefore yields $\log D=b\log[\gamma(1-\mu\beta)]$. For $\mu=1$ the conditional estimate is $b=(-4.19\pm6.54)\times10^{-9}$ using the nominal speed and table errors. **At $\mu=(1-1/\gamma)/\beta\approx0.174124$, every exponent gives $D=1$.** No direction-independent bound follows from this one product under this parametrization.

A proposed second run reverses the **ion** motion at fixed speed and axis, with the preferred direction unchanged between the two runs. The two log coefficients then have maximum absolute value at least $\log\gamma$, since one has $1\pm\mu\beta\ge1$. If both runs individually attained $|\log D|\le5\times10^{-9}$, one would have $|b|\le8.25\times10^{-8}$ for every orientation under these assumptions. The second result is a design target. The published pair of lasers alone does not supply it.

The electron test constrains a momentum curve and the ion test a clock factor. Neither experiment measured the R199 shell overlap or re-observed a complete binary collision in two frames. Those comparisons remain distinct requirements.
