# Two finite records on a gravitating grid

**Daniel John Murray · The Bounded Observer · R243 · 26 December 2026 UTC**

[Guide](README.md) · [Calculations](packets.py) · [Replay](packets.txt)

A clock can hide the change we want to detect. There is a way to compare two weak waves that removes the unknown rate of that clock. Send two independent pulses of each kind. Measure how much of one pulse is linearly independent of the other at both ends of the trial. The relative change gives the kinetic calibration of the signal, even while the grid stretches.

The same equations support an independent comparison of wave phases. One family of expansions gives a unique reading for every finite trial in the family. A different family can give exactly the same phase comparison for two different calibrations. The pulse test can tell them apart.

This paper addresses external waves and their calibration on one homogeneous solution. The last sections bound their approach to a flat basis, quantify the price in duration and precision, and give an explicit failure of the soft limit at fixed gravity. Internal exchange, nonlinear backreaction, quantization and a detector for the collision require separate work.

## 1 · An exact pulse comparison

Use the zero-tilt homogeneous blank of [the geometric reduction](Geometry.md) with the R242 clock, with zero background signal and a nonzero timelike clock. The longitudinal metric is $D(t)(dt^2-dz^2)$ and the two transverse periods have area $A(t)=R(t)^2$ per material cell. The clock satisfies $\dot Y=y/A$, $y>0$. Set $H=a+T>0$ for the sum of the material shear coefficient and tension, and take $\kappa>0$. Use the affine kinetic weight of the weak class,

```math
 B(t)=B_0[1+p(A(t)/A_0-1)],\qquad 0<p<1.
```

Here $p$ is the logarithmic derivative of $B$ with respect to area at the start of the trial. The initial squared transverse signal speed $v_0$ is a **separate measurement**. The R242 stability hypotheses imply $v_0\le p$. Contact means $v_0=p$.

At first order the raw longitudinal signal $\psi$ and invariant material twist flux $\pi$ satisfy

$$
 \partial_t(B\dot\psi)-B\partial_z^2\psi=0,\qquad
 \partial_t(A^{-1}\dot\pi)-A^{-1}\partial_z^2\pi
 +2\kappa H D A^{-2}\pi=0.
$$

The second equation follows by eliminating the two components of the translation $W=d\chi-\mathcal A$ in the transverse metric connection $\mathcal A$. In the sign convention $`\pi=A^2(dW)_{tz}/(2\kappa D)`$ the equations $AHW_t=-\partial_z\pi$, $AHW_z=-\dot\pi$ give the displayed equation directly. The clock, area, metric and transverse shape are even under material and transverse reversal. A single translation is odd. Signal stress begins at second order. Thus the blank can be used for both linear probes without omitting the metric response in $\pi$.

For either raw field $f$ take two solutions $f_1,f_2$ with the same scalar coefficients. Use matched repeated preparations or equivalent independent polarizations in the linear regime. Define

```math
 I_f(C)=\int [f_1\partial_C f_2-f_2\partial_C f_1]\,dz,\qquad
 D_f(C)=I_f(C)_{\rm end}/I_f(C)_{\rm start}.
```

The clock $C$ is spatially uniform. Integrate in a fixed longitudinal coordinate, correcting any measured proper length by $\sqrt D$. Use a finite box containing the entire causal support of both packets, periodic data, or homogeneous reflecting endpoints with vanishing boundary term. Smooth compact data supported in $|z|\le L$ require at most $|z|\le L+\tau$ for a trial of conformal duration $\tau$. The principal speed is one. To make the initial integral nonzero choose two sets of field and time-derivative data $(f,0)$ and $(0,f)$ for a nonzero smooth profile $f$.

For either equation, subtract the products of the two solutions with the opposite equations and integrate. The potential cancels. The spatial boundary term is the kinetic weight times $[f_1\partial_z f_2-f_2\partial_z f_1]$ at the ends. Hence $B I_\psi(t)$ and $A^{-1}I_\pi(t)$ are constant. If the aperture leaks, the time integral of this boundary term must be included.

Write $x=A_{\rm end}/A_0$. Since $\partial_Y=(A/y)\partial_t$, the two readings in clock time obey

$$
 \boxed{D_\psi(Y)=\frac{x}{1+p(x-1)},\quad
 D_\pi(Y)=x^2,\quad
 p=\frac{x/D_\psi(Y)-1}{x-1},\qquad x=\sqrt{D_\pi(Y)}.}
$$

The determinant here compares a pair of solutions in raw field and clock coordinates. The weighted symplectic form stays constant. No violation of conservation is involved. No absolute area scale or value of $y$ is needed. At $x=1$ the transfer is blind. The flux readout requires access to the metric twist and its normalization. Using a separately measured area to convert a raw metric component into flux means the inferred $x$ is a consistency check on that calibration.

**An arbitrary clock.** Any common smooth reparametrization with strictly positive rate multiplies both transfer readings by the same endpoint factor. A common time-dependent gain on all inputs and outputs does too, since the gain derivative cancels in $I_f$. Different constant gains on the two solutions also cancel in each transfer. Given a separate area ratio, an observer can therefore use

$$
 \boxed{\frac{D_\pi(C)}{D_\psi(C)}=x[1+p(x-1)].}
$$

This ratio alone cannot determine both $p$ and $x$. Independent gain drift in the two sectors can imitate a kinetic change. The area law predicts the full set of transfers for later intervals, with the new initial fraction $p_1=px/[1+p(x-1)]$. A transverse speed check at the first area can then test contact. If contact holds, R242 predicts $v_1=v_0D_\psi(Y)$.

For $x>1$ an absolute error $\epsilon$ in the ratio at known $x$ changes the inferred $p$ by at most $\epsilon/[x(x-1)]$. With a calibrated clock and two interval readings, the inversion increases with $x$ and decreases with $D_\psi$ when both exceed one. For $x=5/4$ and $p=1/2$, the true transfers are $25/16$ and $10/9$ respectively for twist and signal. Independent errors up to $10^{-4}$ in each enclose $p$ in $[0.49943,0.50057]$, rounded outward using the conservative area bounds in [the calculation](packets.py). These are assumed errors. The scripts supply no instrument data.

There is a finite-band version of the concavity check. At three calibrated densities $b=1/A$, the R242 joint weak test requires the reciprocal stiffness $1/g(b)$ to be concave wherever the test holds. The observable $D_\psi(Y)/v$ for transfers from a common reference is proportional to $1/g(b)$ since $B=A h$ and $v=g/h$. If the three values agree exactly, concavity forces a constant throughout their interval. Indeed any larger intermediate value makes the middle value strictly larger by a chord to the opposite endpoint. This argument does not need a limit at zero density. Constancy on that interval alone does not establish contact or constancy outside it.

## 2 · A bound on the entire expanding background

Normalize $D(0)=1$, use $R_0=\sqrt{A_0}$, and put

$$
 \Omega^2=\kappa H/A_0,\quad u=\Omega t,\quad r=R/R_0,\quad
 h=dr/du,\quad F=D/h,\quad c=y^2/(2 H A_0)>0 .
$$

Here $h$ is a radial speed, distinct from the constitutive function $h(b)$ in §1. Choose $h(0)=s$ with $`0<s\le1`$, so $F(0)=1/s$. The blank Einstein equations used here are

$$
 \ddot A=2\kappa H D,\qquad
 \dot A\left(\frac{\dot D}D+\frac{\dot A}{2A}\right)
 =\ddot A+\frac{\kappa y^2}{A}.
$$

Using $r$ as the independent variable yields

$$
 \frac{d(rh)}{dr}=F,\qquad \frac{d\log F}{dr}=\frac{c}{h^2 r^3}.
$$

Since $F$ increases, $`h=(s+\int_1^r F(a)\,da)/r`$ gives $s\le h\le F$ for $r\ge1$. The clock stress has been retained. The following upper bounds hold over $0\le t\le\tau$ with $\delta=\Omega\tau$,

```math
 F_\infty=s^{-1}\exp[c/(2s^2)],\quad
 R_*=1+\delta F_\infty,\quad
 F_*=s^{-1}\exp[c(1-R_*^{-2})/(2s^2)],\quad
 h_*=s+(F_*-s)(R_*-1)/R_* .
```

First integrate the logarithmic inequality with $h\ge s$. Integrating the resulting speed bound gives $1+su\le r\le1+F_\infty u$. Substituting the upper radius back into the first integral gives $`F\le F_*`$ and then $`h\le h_*`$. These bounds also prevent finite-time breakdown of this expanding blank for $t\ge0$. They say nothing about large nonblank perturbations.

The clock supplies $`\tau=\int A\,dY/y`$ exactly in these conventions. Ignoring the area drift gives $\tau_c=A_0\Delta Y/y$ with

$$
 1+s\delta\le\tau/\tau_c\le1+F_\infty\delta .
$$

This follows by integrating $1/r^2$ between the two radius envelopes. A carrier with $K=k\tau$ for $k>0$ incurs an error of at least $K s\delta/(1+s\delta)$ in its phase if $\tau_c$ replaces $\tau$.

**Two stages in the same expanding background.** Reserve a finite change of area for calibration, then use a short region near the end for a local wave comparison. Every $x>1$ is attained by $\delta\le(\sqrt{x}-1)/s$. At that point rescale the two longitudinal coordinates by $\sqrt{D_{\rm end}}$. The same equations apply with $s_1=\sqrt{h/F}\le1$, $c_1=c/(xD_{\rm end})>0$ and $\Omega_1=\Omega/\sqrt x$. The clock has never been switched off. Linear probes can be compared on separated regions of the homogeneous blank. At finite probe strength one must also control their stress, residual waves, preparation and readout. A usable calibration history still requires communication to the receiver.

## 3 · A comparison of phases independent of the pulse inversion

Write $`q_s=\sqrt B\,\psi`$ and $q_r=\pi/\sqrt{AH}$ for the canonical signal and twist. Set

$$
 J=D/r^2,\quad G=h^2/r^2,\quad z_c=G/J=h/F,\qquad
 b_p=\frac{p r^2}{1+p(r^2-1)} .
$$

Here $z_c$ is the squared radius gradient divided by $\kappa H$. It is unrelated to the spatial coordinate $z$. Substituting in the raw wave equations gives, for a longitudinal Fourier mode,

$$
 \ddot q_i+(k^2+\Omega^2 V_i)q_i=0,\qquad
 V_s=-S_p,\quad S_p=J b_p-G b_p^2,\qquad
 V_r=3(J-G).
$$

For example $\dot{\sqrt B}/\sqrt B=b_p\dot R/R$ and $V_s=-\ddot{\sqrt B}/(\Omega^2\sqrt B)$. Both $S_p$ and $V_r$ are nonnegative. At the initial time $-V_s-p^2V_r/3=p(1-p)$. This is the classical coefficient in R242.

For each species use two real solutions with initial pairs $(q,\dot q/k)=(1,0),(0,1)$. Define the continuous phase and norm by $q-i\dot q/k=n e^{i\theta}$, starting at $0,-\pi/2$ respectively. The phase comparison requires **canonical** data at both endpoints. These can be calibrated independently, or constructed in the ideal linear experiment from a raw pair of nonzero integrated Wronskian. For example $B(t)/B_0=I_\psi(0)/I_\psi(t)$ in conformal time. Its slope also enters $\dot q_s$. The two raw solutions may be linearly recombined after reconstruction. Inferring this weight using the same pulses means the phase and transfer tests share data. An assumed value of $p$ used to process raw measurements would compromise an independent determination.

Put $\ell=\Omega^2\tau/k=\delta^2/K$. Observe the sum of the two twist minus signal angles,

$$
 L(p)=\frac1\ell\sum_{j=1}^2[\theta_{rj}(\tau)-\theta_{sj}(\tau)].
$$

The common rapid phase cancels, but phase wrapping must still be controlled. A small value of $\ell$ demands precision. The equation for either phase is

$$
 \dot\theta=k+\frac{\Omega^2 V_i}{k}\cos^2\theta .
$$

Thus $\ell(C_s+C_r)<\pi$ suffices to read each relative phase on its principal branch if $|V_i|\le C_i$. The actual duration still sets the scale of $L$.

### An exact selection theorem at finite frequency and duration

Take the background as measured and fixed when varying $p$. All members of this weak class have the same blank stress. Differentiate the signal equation with respect to $p$. The derivative of $`q\,\partial_p\dot q-\dot q\,\partial_p q`$ in time is $\Omega^2(\partial_p S_p)q^2$, and its initial value is zero. Differentiating the endpoint angle then gives

```math
 \boxed{L'(p)=\frac1\tau\int_0^\tau
 \partial_p S_p\sum_{j=1}^2\frac{q_{sj}(t)^2}{n_{sj}(\tau)^2}\,dt,\qquad
 \partial_p S_p=\frac{r^2 J(1-2z_c b_p)}{[1+p(r^2-1)]^2}.}
```

The signal solutions cannot vanish simultaneously because their Wronskian is nonzero. If $z_c<1/2$ throughout the interval, the comparison selects at most one $p$ at **any** positive frequency. If $z_c>1/2$ throughout, the derivative is positive at $p=0$ and negative at $p=1$ by continuous extension. There is an interior maximum and distinct interior values with identical readings. The ambiguity applies to this phase statistic. The two transfers of §1 remain decisive as long as $x\ne1$.

Define $`J_*=h_*F_*`$, $`G_*=h_*^2`$, $`C_s=J_*`$ and $`C_r=3(J_*-s^2/R_*^2)`$. They bound the respective potentials since $0\le G\le J$. Both squared norms and the squared singular values of the canonical transfer matrix are between $e^{-X_i}$ and $e^{X_i}$ with $X_i=C_i\ell$. Indeed $|d(n^2)/dt|\le\Omega^2 |V_i|n^2/k$ for every initial direction. The squared norm of the first row is therefore at least $e^{-X_i}$. For $`s h_*<1/2`$,

```math
 L'(p)\ge m=\frac{1-2s h_*}{R_*^4}\exp(-2X_s)>0.
```

This uses $`z_c\le s h_*`$, $`J\ge 1/R_*^2`$ and $`r^2/[1+p(r^2-1)]^2\ge1/R_*^2`$. An absolute phase error $\epsilon$ on each of four unwrapped endpoint angles gives an error at most $4\epsilon/(\ell m)$ in the inferred $p$ when the background, clock and launch are exact.

### A finite counterexample certified without integration

Let $`E_J=\max(J_*-1,1-R_*^{-2})`$ and $`E_G=\max(G_*-s^2,s^2(1-R_*^{-2}))`$. Then

```math
 |L(p)-[p(1-p s^2)+3(1-s^2)]|
 \le 4(E_J+E_G)+(R_*^2-1)(J_*+2G_*)/4
 +\sum_{i=s,r} C_i\min(1,X_i).
```

For the first two terms, bound $J,G$ relative to their initial values and use $`|b_p-p|\le(R_*^2-1)/4`$. For the last term note that $\theta_{i1}-\theta_{i2}$ starts at $\pi/2$ and differs from it by at most $X_i$. Thus the sum of the two squared cosines differs from one by at most $\min(1,X_i)$. Integrate the phase equation.

Take $c=1/8$, $\delta=10^{-4}$ and $K=32$. The rational part of [the script](packets.py) bounds positive exponentials above by $1/(1-x)$ for exponent $0\le x<1$ and negative exponentials below by $1-x$. The resulting inequalities give

* At $s=1/2$ the slope exceeds $0.49$. The readings at $p=1/2$ and $p=3/8$ differ by more than $0.0865$ after normalization. The actual difference of summed angles is only about $3.05\times10^{-11}$ radians in the numerical example. Ignoring clock drift in a single carrier costs about $0.0016$ radians.
* At $s=1$ the full error relative to the initial expression is below $0.00187$. The readings at $3/5$ and $13/20$ lie strictly on opposite sides of the reading at $3/8$. Continuity proves an exact second fit in that open interval. The numerical estimate is $0.6249594$.

These are properties of the model and its assumed precision. Mathematically distinguishable signals may still fall far below the available measurement sensitivity.

## 4 · Uniform bounds for packets and local derivatives

The previous section compares phases. A collision also uses wave normalizations and derivatives. For every Fourier component with $`|k|\ge k_*>0`$ define the transfer norm on $(|k|q,\dot q)$. Free propagation is an orthogonal rotation. In its rotating frame the correction to the generator has norm at most $\Omega^2 C_i/|k|$. Iteration of the integral equation gives

```math
 \|M_i-M_{\rm free}\|\le e^{x_i}-1,\qquad
 x_i=C_i\Omega^2\tau/k_* .
```

The same bound applies in the quadratic packet norm by integrating over wave numbers. It holds for every subinterval, with either endpoint used as the launch. The negative-frequency component relative to the chosen flat basis has magnitude at most $\sinh(x_i/2)$. To see this, the real transfer has determinant one, hence singular values $a,a^{-1}$ with $1\le a\le e^{x_i/2}$ by §3. Rotations in the singular value decomposition only change phases in the positive and negative frequency basis. The diagonal stretch gives mixing magnitude $(a-a^{-1})/2$.

Readout of local fields in conformal components uses

$$
 \sqrt B(\dot\psi,\partial_z\psi)=
 (\dot q_s-b_p\dot R q_s/R,\partial_z q_s),\qquad
 \sqrt{AH}(W_t,W_z)=-(\partial_z q_r,\dot q_r+\dot R q_r/R).
$$

Matching the rod to a flat translation requires the exchange of the two derivative components and the displayed sign. This acts by a chirality-dependent sign on a massless travelling wave. Since $`\dot R/R\le\Omega h_*`$, the error relative to the corresponding flat derivatives per unit initial norm is at most

```math
 e^{x_i}-1+\frac{\Omega h_*}{k_*}e^{x_i}.
```

These compare normalized components. Conversion to local orthonormal frame components also requires the measured lapse $D$. Freezing that lapse adds a coefficient error of order $\delta$ over short intervals at fixed $s,c$.

**Compact packets.** A compact spatial launch cannot have an exact frequency cutoff. For the remaining $`|k|<k_*`$ use $`(k_*q,\dot q)`$ and let $`N=1+k_*\tau`$. Free transfer has norm at most $N$ in these coordinates. More explicitly the diagonal entries are $\cos(|k|t)$, and the two off-diagonal absolute values are at most $`k_*t`$ by $|\sin x|\le |x|$. Iteration using this free propagator bounds the full norm by $N e^{N x_i}$. For the derivative error use the free propagator once more in the norm of $(|k|q,\dot q)$. An impulse in the time derivative has unit gain in that norm even as $k$ tends to zero. The integrated source from the potential therefore contributes at most $x_i N e^{N x_i}$ per unit initial norm. Including the conversion to physical derivatives gives the bound

```math
 \left(x_i+\frac{\Omega h_*}{k_*}\right)N e^{N x_i}.
```

Combining the estimates with initial norm squared $`\int [\max(k_*^2,k^2)|q_k|^2+|\dot q_k|^2]\,dk`$ controls the physical derivatives of finite packets. This low-frequency norm includes field amplitude and remains meaningful at zero frequency. It does not assert a uniform particle interpretation at zero frequency.

## 5 · Which order of limits works?

Choose fixed $A_0,H,p,s,c$ with $p$ in the interior and $c>0$. Use a family of decreasing positive $\kappa$. Take $`k_*=\sqrt H\,\epsilon`$, $`k_*\tau=\epsilon^{-n}`$ and $`\Omega=\sqrt H\,\epsilon^m`$ with $n>0$. Then

```math
 \delta=\epsilon^{m-1-n},\quad
 \Omega/k_*=\epsilon^{m-1},\quad
 \ell_*=\Omega^2\tau/k_*=\epsilon^{2m-2-n}.
```

At $m>1+n$ the interval contains increasingly many wave periods while fractional radius drift tends to zero. The physical scalar clock still has nonzero initial stress fixed relative to the material. Gravity weakens in this family. For bounded multiples of $`k_*`$ the first nonzero transverse signal scale $2\pi\sqrt{v_0}/R_0$ at positive speed stays above the packet frequencies. The comparison of external axial probes alone puts no bound on virtual transverse modes.

For $m>5+n$ even the compact-packet derivative error and coefficient drift are $o(\epsilon^4)$. Indeed $N=1+\epsilon^{-n}$, so $N x_i=O(\epsilon^{2m-2-2n})$. The other derivative term is of order $\epsilon^{m-1-n}$. For example $m=7,n=1$ gives radius drift $O(\epsilon^5)$, band transfer $O(\epsilon^{11})$ and compact derivative error $O(\epsilon^5)$. The signal calibration from the earlier fixed area change in §2 avoids dividing by a vanishing area difference during the collision itself.

The benchmark $\epsilon^4$ is the order of the square root of the R242 flat selected probability for two incident momenta proportional to $`k_*`$. This is a comparison of scales only. Bounds on linear external solutions do not bound the complete amplitude error. Such an inference would require estimates for the interaction kernel, gravitational exchange, near-collinear propagation, the limiting process and detector response. A family of weaker gravitational couplings is also different from going to lower energy in one fixed theory.

### Explicit failure at fixed gravity

Hold the nonzero background and $\tau$ fixed and lower $k$. Put

```math
 b_*=\frac{p R_*^2}{1+p(R_*^2-1)},\qquad
 \eta^2=\frac{p(1-b_*)}{2R_*^2}>0 .
```

Since $S_p\ge J b_p(1-b_p)\ge2\eta^2$, if $`0<k<\Omega\eta`$ the first real signal launch satisfies $\ddot q\ge\Omega^2\eta^2 q$ while positive. Starting at $(1,0)$ it stays positive by convexity and dominates $\cosh(\Omega\eta t)$ by the positive integral kernel. Consequently

```math
 \|M_s\|\ge \frac{\Omega\eta}{k}\sinh(\delta\eta)=L_* .
```

The divergence is in the norm of the flat frequency basis. When $`L_*>1`$ the mixing magnitude is at least $`(L_*-1/L_*)/2`$. This does not imply divergent raw fields or establish production of physical particles in a time-dependent vacuum. At $s=p=1/2$, $c=1/8$, $\delta=0.3$, $K=10^{-4}$ the lower bound on mixing exceeds $8.65$. A long train at fixed gravitational coupling has the additional obstruction $r(\tau)\ge1+s\delta$.

The finite pulse determination, restricted phase comparison and external packet estimates are available on one gravitating solution. An exactly flat low-energy collision cannot be inferred by softening the external waves at fixed gravitational strength on that solution.

[Calculation record](packets.txt) · [Source](packets.py)

The numerical checks evolve the original signal and flux equations separately from the dimensionless phase system. They include finite sine packets, common gain and clock changes, sensitivity derivatives and a soft mode. The rational certificates use the analytical enclosures without relying on numerical time integration. The reported evolution values are conventional floating-point estimates.
