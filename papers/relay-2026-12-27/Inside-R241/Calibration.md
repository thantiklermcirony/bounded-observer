# How much can two biased readings settle?

**Daniel John Murray · The Bounded Observer · R241 · Conditional identification in the R240 trace model**

[Guide](README.md) · [Independent calculation](calibration.py) · [Numerical checks](calibration.txt)

A proposed law lets two crossing signals pass without distortion. An entire family of different laws can do this at the usual preparation. Here is a way an observer inside the model could tell them apart.

First measure how fast the material shears. Then hold one signal changing in time, without a spatial gradient. In the trace model the shear readings put an upper bound on the **squared** axial signal speed. If the signal reaches that bound at one positive bias, causality fixes the energy function at **every intermediate bias**. A spatial preparation with one extra oblique probe covers the other side. No assumption that the observer wants maximum capacity is needed for this inference.

There is a sharp result for imperfect measurements too. In one synthetic example a reading at half load would allow at most **6.34% of the intervening bias range** to have a ceiling as low as 80% of the standard scale. An arbitrarily narrow failure can still escape. The percentage refers to length in the calibrated bias variable. It gives neither the probability of a physical theory nor a count of observations.

## 1 · What is assumed

Take the undistorted two-channel model investigated in R240, with signature $+---$ and local light speed one. At an event the rod gradients are transverse with positive orthogonal lengths $L_i$. The two signal gradients are longitudinal. The squared norms of their time and axial derivative vectors in signal space are $E,Z$. Use a frame with these vectors orthogonal. The action and bias are

```math
 \mathcal L=-\frac{a}{2}\mathrm{tr}\, M-\rho V(q),\qquad
 M_{ij}=-\nabla X^i\cdot\nabla X^j,\qquad \rho=\sqrt{\det M}=L_1L_2,
```

$$
 q=\sum_{s=1}^2\nabla\psi_s\cdot\nabla\psi_s=E-Z,\qquad
 a>0,\qquad V(0)=T>0,\qquad V'(0)=-1/2 .
$$

Here $\rho$ denotes the material density called $b$ in R240. We reserve $b$ for a positive bias endpoint. The response is positive, twice continuously differentiable and strictly decreasing with $V'<0$. The test assumes the same function and constants in every trial. All signal dependence enters through the trace $q$. A determinant depending on the full signal matrix, mixed rod and signal interactions or apparatus dispersion would require a separate analysis.

We assume the matter principal form is nonnegative on the metric light cone throughout the intervening bias interval. In R240 this follows from requiring causal characteristics with a positive kinetic matrix. For a generic transverse component of a null probe the coupled variation contains the quadratic form $V u^2-4V'uw-4V''w^2$ in two independently variable amplitudes. Its determinant condition is $V'^2+VV''\le0$. Write

$$
 x=q/T,\qquad G(x)=V(Tx)^2/T^2,\qquad
 g=-G',\qquad \chi=2V''/V',\qquad
 \kappa=-VV''/V'^2=1+\frac{2Gg'}{g^2}.
$$

Primes on $V$ use $q$. Those on $G,g$ use $x$. Thus $G(0)=g(0)=1$, $g>0$, $g'\ge0$ and $\kappa\ge1$. The first inequality on the wave form over a continuum is a physical input. A finite set of successful probes cannot establish that input unaided.

The wave speeds below are local characteristic speeds, measured along the wave normal with the matter modes identified by their polarizations. The probe must be weak, short compared with background variation scales and long compared with a microscopic cutoff. A real instrument would need to budget residual bias from finite bandwidth, motion, mode identification and gradients. These are local constitutive tests. They assume access to the indicated preparations and an independent spacetime clock and light cone. They need no gravitational field equation.

## 2 · The material supplies its own reference

Measure $d_i$, the squared speed of a transverse wave polarized along rod $i$ and travelling along the other rod. At any of the aligned preparations,

$$
 d_i=\frac{aL_i^2}{aL_i^2+\rho V},\qquad
 P=\sqrt{\frac{d_1 d_2}{(1-d_1)(1-d_2)}}=\frac{a}{V}.
$$

The geometric mean cancels both stretches. In a blank preparation with no signal gradients measure $P_0$. At a new preparation the **observable squared response** is

$$
 \boxed{G=(P_0/P)^2.}
$$

Either stretch may have changed. Equal stretches work too. No direct reading of $a,T$ or the sizes of the angular fields enters. Very small $d_i$ or $1-d_i$ makes the estimate sensitive to error.

The key scalar quantity is

```math
 D(x)=G(x)-xG'(x)-1=\int_0^x s g'(s)\,ds\ge0 .
```

This compares the intercept of the tangent at the tested point with the value at zero. On either side of zero the integral is nonnegative. It vanishes at a nonzero endpoint precisely when $g'$ vanishes all the way back to zero. The calibration then forces $G(y)=1-y$ between the endpoint and zero. Conversely that affine function gives equality. The sign of $g'$ prevents one hidden bend from undoing another.

## 3 · One timelike reading and one spacelike reading

The active axial signal has squared speed

$$
 r=\frac{1-\chi Z}{1+\chi E}.
$$

The other axial signal polarization is luminal. We work below the strict threshold $\chi Z<1$.

**Time only.** Take $Z=0$ and $E>0$, so $x>0$. Since $\chi T=\kappa g/G$,

$$
 \frac{G}{r}-1=D(x)+(\kappa-1)xg\ge0 .
$$

Hence **$r\le G$**. Equality is equivalent to the square root $V(q)=\sqrt{T(T-q)}$ on the full segment from zero to this preparation. A strict shortfall excludes that law there. A robust excess challenges the wider class with its cone and measurement assumptions. The comparison uses just the reference shears, new shears and axial speed. No numerical value of $x$ is needed to infer equality on the segment.

**Space only.** Take $E=0$ and $Z>0$, so $x<0$. Set $\beta=-2V'Z/V>0$ and $B=\chi Z=\kappa\beta$. Then $r=1-B$. Send a probe with its transverse part along rod $i$ and axial fraction $t=k_z^2/|\mathbf k|^2$ strictly between zero and one. Write $d=d_i$. Its two mixed squared speeds $u,v$ are the roots in $s$ of

$$
 [s-d-(1-d)t][s-1+Bt]-(1-d)t(1-t)\beta=0 .
$$

Evaluation at $s=1$ gives $(1-u)(1-v)=(1-d)t(1-t)(B-\beta)$. As $G\beta=-xg$ the desired test is

$$
 \boxed{D(x)=G\left[r+\frac{(1-u)(1-v)}{(1-d)t(1-t)}\right]-1\ \ge 0 .}
$$

Choose $t=1/2$ to maximize the angular factor. Again equality fixes the entire intervening response. This oblique reading matters because $B$ alone combines curvature of the response and its slope. Both experiments can use a single active signal. Neither calls for a collision at the instability threshold.

With exact equality on the two sides, the full trace law follows up to the two tested endpoints. In particular its balanced axial load range follows from spectroscopy. The result says nothing about extensions beyond those endpoints. The R240 counterexamples that hide on the entire null preparation have $x=0$ there, which explains why that preparation alone has no such force.

### Where the wave factors come from

For completeness, vary each rod gradient along $L_i U_i k$ and each signal gradient along $v_s k$ for the same wave covector. Define $\ell=k^2$, $p_i=-\nabla X^i\cdot k/L_i$, $w=\sum_s(\nabla\psi_s\cdot k)v_s$, $H_i=aL_i^2+\rho V$. Twice differentiating the action gives

$$
 \ell\left(\sum_i H_i U_i^2-2\rho V'|v|^2\right)
 +\rho\left[V|p|^2|U|^2-4V'(p\cdot U)w-4V''w^2\right].
$$

The rod perpendicular to the transverse wave component gives $d_i$ above when the wave is transverse. The active axial signal factor is $\ell+\chi(E\omega^2+Z k_z^2)$ at zero transverse component. For the space-only oblique probe, use the rod along the transverse part and the signal parallel to the axial derivative. Divide their determinant by $H_i(-2\rho V')$ and use $|\mathbf k|=1$ to get the displayed oblique polynomial. The other modes can coincide in speed with a measured branch. Polarization or an independent preparation is needed to assign the modes.

The axial threshold also controls every principal direction on these aligned backgrounds. At zero frequency and unit wave number let $t=k_z^2$. The rod stiffnesses are $aL_i^2+\rho Vt$. Eliminating those amplitudes gives the strict spatial condition

$$
 \chi Zt\left[1+\frac{\rho V}{\kappa}
 \sum_i\frac{p_i^2}{aL_i^2+\rho Vt}\right]<1.
$$

Since $\sum_i p_i^2=1-t$ and $\kappa\ge1$, the factor multiplying $\chi Z$ is at most one, with equality at $t=1$. The time coefficient is positive and the strict spatial sign gives a symmetric frequency reduction as in R240. This is a local high-frequency result. It leaves global evolution open.

## 4 · How an internal observer can calibrate load

At arbitrary balanced $E>0,Z\ge0$, write

$$
 A=\chi E,\qquad B=\chi Z,\qquad \alpha=-2V'E/V>0 .
$$

Send a purely transverse probe along rod $i$. Use the mixed pair consisting of displacement along that rod and signal polarization parallel to the time derivative. With $d=d_i$, let $u,v$ now denote this transverse pair of squared speeds. The same determinant gives

$$
 (s-d)[(1+A)s-1]-(1-d)\alpha s=0 .
$$

Use the product and sum of its roots, together with $r$, to recover

$$
 A=\frac{d}{uv}-1,\qquad
 B=1-r(1+A),\qquad
 \alpha=\frac{(1+A)(u+v-d)-1}{1-d}.
$$

The experiment therefore gives $\kappa=A/\alpha$ and $D=G[1+\alpha(1-B/A)]-1$ even for mixed biases. Negative inferred $B$, $\kappa<1$ or $D<0$ outside the propagated uncertainty would count against the joint model. As $E$ tends to zero these ratios lose precision. Section 3 provides the direct alternative at zero.

At fixed bias the largest admissible $E$ is the open endpoint $`E_*=q+1/\chi`$. The **fraction of that local ceiling being used** is read solely from speeds,

```math
 \frac{E}{E_*}=\frac{A}{A+1-B}.
```

The load in units of the original tension $T$ needs one further calibration, since the local ceiling need not be $T$. Prepare two separate null gradients of the two channels moving in opposite axial directions. Work in their balanced frame. The counterpropagating active axial speeds agree in this frame because the mixed time and space term in the active wave polynomial vanishes. Conversely, equal opposite active speeds with two nonzero signals require this mixed term to vanish. The two normalized null magnitudes then agree, so $E_0=Z_0$ and $A=B=(1-r)/(1+r)$. An imbalance or unresolved direction adds uncertainty to this calibration.

At this zero bias $V'=-1/2$ and $V=T$ by normalization. Hence $\alpha_0=E_0/T$ is known from the transverse roots. For a lifted angular signal $\psi_s=f_s\theta_s$ let $K_s$ be the measured absolute rate $|\partial_t\theta_s|$ in that trial. Each stream supplies half of $E_0$, so

$$
 \frac{f_s^2}{T}=\frac{\alpha_0}{2K_s^2}.
$$

Using the same clock and length units for further angle readings now recovers $E/T,Z/T$ and $x$ without assuming the square root. For the time-only trial one can simply repeat each time rate with the spatial gradients removed. If the two squared rate ratios are $y_1,y_2$, the new bias is $b=\alpha_0(y_1+y_2)/2$.

There is a remaining symmetry. Multiplying $a,T,f_s^2$ by a common positive constant $c$ and replacing $V(q)$ by $cV(q/c)$ multiplies the matter action by $c$. The same angles, probe speeds and load ratios are obtained at fixed geometry. An absolute stress scale needs an extra calibrated coupling, such as gravity with the source content specified. This experiment identifies dimensionless loads.

## 5 · How much can a finite reading exclude?

Write the normalized ceiling as $`\lambda=E_*/T`$ and introduce $h=x+G/g$. Direct differentiation yields

$$
 h(0)=1,\qquad h'=-Gg'/g^2\le0,\qquad
 \lambda=x+\frac{1}{T\chi}=x+\frac{h-x}{1-2h'}\le h .
$$

On $0\le x\le b$ we have $x<\lambda\le h\le1$. For the time-only trial at $b$, $r=1/(1+bT\chi)$ gives $\lambda(b)=b/(1-r)$. One reading thus supplies a lower bound $F$ on $h(b)$ even when $r$ is known only within an interval.

**Sharp length bound.** Suppose $`0<L<F\le1`$, $`b<F`$ and $\lambda(b)\ge F$. Let $m$ be the length in $x$ of the subset of $[0,b]$ where $\lambda(x)\le L$. Then

```math
 \boxed{m\ \le\ \min\left\{b,\ L\left[1-\left(\frac{F-L}{1-L}\right)^2\right]\right\}.}
```

To see why, $h$ stays at least $F$ on the interval. On the low-ceiling subset $`x<L`$ and rearranging $\lambda\le L$ gives

$$
 -\frac{d}{dx}\log(h-L)\ \ge\ \frac{1}{2(L-x)} .
$$

Outside that subset the left side remains nonnegative. The integral of the increasing right side over a set of length $m$ is at least its integral over $[0,m]$. This follows by pairing omitted length below $m$ with equal added length above it. Consequently

$$
 \log\frac{1-L}{F-L}\ \ge\
 \log\frac{1-L}{h(b)-L}\ \ge\ \frac12\log\frac{L}{L-m}.
$$

This proves the bound. When $F=1$, $h=1$ throughout and $G=1-x$ follows immediately. No separate global performance requirement enters.

**Why the finite bound is sharp.** For $F<1$ choose a joining point $c$ just below the displayed upper bound. Up to $c$ use

$$
 h=L+(1-L)\sqrt{1-x/L},\qquad
 G=(1-L+\sqrt{L(L-x)})^2 .
$$

This gives $\lambda=L$. Continue $h$ as the constant $h(c)>F$ beyond $c$. Equivalently continue $G$ by its tangent. To retain two continuous derivatives in $G$, taper $-(\log(h-L))'$ continuously from $1/[2(L-x)]$ to zero over a small interval just after $c$ by multiplying by a linearly decreasing factor. Choose the interval short enough to end before $\min(b,L)$ and keep $h(b)>F$. Define $G$ from $G'=-G/(h-x)$ with $G(0)=1$. This gives a positive decreasing $C^2$ function with $G''=G h'/(h-x)^2\le0$ and the stated calibration. The ceiling is $L$ through $c$ and equals $h(b)$ at the final point. The construction approaches the bound as closely as desired. Sharpness refers to the single endpoint constraint. More observations can tighten it.

**Narrow failures remain.** For $`0<c-t<c+t<b`$ define the continuous triangular density $\rho_t(s)=\max(1-|s-c|/t,0)/t$ and take

```math
 G(x)=1-x-\delta\int_0^x(x-s)\rho_t(s)\,ds,\qquad \delta>0 .
```

For sufficiently small $\delta$ the calibrated response stays admissible on $[0,b]$. Beyond the strip $G=1-x-\delta(x-c)$, so the endpoint changes only slightly. At $x=c$, $g=1+\delta/2$ and $T\chi=g/G+2\delta/(tg)$. The allowed additional spatial load $`Z_*/T=1/(T\chi)`$ can shrink arbitrarily close to zero. At $b=0.5,c=0.25,\delta=0.0001,t=10^{-7}$, the endpoint ceiling is about $0.999925$ while the center admits only about $0.000500$ extra spatial load, compared with $0.75$ in the square root. Time-only preparations still have $Z=0$ throughout. A lower bound on width or an independent smoothness bound would be needed for a uniform guarantee from finite precision.

## 6 · Two numerical trials

These examples use synthetic data. There is no claim that an existing material has these modes or that the quoted precision has been attained.

**A challenger that passes every linear probe at zero.** Set $a/T=1$ and equal transverse stretches. Compare $G=1-x$ with $G=1-x-0.1x^4$. Their matched preparations have identical readings. At $x=0.5$ with time gradient alone, the second gives $d_i\simeq0.58731$ and $r\simeq0.42571$. Give each blank shear the center $0.5000$, each biased shear $0.5873$ and the axial branch $0.4257$, all with absolute error $0.0005$ in **squared speed**. Using monotonicity of each odds factor gives $G$ inside $[0.4898,0.4979]$, disjoint from $r$ in $[0.4252,0.4262]$. This would exclude the selected trace law even without calibrated angles.

**A reading near the predicted maximum.** In a separate synthetic trial take the balanced null readings $d=1/2$, $r=u=1/3$, $v=1$, each with absolute squared-speed error $0.00005$. Use $A=(1-r)/(1+r)$ and the formula for $\alpha$, intersecting $v$ with the assumed causal range. The conservative propagated interval for $\alpha_0$ is inside $[0.49940,0.50045]$. If each squared time-rate ratio in the new time-only trial lies within $0.0002$ of one, the new $b$ is inside $[0.499,0.501]$. Let the new axial reading be $0.500\pm0.001$. Then

$$
 F=\frac{0.499}{0.501},\qquad L=0.8,\qquad m<0.03162,\qquad m/b<0.0634.
$$

The last ratio uses the smallest permitted $b$. The calculation propagates deterministic bounds and does not require independent noise. The stated errors would have to include preparation, model resolution and instrument effects. An unknown systematic drift can invalidate the intervals.

[Run the checks](calibration.py) with Python 3 and assertions enabled. The [transcript](calibration.txt) covers direct action derivatives and 405 reconstructions across responses, changes of strain, scales and biases. It also checks the error intervals with rational arithmetic and evaluates the smoothed extremal and the narrow failure. The continuous proofs above are separate. The experiment tests a specific matter law inside a specified geometry. Its ability to identify the law conditionally leaves open the physical origin of that law and whether any accessible system realizes it.

