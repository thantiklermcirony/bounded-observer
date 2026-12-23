# Gravity distinguishes the two preparations at the first time derivative

**R61 · Classical Einstein evolution**  
[Matched initial data](../../R60/Reserve/README.md) · [Torus geometry](../../R60/Constraint/Counterbranch.md) · [Pulse profile](../../R60/Constraint/Isolated.md) · [Rational checks](check.py) · [Output](results.txt) · [Lean](Unmask.lean) · [Compiler log](Lean-log.txt)

On the R60 slice the two preparations have the same geometry, the same total stress tensor and the same massive particle current everywhere. One contains an outgoing massless scalar wave. The other stores its energy in the velocity distribution of 19 dust streams.

**If the wave and streams then propagate freely, the first normal derivative of spacetime scalar curvature differs on an open set.** This holds for every nonnegative time pulse in the R60 two-cube construction. For a narrower family of pulses we can name a place and give a margin. At distance $0.80$ from the center of a cube face along its outward normal, full wave minus absent wave satisfies
$$
 \Delta n(\mathcal R)<-83\lambda .
$$
The margin holds for pulse delays in $[0.09,0.11]$ and expansion of operator norm at most $10^{-3}$ in the original chart units. The latter holds on sufficiently late members of the torus family. At $\lambda=1/160000$ this separates the derivatives by more than $0.00051875$. Time and distance here use the units of the original unit cube.

The reason is a restriction on how the particles transport stress. With exactly two moving speeds, fixing the energy flux and the number flux also fixes a particular third velocity moment. A scalar field generally evolves its pressure differently. A local curvature derivative detects the discrepancy even when the initial stress is matched exactly.

## 1. Comparison and observable

Use signature $(-+++)$ and $8\pi G=1$. Compare smooth classical developments in Gaussian normal time from the common initial slice, before any caustics. Assume independent geodesic dust streams conserving particle number, a minimally coupled free massless scalar, and the same freely evolving background matter on each side. Only the equations at the slice are needed. No common past preparation or instantaneous conversion is assumed.

Write $n$ for the future normal, $\Theta=\mathcal L_n\gamma/2$, $`\theta=\mathrm{tr}\,\Theta`$ and use a spatial orthonormal frame parallel along the normal geodesics. A dot is a normal derivative in that frame. Write $D$ for the spatial covariant derivative. With $\rho=T_{nn}$, physical flux $F_i=-T_{ni}$ and spatial stress $S$, conservation gives

```math
 \dot\rho=-\mathrm{div}\, F-\theta\rho-\Theta:S .
```

Use $\Delta$ for the full wave preparation minus zero wave. Since $\rho,F,S$ agree as fields on the entire slice, $\Delta\dot\rho=0$. Einstein's equation gives the directly geometric identities

```math
 \mathcal R=\rho-\mathrm{tr}\,S,\qquad
 \Delta\dot{\mathcal R}=-\Delta\mathrm{tr}\,\dot S,\qquad
 \Delta \dot{\mathrm{Ric}}_{nn}=\tfrac12\Delta\mathrm{tr}\,\dot S .
 \tag{1}
```

Here $\mathcal R$ is **four-dimensional** scalar curvature. The normal is fixed by the comparison slice. The common intrinsic geometry and expansion fix all tangential and mixed curvature projections by Gauss and Codazzi. The equal Ricci tensors then fix the remaining tidal projection. Thus even the initial full spacetime curvature agrees. Equation (1) is the first derivative at which it can differ.

Along the corresponding freely falling observers, the curvature difference after proper time $s$ is $s\Delta\dot{\mathcal R}+o(s)$. Equivalently the geodesic expansion satisfies $`\dot\theta=-|\Theta|^2-\mathrm{Ric}_{nn}`$. The tidal equation gives equal initial $\dot\Theta$, so $\Delta\ddot\theta=\Delta\dot{\mathcal R}/2$. These are local statements with no claim about the precision of an actual instrument.

## 2. The forced dust moment

Use scalar data $a=n\phi$ and $b=D\phi$ for the full wave. Its normal energy, physical flux and stress are
$$
 \rho_\phi=(a^2+|b|^2)/2,\qquad F_\phi=-ab,\qquad
 S_\phi=bb^T+(a^2-|b|^2)I/2 .
$$
In the matched family the dust densities in normal energy units are $W_i(c)=W_i(0)-c^2 d_i$, $0\le c\le1$. The signed difference $d_i=W_i(0)-W_i(1)$ is the dust removed upon adding the full wave. Individual physical weights are nonnegative. The exact right inverse of the [R60 reserve](../../R60/Reserve/README.md) gives, at every point,
$$
 \sum d_i=\rho_\phi,\quad \sum d_i w_i=-ab,\quad
 \sum d_i w_i w_i^T=S_\phi,\quad \sum d_i r_i w_i=0,\qquad
 \sum |d_i|\le109\rho_\phi ,
$$
where $w_i$ are the physical velocities and $r_i=\sqrt{1-|w_i|^2}$. The fourth relation uses the **spatial** part of the number current. Equality of particle counts alone would not imply it.

For a stream of energy $W$ and velocity $w$ the geodesic equation in this frame is
$$
 \dot w+D_w w=-\Theta w+\Theta(w,w) w.
$$
This follows by projecting the derivative of $(n+w)/\sqrt{1-|w|^2}$ first onto the normal and then onto the spatial frame. Differentiate $W|w|^2$ using this equation and energy conservation. Summing with the indicated signs gives the stress-trace derivative of the removed dust,

```math
 \mathrm{tr}\,\dot S_d=-\mathrm{div}\, Q-\theta\mathrm{tr}\,S_\phi
       -2\Theta:S_\phi+\Theta:C,\quad
 Q=\sum d_i|w_i|^2w_i,\qquad C=\sum d_i|w_i|^2 w_i w_i^T.
```

This calculation includes spatial variation of the velocities, frame and weights. The signed derivative represents a difference of dust derivatives at the initial slice, where both metrics and connections agree.

For nonstationary streams $r_i$ takes just the values $4/5$ and $7/25$. Therefore
$$
 |w_i|^2w_i=\left(\frac{153}{125}-\frac{27}{25}r_i\right)w_i
$$
also for streams at rest. The number-current match forces
$$
 Q=-\kappa ab,\qquad \kappa=153/125 .
 \tag{2}
$$
This identity is independent of the choice of angular directions and right inverse. For any two distinct nonzero subluminal speeds, the same argument gives $\kappa=1+r_{\rm slow}r_{\rm fast}>1$. Additional speeds can remove this restriction.

The scalar equations give $`\dot a=\mathrm{div}\, b-\theta a`$ and $\dot b=Da-\Theta b$. Using $`\mathrm{tr}\,S_\phi=(3a^2-|b|^2)/2`$, subtract the signed dust derivative from the scalar derivative. All common matter cancels. The result is exact,

```math
 \boxed{\displaystyle
 -\Delta\dot{\mathcal R}
 =(3-\kappa)a\,\mathrm{div}\, b
 -(1+\kappa)b\cdot Da+E,\qquad
 E=3\Theta(b,b)-\tfrac12\theta(a^2+3|b|^2)-\Theta:C .}
 \tag{3}
```

For any two amplitudes $c_2,c_1$ the difference in this derivative is $(c_2^2-c_1^2)$ times the displayed full contrast. This follows from linearity of the initial dust derivative in the densities at fixed initial velocities, and quadratic scaling of the scalar stress derivative. Hence, in the calibrated one-parameter family, one nonzero contrast suffices in principle to recover $c^2$ from the derivative relative to the known zero-wave value. It cannot recover the sign of the scalar.

## 3. A specified event with a certified signal

The common spatial geometry is $\gamma=\psi^4\delta$ with $1\le\psi<1.02$. The scalar data are $`a=\sqrt\lambda\,\psi^{-6}v`$ and $`b=\sqrt\lambda\,\psi^{-2}\nabla u`$ in orthonormal components. On a neighborhood of the normal ray through the center of a positive cube face, let $d$ be the outward Cartesian distance from the face. Throughout the segments used below the entire backward cone of radius $1/4$, enlarged by the $0.01$ mollifier radius, lies in the planar region and misses the other cube. Thus the spatial profile $h$ is locally a function of $d$ alone. Write $p(-r)$ for the nonnegative time density of integral one at delay $`0<r<1/4`$. The one-dimensional free wave formula from the [smooth profile](../../R60/Constraint/Isolated.md) gives

```math
 U=u'=\tfrac12\int p(-r)[h'(d+r)+h'(d-r)]\,dr,\qquad
 v=\tfrac12\int p(-r)[h'(d+r)-h'(d-r)]\,dr .
 \tag{4}
```

Primes differentiate the chart coordinate $d$, not proper distance in the adjusted metric.

Inside the transition the unsmoothed slope at $d=0.80+s$ is $-6(0.19^2-s^2)/0.38^3$. It is even about $0.80$, as is its convolution with the symmetric mollifier. At $d=0.80$, $v=0$. If $0.09\le r\le0.11$, the largest argument offset after smoothing is $0.12$, within the cubic. We have

```math
 2.37<-U<4,\qquad
 v'=\frac{12}{0.38^3}\int r p(-r)\,dr>19.67 .
```

In particular $a=0$ and $b\cdot Da=\lambda\psi^{-10}Uv'$ exactly, independent of all derivatives of $\psi$.

For $`\delta=\sup\|\Theta\|_{\rm op}`$, whenever $|v|\le |U|$ we have $a^2,|b|^2,\rho_\phi\le\lambda U^2$. The three terms of $E$ have bounds $3,6,109$ times $\delta\lambda U^2$ respectively. Thus
$$
 \frac{-\Delta\dot{\mathcal R}}{\lambda}
 \ \ge\ \frac{(1+\kappa)(2.37)(19.67)}{1.02^{10}}-118(16)\delta
 \ >83\qquad(\delta\le10^{-3}).
 \tag{5}
$$
The [torus construction](../../R60/Constraint/Counterbranch.md) has $\theta=\theta_0+3k$, $\sup k=O(1/\tau)$, with $\theta_0\to0$ and $`|\sigma|_\gamma\le|\sigma_0|\le\sqrt{2/3}\,\theta_0`$. Hence the expansion hypothesis holds eventually at each admissible fixed strength. The strict inequality persists on a neighborhood. For a calibrated full versus zero comparison, absolute derivative error less than $83\lambda/2$ suffices for a midpoint decision, assuming the two template values known.

## 4. Every allowed nonnegative pulse is exposed somewhere

This second proof works without assuming small expansion or choosing the time density. Let $d_0$ be $0.99$ plus the supremum of the projected mollifier support in the outward direction. Then $h'=0$ at and beyond $d_0$, and $h'<0$ on $(d_0-1/4,d_0)$. Indeed every shifted argument there is above $0.61$ and a positive fraction samples below $0.99$. In (4) take $x=d-d_0\in[0,1/4]$. Only the left argument contributes. Consequently
$$
 v=-U,\qquad U(0)<0,\qquad U(1/4)=0
$$
where arguments now denote $x$. The first identity holds across the outgoing segment. No division by $U$ is needed.

Write $\ell=\psi'/\psi$. The conformal divergence $`\mathrm{div}\, b=\sqrt\lambda\,\psi^{-6}(\psi^2 U)'`$ and the gradient of $a$ give

```math
 \frac{\psi^{10}}{\lambda}a\mathrm{div}\,b=-UU'-2\ell U^2,\qquad
 \frac{\psi^{10}}{\lambda}b\cdot Da=-UU'+6\ell U^2 .
```

The metric need not be planar. Put $\eta=\kappa-1=28/125$, $q=(12+4\kappa)/\eta=528/7$ and $`F_*=\psi^{-q}U^2`$. Equation (3) becomes

```math
 Y=\frac{\psi^{10-q}}{\lambda}\Delta\dot{\mathcal R}
    =-\eta F_*'-\frac{\psi^{10-q}}{\lambda}E,\qquad
 \left|\frac{\psi^{10-q}}{\lambda}E\right|\le145\delta F_* .
```

The exponent cancels all metric gradients and $118(1.02)^{10}<145$. Set $A=145\delta/\eta$, $`G=e^{Ax}F_*`$. Then $e^{Ax}Y\ge-\eta G'$. Since $G(0)>0$ and $G(1/4)=0$, the mean value theorem supplies an interior point where
$$
 \Delta\dot{\mathcal R}\ge
 4\lambda\eta e^{-A/4}\psi(0)^{-q}U(0)^2>0 .
 \tag{6}
$$
We used $\psi^{q-10}\ge1$. No uniform lower bound on $|U(0)|$ over the time pulses is asserted. For the specified delays of §3 the derivative contrast therefore has **both signs** across the same face.

## 5. Scope and checks

This proves immediate separation for the freely propagating matched family. The scalar, dust and Einstein equations are inputs. Only the local derivative is required, conditional on smooth classical evolution. The proof neither continues dust through singularities nor constructs a dynamical device converting one preparation into the other. Coupled sources could change the derivative. More velocity shells or a freely variable number flux could change (2). No theorem about all possible reserves or quantum gravity follows.

Run `python check.py` with standard Python 3 and assertions enabled. It reconstructs the fixed velocity matrix and right inverse by rational elimination, checks all three traced third-moment rows and verifies the bounds. Run `lean -DwarningAsError=true Unmask.lean` with Mathlib. The six statements cover the two-shell identity, derivative algebra, conformal factor cancellation, integrating-factor inequality, mean value step and numerical midpoint implication. The geometric equations, estimates for the pulse and interpretation are written arguments.
