# Three radar fixes recover the curvature hidden by one clock

**Bounded Observer R590 · A local reconstruction with a freely moving probe**

[Radial echoes](Gravity.md) · [Triangle angles](Triangle.md) · [Calculation](radar.py) · [Replay](radar.txt)

A clock that drifts smoothly can hide one curvature component from every light exchange among freely falling stations launched at the same event. Let a probe leave the clock **later** and coast to one of the other stations. Record its departure, an intermediate position and its arrival by radar. In coordinates calibrated with the old echoes, the bend through these three positions measures exactly the missing component in the shrinking experiment limit. Only the central clock supplies times. The probe needs no clock and the intermediate position needs no prescribed time fraction.

The extra physical input is a freely falling path that misses the original launch event. An unmeasured force on this path can imitate curvature. This is a conditional local result in smooth Lorentzian geometry with geodesic light propagation and negligible backreaction. It provides no field equation or absolute unit of time.

## 1. What to measure

Use the sign conventions of [Gravity](Gravity.md), including signature $(+,-,\ldots,-)$. Take future unit timelike vectors $p,q$ at the common launch event $O$. Put

$$
 d=\mathrm{acosh}(p\cdot q)>0,\qquad
 K=\frac{R(p,q,p,q)}{1-(p\cdot q)^2}.
$$

Shrink the following experiment in a convex normal neighbourhood, keeping $d$ fixed. At $B=\exp_O(ap)$ launch a probe along the unique future timelike geodesic to $C=\exp_O(bq)$, with $b/a>e^d$ fixed. This inequality gives strict timelike separation to leading order. Mark one event $D$ along $BC$, with affine fraction bounded away from 0 and 1. The proper times $a,b$ and the fraction specify the geometry for the proof. The calculation needs none of their numerical values. The probe must actually intercept $q$, and both observed returns must be identified with the intended events. Repeated trials or active targeting may be needed.

Use the central hand $x=f(t)$ on $p$ with $f(0)=0$, $f'(0)=\lambda>0$ and four continuous derivatives. From the old two-leg return $p\to q\to p$ obtain the local expansion

$$
 F(x)=m x+n x^2+\ell x^3+O(x^4),\qquad m=e^{2d}.
$$

Here $m$ is the multiplier of the **whole return**. Form

$$
 P(x)=x+u x^2+w x^3,\qquad
 u=\frac{n}{m-m^2},\qquad w=\frac{\ell+2umn}{m-m^3}.
$$

For each marked event record emission and reception on $p$ as $x_-,x_+$. At $B$ take both equal to its local reading. At $D,C$ require an instantaneous return, or independent correction to that same event. This makes five readings after the radial calibration. Define three rows, in order $B,D,C$, by

$$
 T=\frac{P(x_+)+P(x_-)}2,\qquad
 X=\frac{P(x_+)-P(x_-)}2,\qquad s=T^2-X^2.
$$

Let $\mathbf 1$ denote the constant column of ones. The curvature in leading clock units is

$$
 \boxed{\displaystyle
 \widehat\kappa_a=\frac{4\det[\mathbf 1,T,X]}{\det[s,T,X]}
 =\frac{K}{\lambda^2}+O(a).}
$$

The formula also works in two spacetime dimensions. In the four-dimensional reconstruction of [Gravity](Gravity.md), let $\widehat R$ denote the reconstructed tensor containing the common clock offset and let $\widehat K_{pq}$ be its section on the chosen plane. Since $J_{abcd}=g_{ac}g_{bd}-g_{ad}g_{bc}$ has every section equal to one,

$$
 R/\lambda^2=\widehat R+
 \left(\lim_{a\to0}\widehat\kappa_a-\widehat K_{pq}\right)J.
$$

This uses the full rank and common calibration assumptions of that reconstruction. Different planes must supply the same additive correction. They offer a check on the protocol.

## 2. Why the calibration works

The radial proper-time return in [Gravity](Gravity.md) has the expansion

$$
 L(t)=mt-\frac K{12}m(m^2-1)t^3+O(t^4).
$$

The observed map is $F=f\circ L\circ f^{-1}$. Comparing coefficients gives $P\circ F=mP+O(x^4)$ by the displayed choices of $u,w$. Thus $H=P\circ f$ satisfies $H(L(t))=mH(t)+O(t^4)$. Its quadratic coefficient vanishes since $m^2\ne m$. The cubic coefficient times $m^3-m$ equals $\lambda K m(m^2-1)/12$. Hence

$$
 H(t)=\lambda(t+Kt^3/12)+O(t^4).
$$

The observer can compute $P$ before knowing $K$. The cubic term that survives in $H$ is fixed by the geometry of this particular pair of stations.

## 3. The projected bend

Use Riemann normal coordinates at $O$, with time axis $p$ and spatial axis $e=(q-\cosh(d)p)/\sinh d$. Write points of the joining geodesic as $z+z_\perp$, where $z=(t,x)$ in the $p,e$ plane. Primes below use affine parameter on $[0,1]$. Smoothness of the joining map gives position and velocity $O(a)$. Since the Christoffel symbols are $O(a)$, acceleration is $O(a^3)$. The two transverse endpoints vanish. Integrating twice therefore gives $z_\perp,z_\perp'=O(a^3)$ throughout. In particular $x$ at $D,C$ is positive and at least a fixed multiple of $a$.

The signed squared interval from the central station at proper time $h$ to either event has expansion

$$
 (t-h)^2-x^2+\frac K3 h^2 x^2+O(a^5).
$$

Indeed the quartic interval formula in [Gravity](Gravity.md) uses $R(p,e,p,e)=-K$. The discarded transverse component first contributes at order six, both in flat squared distance and in the curvature term. Dividing that contribution by the order-$`a`$ null root separation costs one power. Thus transverse position alone affects the null times only at order five. The overall remainder in the times is order four. The two roots are

$$
 h_\pm=t\pm x\mp\frac K6 x(t\pm x)^2+O(a^4).
$$

Substitute them into $H$ to obtain, with $z^2=t^2-x^2$,

$$
 T\pm X=\lambda(t\pm x)(1+Kz^2/12)+O(a^4).
$$

At $B$ this follows directly from $H(a)$. The range is unsigned. Its interpretation as the positive axis at these events uses the separation estimate above.

To compute the projected dynamics, the quadratic part of the normal metric on the plane is

$$
 g_{ij}=\eta_{ij}-\frac K3(z^2\eta_{ij}-z_i z_j)+O(a^3),
 \qquad \eta=\mathrm{diag}(1,-1).
$$

All terms of the projected geodesic equation involving a transverse velocity or transverse coordinate in the linear connection are $O(a^5)$. The quadratic connection remainder contributes $O(a^4)$. Differentiating the quadratic metric term gives the projected equation

$$
 z''=\frac{2K}{3}\big[(z\cdot z')z'-(z'\cdot z')z\big]+O(a^4).
$$

Put $Z=z(1+Kz^2/3)$. Differentiating twice cancels the term along $z$ and leaves $Z''=2K(z\cdot z')Z'+O(a^4)$. Hence $(e^{-Kz^2}Z')'=O(a^4)$. Integrating on the unit interval shows that $Z$ lies within $O(a^4)$ of its chord, allowing the fraction along the chord to vary. No assumption that the launch plane integrates to a totally geodesic surface is needed.

With $\kappa=K/\lambda^2$, the measured coordinates obey

$$
 \frac{(T,X)}{1-\kappa s/4}=\lambda Z+O(a^4).
$$

The determinant for collinearity of these three transformed points is $O(a^5)$, since the chord has length $O(a)$ and the displacement is $O(a^4)$. Clearing the three denominators gives

$$
 \det[\mathbf 1,T,X]-\frac{\kappa}4\det[s,T,X]=O(a^5).
$$

To check the denominator put $A=T_B$ and $v=X_C/(T_C-A)$. To leading order $v$ tends to $b\sinh d/(b\cosh d-a)$ strictly between zero and one, and $X=v(T-A)+O(a^3)$. Substituting into the determinant gives

$$
 \det[s,T,X]=vA(1-v^2)(T_D-A)(T_C-A)(T_C-T_D)+O(a^6).
$$

Each of the four time factors is of order $a$ with positive leading size. Division proves the estimate. Near-coincident rays, a nearly null probe or a mark near an endpoint can all spoil the conditioning.

## 4. An exact case and a finite obstruction

Consider the constant curvature examples of [Gravity](Gravity.md) with the particular hiding hand $f(t)=\lambda f_K(t)$, where $f_K$ is twice the half-angle tangent divided by $\sqrt K$ for positive $K$, its hyperbolic version with $\sqrt{-K}$ for negative $K$, and $t$ for zero. Then $F(x)=mx$ exactly, so $P$ is the identity. The launch plane is totally geodesic by reflection symmetry and the conformal metric there in displayed units is

$$
 \lambda^2 g=\frac{dT^2-dX^2}{(1+\kappa s/4)^2}.
$$

Indeed light is straight in these coordinates and the hand reads $T$ at $X=0$, so the two radar times are precisely $T-X,T+X$. For $\kappa\ne0$ form the three-vector

$$
 Y=\frac{(1-\kappa s/4,T,X)}{1+\kappa s/4},
 \qquad G=\mathrm{diag}(1,\kappa,-\kappa).
$$

Direct differentiation gives $Y^\top GY=1$ and $dY^\top GdY=\kappa\lambda^2 g$. Along an affine geodesic $Y''$ is normal to the quadric, hence proportional to $Y$. The whole arc stays in the linear span of its initial position and velocity. Thus the determinant of three $Y$ rows vanishes. Clearing denominators verifies the estimator **exactly at finite separation** wherever the denominator is nonzero. For $\kappa=0$ the trajectory is already straight.

**Why the smooth case needs a limit.** For a generic finite experiment with a completely unknown hand, even exact time stamps leave alternatives. In a space form perturb the curvature slightly while keeping the launch geometry, probe fraction and central proper emission times of the calibration pulses fixed. The other proper times vary continuously. A finite list of distinct positive central times keeps its order. Starting from the old hand, add disjoint smooth bumps near those times to restore the original displayed values in the perturbed geometry. For a sufficiently small perturbation, the amplitudes are small enough to keep the derivative positive. Support away from zero even keeps $\lambda$ fixed. Repeated readings of the very same event count once. This argument covers generic records with no additional engineered coincidences. The exact calculation above uses a known functional family of hands. General finite records need quantitative control of the remainders to give a curvature interval.

## 5. Finite precision

After fixing the launch zero, three well separated positive calibration inputs of size comparable with $a$ and their three outputs suffice for a cubic fit through zero. Together with the five probe readings this uses eleven numbers per scale for this plane alone. A fourth pair allows a fourth-order fit. With $F(x)$ having quartic coefficient $j$, add to $P(x)$ the term

$$
 x^4\frac{j+u(2m\ell+n^2)+3wm^2n}{m-m^4}.
$$

This is the next coefficient of $P\circ F=mP$. It can reduce calibration bias. General curvature gradients still enter the geometric error.

Suppose the hands and return maps have fixed smoothness bounds, the launch geometry stays away from the degeneracies above, and raw time errors are at most $\eta=o(a)$. Scaling inputs by $a$ keeps the cubic interpolation matrix uniformly invertible for separated nodes away from zero. A perturbed input contributes $O(\eta)$ to the output residual by bounded slope. So the error in fitted coefficient of degree $j$ is $O((a^4+\eta)/a^j)$. At readings $O(a)$, substitution into $P$ gives coordinate errors $O(a^4+\eta)$ since $m$ stays away from one. The determinant ratio then gives

$$
 \widehat\kappa_a-\kappa=O(a)+O(\eta/a^3).
$$

Consistent worst-case recovery by this estimate needs $\eta=o(a^3)$ and corresponding control of relay delays and trajectory errors. Simply shrinking the experiment at fixed time resolution eventually makes it worse.

For a finite check, suppose the calculated $T,X$ are bounded in magnitude by $r$ and their errors by $\epsilon$, including any chart uncertainty. With $N=\det[\mathbf1,T,X]$ and $D_0=\det[s,T,X]$, expansion of six products gives

$$
 |\delta N|\le E_N=6(2r\epsilon+\epsilon^2),\qquad
 |\delta D_0|\le E_D=12((r+\epsilon)^4-r^4).
$$

If $|D_0|\le E_D$ this bound does not certify the division. Otherwise the error in the ratio is bounded by

$$
 \frac{4E_N+|\widehat\kappa_a|E_D}{|D_0|-E_D}.
$$

This controls propagation of coordinate uncertainty only. A bound on the geometric remainder must be added separately.

**Two sizes can remove the first bias.** Assume smooth data, identical $p,q,b/a$ and intermediate fraction, and calibration nodes at fixed fractions of the proper launch size. Allow smooth variation in these ratios down to zero size with nondegenerate limits. In the noise-free case divide lengths by $a$ before solving the null conditions and fitting the chart. The simple null roots and invertible scaled fit then vary smoothly through zero size. In particular $T/a,X/a$ are smooth. The numerator and denominator of the curvature ratio both vanish to at least order four and the denominator has a nonzero fourth-order coefficient. Dividing out $a^4$ therefore leaves a smooth estimate. With $r_B=f(a)$ this gives $\widehat\kappa_a=\kappa+c r_B+O(r_B^2)$ for some common coefficient $c$. For two comparable sizes with separated ratio, use their actual displayed departure readings $r_1,r_2$ and estimates $k_1,k_2$ to form

$
 \frac{r_1k_2-r_2k_1}{r_1-r_2}=\kappa+O(\max(r_1,r_2)^2).
$

The same noise order persists with a larger prefactor. An arbitrary change of mark or trajectory between sizes can defeat this cancellation.

## 6. Replay and falsification

Run [radar.py](radar.py) with Python, NumPy and SciPy. The [recorded run](radar.txt) uses synthetic data. No device measurements enter.

* For the three hiding hands at $K=-1,0,1$, $\lambda=1$, the maximum absolute error over three sizes was below $3\times10^{-11}$. With $K=1$ and the chart fixed, perturb the five stamps by every combination of $\pm10^{-10}$. The largest corner shift rose from $1.14\times10^{-5}$ to $7.33\times10^{-4}$ as $a$ fell from 0.05 to 0.0125. The conservative bound stayed above all tested shifts.
* In flat space at $a=0.025$, shift only the middle event outward by $a^3$ at fixed radar time. The estimate becomes about $-7.53$. This is a direct failure when the probe can be steered. One needs an independent reason to trust the free flight assumption.
* For an example with unequal sections, take a Minkowski plane times a round unit two-sphere with the sphere metric entering negatively. Both timelike launch vectors have time component $\sqrt{1+0.7^2}$, zero flat spatial component and mutually perpendicular sphere velocities of magnitude $0.7$. Thus $p\cdot q=1.49$ and the sphere contributes $R(p,q,p,q)=-0.7^4$. With $f(t)=1.7t+0.31t^2-0.07t^3$ the target is $0.0680924390$. The script obtains null times by equating the elapsed flat time and the shorter great-circle distance. It constructs the probe midpoint by averaging flat coordinates and normalizing the sum of the two unit sphere positions.
* In the last example, if $(t,x,y)$ are the nontrivial normal coordinates at the midpoint, the launch plane requires $t-\sqrt{1+0.7^2}(x+y)/0.7=0$. The measured residual divided by $a^3$ tends numerically to about $-0.997$. This tests a genuine departure from that plane. At $a=0.000390625$ the fitted cubic chart gave $0.0776383$ and the quartic chart $0.0680595$. The cubic bias is still appreciable. Combining the two smallest cubic runs using their displayed departure readings gave $0.06809523$. At $a=0.003125$ the largest shift among all 2048 sign choices of $10^{-12}$ noise on the eleven cubic inputs was $0.000207$. Corner checks are numerical stress tests. They do not bound an arbitrary nonlinear fit over the entire noise box.

[Triangle angles](Triangle.md) uses the tangents at the ends of the same free leg. Radar replaces those local slope measurements by one intermediate reflection and the radial calibration. Both methods share the geodesic assumption. Agreement tests their consistency and leaves that shared physical input open to independent challenge.
