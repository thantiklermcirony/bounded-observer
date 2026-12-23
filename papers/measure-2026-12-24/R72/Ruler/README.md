# How a clock can calibrate an unknown field ruler

**R72 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Earlier inverse](../../R71/Inverse/README.md) · [Source and metric](../../R71/Source/README.md) · [Lean](Ruler.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

An observer sees a gauge marked with numbers. What if the spacing of the marks has almost nothing to do with actual distance? In the helical model the observer can ignore that gauge, reconstruct the metric from a local comparison of two clocks, and only then calibrate the marks. **Four comparisons can already certify that curvature is negative somewhere** under the geometric and motion assumptions below. A full ideal record also fixes the variation of curvature. With no gravitational comparison, two raw gauge histories suffice up to a common length unit under additional conditions.

These results concern the geometry of field values. They do not determine the spatial curvature of the universe. An observer at one station still needs a region of prepared data in its causal past.

## 1. Motion without a calibrated radial detector

Use the classical [helical patch and material clock](../../R71/Source/README.md). Time $s$ is log transverse area, measured by the material clock. One station compares the rate of a comoving proper clock $\tau$ to that clock. Write

```math
D(s)=\log\frac{(d\tau/ds)_s}{(d\tau/ds)_0}-5s/4.
```

Take the field metric $du^2+S(u)^2d\phi^2$ in **gravitating kinetic units**, absorbing any constant prefactor into both distances and angular scale. Thus for the [R71 numerical models](../../R71/Signal/Dynamics.md) use $u=r_0u_{\rm old}$, $S(u)=r_0 S_q(u/r_0)$, $r_0=1/4096$. The regular pole satisfies $S(0)=S''(0)=S''''(0)=0$, $S'(0)=1$.

On a patch with angle $\phi=kx$, write $k>0$ for the magnitude of the twist. Observe an outward leg from $u(0)=0$ with $p=\dot u>0$, $S\ge0$. Dots mean derivatives with respect to $s$. The assumed equations are
$$
\dot p=-k^2 e^{2s}SS',\qquad
\dot D=b+\frac{p^2+k^2e^{2s}S^2}{2}.
$$
Here $b$ permits an unknown constant rate contribution. An independent time-varying background common to two patches can be subtracted if the other patch is untwisted with constant kinetic power. That subtraction changes $b$. A single quiet patch has $b=0$. The comparison assumes the clock law, the normalization of stress in gravity, the spatial form of the source and a clock with calibrated time and gain. There is no assumed measurement of $u$, $p(0)$ or $k$.

The dynamics cancel both mixed terms when the clock rate is differentiated. Consequently
$$
\ddot D=e^{2s}k^2 S(u)^2,\qquad F(s)=e^{-s}\sqrt{\ddot D(s)}=k S(u(s)).
$$
A static polarization gradient $\beta$ as in [R71](../../R71/Source/README.md) contributes $\beta^2(e^{2s}-1)/2$ to $D$. For the continuous inverse this can first be removed using $2\beta^2=\ddot D(0)$. This specific subtraction cannot remove a general time-varying polarization.

## 2. A single exact clock history fixes the metric

The magnitude of the twist is encoded in a derivative that drops the unknown target curvature. Let $v=p(0)$. At launch $\dot p(0)=0$. Differentiating the acceleration twice more and using $S''(0)=0$ gives $p'''(0)=-4 k^2v$. In the fourth derivative of $S(u(s))$, all other terms vanish by the regular pole and zero initial acceleration. Thus
$$
F'(0)=kv,\qquad F''''(0)=-4 k^3 v,\qquad
k=\sqrt{\frac{-F''''(0)}{4 F'(0)}},\qquad v=F'(0)/k .
$$
Use right derivatives at zero, including for the nonnegative root. This step exploits the factor $e^{2s}$. A different expansion law requires its own derivation. Then

```math
b=\dot D(0)-v^2/2,\quad
p(s)=\sqrt{2(\dot D(s)-b)-\ddot D(s)},\quad
u(s)=\int_0^s p(t)\,dt,\quad
S(u(s))=F(s)/k .
```

If the gauge reads $Y(s)=g(u(s))$, the pairs $(u(s),Y(s))$ now give $g$ on the entire visited range. Even a flat spot or a reversal of the gauge does not obstruct the clock reconstruction. A state-dependent or hysteretic instrument may fail to have such a single calibration across experiments.

The UHL ratio and intrinsic Gaussian curvature are available directly wherever the denominators are nonzero,
$$
\frac{S}{S'}=\frac{p F}{\dot F},\qquad
K=-\frac{S''}{S}=-\frac{p\ddot F-\dot p\dot F}{p^3 F}.
$$
This allows the [composition check](../../R71/Inverse/README.md) on reconstructed distances. In these units the old $q=-1$ case has $K=-1/r_0^2$. Hyperbolic normalization must be stated before comparing numbers.

The [Lean theorem](Ruler.lean) named `clockDeterminesRuler` starts from equality of the clock histories and the auxiliary gauge histories of two admissible legs. It proves equality of the twist magnitude, constant offset, speed and distance histories, the first three scale data $S,S',S''$ on the visited range and the gauge calibration there. `scales` uses just the clock history. Both allow the two candidate scale functions to differ outside the visited segment. No result fixes the sign of the twist.

High derivatives of a small measured quantity make this an exact identifiability theorem with poor direct numerical conditioning. The next test requires only four finite values and has a different conclusion.


## 3. Four clock values can rule out every nonnegative curvature profile

Let $S'\ge0$ on the leg. Thus $p$ decreases weakly and so does $u(s)/s$. Keep even the static polarization in the reading. From four dates $0,h,2h,3h$ form
$$
Y_j=D((j+2)h)-2D((j+1)h)+D(jh),\qquad
W_j=I((j+2)h)-2I((j+1)h)+I(jh),\qquad Z_j=Y_j/W_j,
$$
where $I(s)=e^{2s}(s^2/4-s/2+3/8)$ has $I''(s)=e^{2s}s^2$. Twice integrating shows that $Z_j$ averages
$$
R(s)=\frac{\ddot D}{s^2 e^{2s}}=k^2\left(\frac{S(u)}u\right)^2\left(\frac us\right)^2+\frac{2\beta^2}{s^2}
$$
with weight $`w_j(s)=(h-|s-(j+1)h|)_+ e^{2s}s^2`$. The endpoint singularity is integrable with this weight.

For $`0<s<t`$, $A=w_1(t)w_0(s)\ge B=w_1(s)w_0(t)$ since the second triangle rises while the first falls in the overlap. If $R(t)\le cR(s)$ for every such pair with $c\ge1$, then $Z_1\le cZ_0$. Indeed the two orders in the double integral for $Y_1 W_0-cY_0 W_1$ pair to give
$$
(A-B)(R(t)-cR(s))+B(1-c)(R(t)+R(s))\le0.
$$
Reversing both inequalities gives the reverse bound for $0\le c\le1$.

If $K\ge0$, concavity makes $S(u)/u$ nonincreasing. Therefore **$Z_1>Z_0$ forces negative curvature somewhere**. More generally if $K\ge-a^2$, set $H=\sinh(au)/a$. Then $(S'H-SH')'=(-K-a^2)SH\le0$ with zero initial value, so $S/H$ decreases weakly. Since $H/u$ increases from one, for $U=u(3h)$,
$$
Z_1/Z_0\le(\sinh(aU)/(aU))^2 .
$$
This bounds the negative part of the minimum curvature in units set by the visited radius. If each reading has error at most $\epsilon$, a conservative lower ratio from observed differences is $(Y_1-4\epsilon)W_0/((Y_0+4\epsilon)W_1)$ for positive numerator and denominator.

Four dates are minimal for this exclusion with free affine drift and unknown twist. Any three distinct dates with strictly positive second divided difference can be fitted by a flat model. Choose a small positive twist so the flat trajectory stays outward by continuous dependence from zero twist. The flat equation is linear in $u$, so the clock excess scales as $v^2$ with a strictly positive second divided difference at unit speed. Scale to match that difference and fit the remaining affine term. The argument assumes unrestricted signed drift and no independent speed constraint.

## 4. A converse test on a quiet patch

Assume $b=\beta=0$ and measure six dates $jh$, $0\le j\le5$, all on the outward leg. If $K\le0$, then $S/u$ increases weakly and $S'>0$. Up to $3h$, $p(3h)\le u(s)/s\le v$, so the reverse pairing yields $Z_1/Z_0\ge p(3h)^2/v^2$. Also $\ddot D$ increases, giving $\ddot D(h)\le Y_1/h^2$ and $\ddot D(3h)\le Y_3/h^2$. Integrating the first bound over the first interval gives
$$
v^2=2\dot D(0)\ge L=\frac{2(D(h)-D(0))-Y_1}{h}.
$$
Since $p(3h)^2=2\dot D(3h)-\ddot D(3h)\ge v^2-Y_3/h^2$, the necessary condition for $L>0$ is
$$
Z_1/Z_0\ge1-Y_3/(h^2L).
$$
Violation forces positive curvature somewhere. For noisy data raise $Y_1,Y_3$ by $4\epsilon$, lower $Y_0$ by $4\epsilon$ and lower the first increment by $2\epsilon$, requiring positive denominators.

## 5. What survives without the proper clock

A single increasing gauge trace can be fitted to any other increasing trajectory by composing with its inverse. Two launches with distinct speeds and the same twist remove this nonlinear ambiguity for smooth increasing inverse calibration $u=h(y)$ with $h'>0$, $h(0)=0$. At each common gauge label $y$, take the arrival times $s_i$ and form
$$
X_i=e^{-2s_i}\dot y_i^2,\qquad A_i=-e^{-2s_i}\ddot y_i,\qquad
A_i=M X_i+N,\qquad M=h''/h',\quad N=k^2SS'/h'.
$$
For $S'\ge0$ the faster launch has larger $X$. Indeed $\rho=ds/du$ satisfies $\rho'=k^2e^{2s}SS'\rho^3$. The smaller initial $\rho$ stays smaller as both its time and derivative stay ordered. Hence two equations determine $M,N$. Regularity at the pole gives $N'(0)=k^2$. Reconstruct

```math
h'(y)=c\exp\int_0^y M(z)\,dz,\qquad
S(h(y))^2=\frac{2}{k^2}\int_0^y N(z)h'(z)^2\,dz .
```

The constant $c>0$ is genuinely free. Scaling every trajectory by $\lambda>0$ and defining $`S_*(\lambda u)=\lambda S(u)`$, $`g_*(\lambda u)=g(u)`$ preserves every gauge trace and changes curvature by $1/\lambda^2$. An unknown multiplicative gravitational gain can absorb the same factor. The calibrated clock in section 2 supplies precisely this missing unit.

## 6. Reproduction and scope

Run **python check.py** with python-flint, SymPy, NumPy and SciPy. Compare [results](results.txt). For Lean run **lean -DwarningAsError=true Ruler.lean** in the project Mathlib environment. All 33 [axiom reports](Lean-log.txt) use the standard axioms. The continuous uniqueness result is formalized. The finite tests and two-launch argument have Lean checks of algebraic steps. The integral comparisons, minimality and reconstruction by quadrature are paper arguments.

The [calculation](check.py) uses 192-bit Arb enclosures on $0\le s\le1/4$, $k=1,v=6r_0$ for the indicated R71 models. In the old units $u\le1.5$, $S^2<9$, $SS'<13$, $e^{2s}<5/3$, so $p\ge6-(5/3)13/4>0$ by continuation. Taylor remainders use these uniform bounds. The printed guarantees allow twice the stated error in each exact sample to cover both measurement and subsequent error allowance.

* At $h=1/12$, $\epsilon=10^{-12}$, $q=-1$ gives a worst lower ratio above 1.19009, implying $(-\min K)U^2>0.5312$. With drift $7s$ and static power at 0.1 percent the ratio still exceeds 1.1098. The $q=-2$ ratio exceeds 1.4856. The flat and spherical controls do not trigger this test.
* At $h=1/20$, $\epsilon=10^{-14}$, quiet $q=1$ gives an upper ratio below 0.91451 against a required lower bound above 0.96444.
* A separate floating-point two-speed reconstruction checks 2001 common gauge labels. This part illustrates the inverse with ideal synthetic data.

These are simulated readings. The errors are budgets for corrected log clock readings at exact dates. Timing errors, unknown source structure and unmatched clock backgrounds need separate control. Neither a finite sign test nor a continuous reconstruction identifies a global target beyond the visited interval.