# Can pressure give the answer away?

**Daniel John Murray · Bounded Observer · R185 · A stronger endpoint test**

[Guide](README.md) · [Label test](Forget.md) · [Original pair](Return.md) · [Checks](plateau.py) · [Transcript](plateau.txt)

Equal energy at one instant can conceal unequal pressure. In the three-power example, the slope of the energy gap already reveals which alternative was used. Here we ask for equality of the entire homogeneous energy function in open intervals around **both** readings. This makes the pressure and every finite scale derivative identical there.

**Result.** Two conserved-charge alternatives can satisfy this stronger requirement and still develop a maximally entangling phase in the reduced model. For the very same parameters, the pure-preparation mean-source rule can distinguish two ensembles giving the same density matrix with trace distance greater than 0.28. There is no detuning counterterm. The construction needs a smooth constitutive law with a nonanalytic feature, very large phase accumulation and prescribed local gates on the logical factors.

## 1. A feature in a density law

In units set by a fixed density and energy density, a homogeneous shift mode with charge number $n>0$ has energy $g a^3\rho(n/a^3)$. Choose units so one quantum of charge in the reference cell has unit density. The law is a function of the mode's own charge **density**. It does not take the scale as a separate argument. As usual $g$ includes the reference volume. Put

```math
 z(x)=1-4(x-11/2)^2,\qquad B(x)=
 \begin{cases}e^{-1/z(x)}&z(x)>0,\\0&z(x)\le0,\end{cases}
```

$$
 \rho_Y(x)=x^{3/2},\qquad \rho_X(x)=x^{3/2}+10^{-3} B(x).
$$
The feature is supported on $[5,6]$. Exponential decay beats each inverse power of $z$, so all derivatives vanish at both edges. It would be impossible for a nonzero real analytic difference on a connected interval to vanish on an open piece. The example intentionally uses smooth functions.

These density functions have positive first and second derivatives and $`0<x\rho''/\rho'<1`$ on $x>0$. On the support, $|z'|\le4$ and $|z''|=8$. Using $\max_{t>0} t^j e^{-t}=(j/e)^j$ gives $|B'|<3$, $|B''|<130$. The unperturbed second derivative exceeds $0.3$, and $`\rho'_Y-x\rho''_Y`$ exceeds $1.5$ there. These margins suffice. A homogeneous kinetic action exists by Legendre duality. In dimensionless conjugate units set $v=\rho'(x)$ and $P(v)=xv-\rho(x)$, so $P'(v)=x$ and $P''(v)>0$. The pressure is proportional to $x\rho'-\rho$, with derivative relative to energy density $x\rho''/\rho'$. This checks the single-mode equation of state on the occupied branch. It gives no microscopic derivation of the feature.

## 2. Exchange two equal-charge groups

For each species use six modes with charge lists

```math
 A=(2,2,2,2,2,2),\qquad B_*=(7,1,1,1,1,1).
```

Both sums equal twelve. Code zero puts $A$ in species X and $`B_*`$ in Y. Code one swaps the lists. The baseline terms sum to the same value for both. Throughout $3/4\le a\le9/4$, every charge other than seven has density below five. The seven in X samples the feature only for

```math
 (7/6)^{1/3}<a<(7/5)^{1/3}.
```

This is strictly inside the free interval. For two registers and $l$ ones, $M_l=g(q+l d)/a$, where
$$
 q=2(6\cdot2^{3/2}+5+7^{3/2})/\sqrt a,\qquad d=10^{-3}a^4 B(7/a^3).
$$
The free energy operator is exactly scalar on the code throughout both control windows and in neighborhoods of their joins with the free interval. All derivatives of the bare homogeneous stress agree there. The charge lists themselves remain distinguishable. An observer who can inspect the modes has more information than the total stress supplies.

## 3. One calibration, two different tests

For a real argument $s\in[0,2]$ set

```math
 \Phi(s)=\lambda\int_1^2\sqrt{q+s d}\,da,\quad
 A(s)=-\Phi''(s)=\frac{\lambda}{4}\int_1^2\frac{d^2}{(q+s d)^{3/2}}\,da>0 .
```

The mixed phase is

```math
 \Delta=2\Phi(1)-\Phi(0)-\Phi(2)=\int_0^1\int_0^1 A(u+v)\,du\,dv .
```

This is strictly positive and linear in the adjustable scale $\lambda$. Choose it once so $\Delta=\pi$. The output on the plus pair is maximally entangled by [Return §3](Return.md). The two local phases can be removed by calibrated diagonal rotations, or one can estimate the transverse lengths of Return §4. The ideal phase-corrected sign test wins with certainty. The mean-source model preserves separability. The pulse formula of [Readout](Readout.md) applies using $q$ in place of $q_0$ and no detuning term. A phase-corrected equatorial observable is a Hermitian involution, so the pointer construction still applies. These are first-order branch statements. The numerical transfer bounds in [Ports](Ports.md) concern the original parameter set only.

For the separate label test hold the second bit at zero. In [Forget §4](Forget.md) replace the two populations by $p$ and $1-p$, keeping opposite signs of the off-diagonal amplitude. The two pure branches in the mean-source calculation accumulate relative phase angles $-\Phi'(p)$ and $-\Phi'(1-p)$. Their unsigned difference on $0\le p\le1/2$ is

```math
 J(p)=\int_p^{1-p} A(s)\,ds .
```

On the free interval $q>12$ and $0\le d/q<0.01$, so $A(2)\ge(1.02)^{-3/2} A(0)>0.95 A(0)$. Consequently $J(1/5)\ge0.6 A(2)>\pi/2$, since $A(0)\ge\Delta=\pi$. The function decreases strictly and continuously to zero. There is exactly one $p\in(1/5,1/2)$ with $J(p)=\pi/2$. Averaging the two evolved pure states gives trace distance
$$
 \sqrt{p(1-p)}\sin(\pi/4)>0.28
$$
from the basis ensemble. The density matrix and all initial homogeneous free stress derivatives agree, even conditional on the pure branch for the stress. A classical source coupled to a hidden preparation can still distinguish the alternatives **later**, inside the feature. The result strengthens the endpoint comparison while leaving the physical completeness assumption open.

## 4. Cost of the stronger test

[Replay](plateau.txt) gives $`\lambda\approx1.02605\,10^{12}`$, a local phase around $1.18$ million radians, $p\approx0.250001$ and distance about $0.30619$. The proof uses existence and positivity. The numerical values illustrate the tuning cost. A rounded value of the local phase is inadequate to calibrate the measurement axes. The calculation assumes exact logical control, a common homogeneous scale and a freely chosen coupling. No physical apparatus, natural abundance of these modes, or spatial locality of the gates follows. Here the point is to test an explanation of the effect. A difference of initial or final homogeneous pressure is unnecessary.
