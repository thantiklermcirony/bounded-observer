# A reflected wave exposes the two signs in transverse stress

**R51 · Classical countertest on a prescribed expanding geometry**  
[Independent propagation check](check.py) · [Results](results.txt)

In the six-field example from R50, four choices of polarization gave the same electromagnetic stress everywhere. Introduce a homogeneous Maxwell coefficient $Q>0$ and conductivity $\kappa>0$. The **entire stress histories coincide exactly if and only if $Q'+\kappa=0$** for these signals. The detector can keep both signs even when that equality fails.

There is a way to see the difference in one pass. Apply the mismatch only between the two measurements. One outgoing component then meets a later incoming pulse. The energy and longitudinal flux in the central region are the same for all four messages. **The difference of the two transverse pressures measures the product of the two bits.** A zero-integral mismatch can erase this late effect while leaving a detectable earlier change in stress.

These statements concern the electromagnetic contribution on a prescribed metric. A common self-consistent metric with different matter stresses would require a separate analysis.

## 1. Fields and the two propagation directions

Use conformal time $s$, an expanding scale $b(s)$ and a spatial torus of period $2\pi$. A prime is a conformal derivative. Use the convention $\mathbf E_i=F_{0i}$, $\mathbf B=\nabla\times\mathbf A$. Take the same prescribed $C^1$ positive $Q$ and continuous positive $\kappa$ for all preparations. The equations are
$$
 (Q\mathbf E)'=-Q\nabla\times\mathbf B-\kappa\mathbf E,\qquad
 \mathbf B'=\nabla\times\mathbf E,\qquad f=(Q'+\kappa)/Q .
$$
The five uncoded fields are identical across all preparations. They are independent species, so their stresses add and cancel in comparisons. Take the coded field transverse to the $x$ axis with dependence only on $s,x$. Put $V=1200/R^2$, $R=1/2$, and use two-vectors $u,h$ with indices $y,z$,
$$
 \mathbf E=V(0,u_y,u_z),\qquad \mathbf B=V(0,-h_z,h_y).
$$
Both divergence constraints hold. Initially $u=h=P(x)$, where $P$ is the unit polarization below. The equations give $u_s=h_x-fu$ and $h_s=u_x$. Thus with $p=(u+h)/2$ and $q=(u-h)/2$,

```math
 (\partial_s-\partial_x)p=-f(p+q)/2,\qquad
 (\partial_s+\partial_x)q=-f(p+q)/2,\qquad (p,q)|_{s=0}=(P,0).
 \tag{1}
```

For $f=0$ the solution is $p=P(x+s)$, $q=0$. When a pure incoming field first encounters a mismatch, its opposite-direction amplitude has source $-fp/2$.

Write $T$ for the conformal Maxwell stress, with the common metric conversion suppressed. For an orthonormal physical frame the components below all acquire the same positive conformal conversion. In units of $QV^2$ the energy, lowered mixed component and transverse stresses are
$$
 \frac{(T_{00},T_{0x})}{QV^2}
  = (|p|^2+|q|^2,\ |p|^2-|q|^2),\qquad
 \frac{T_{zz}-T_{yy}}{QV^2}=4(p_yq_y-p_zq_z),\qquad
 \frac{T_{yz}}{QV^2}=-2(p_yq_z+p_zq_y).
 \tag{2}
$$
In particular $T_{xx}=T_{00}$, and the contravariant flux has the opposite sign to $T_{0x}$. The local energy budget follows by differentiating $T_{00}=QV^2(|u|^2+|h|^2)/2$,
$$
 \partial_s T_{00}-\partial_x T_{0x}
 =-\kappa V^2|u|^2+\tfrac12 Q' V^2(|h|^2-|u|^2).
$$
The first term pays the assumed Ohmic heat. The second is exchange with the changing coefficient. At matching, $|u|=|h|=1$ and heat remains positive.

## 2. Which signals are compared

Use the periodic unit profile of R50 with two signs $`d,e\in\{-1,1\}`$. The four pulses have length $1.32$, starting at $-0.51,1.79,3.11,4.43$. Pulse $j=0,1,2,3$ has components

```math
 P=(a_j\sin\theta,\,(-1)^j\cos\theta),\qquad
 (a_0,a_1,a_2,a_3)=(d,e,-e,-d).
```

In local pulse time $v$ the first ramp uses $\theta=(\pi/2)S(v/0.01)$ with $S(t)=10t^3-15t^4+6t^5$. Hold $\theta=\pi/2$ from $0.01$ to $1.31$ and use $\theta(v)=\pi-\theta(1.32-v)$ at the end. In each remaining gap, rotate from the adjoining pole to its antipode through angle $\pi S(t)$ during the first half, with $t$ that half's fractional progress. Take the antipodal profile in the second half. All join derivatives through second order match, and the periodic mean is zero.

A comoving passive pointer starts at zero and records $`X=\int G(s)V u_y/b(s)\,ds`$ with nonnegative gate $G$ of area $I>0$. Early and late supports are $[0,0.3]$ and $[2.3,2.6]$. Throughout $|x|\le1/2$, $P(x+s)$ equals $(d,0)$ and $(e,0)$ in the two windows respectively.

**Causal restriction.** Every iteration of the characteristic integral equations (1) uses initial positions within $[x-s,x+s]$ modulo the period. The iterates converge uniformly on finite intervals by the exponential series bound. Thus the first window depends only on initial data in $[-0.8,0.8]$. At fixed $d$ changing $e$ alters no field, stress or local heat record in that window. The same argument protects every event whose backwards cone misses the altered support. A stress measurement elsewhere on the torus can carry information unavailable at the receiver.

## 3. The signs have a finite tolerance

Let $`F(s)=\int_0^s f(t)\,dt`$, $`M(s)=\int_0^s |f(t)|\,dt`$. Multiplying both $p,q$ by $e^{F/2}$ removes the diagonal sources in (1). Each remaining interaction changes propagation direction, with coefficient $-f/2$. The $n$-fold time-ordered term has norm at most $(M/2)^n/n!$ because translations preserve the supremum norm of $P$. Even terms enter $p$, odd terms $q$. Consequently
$$
 |e^{F/2}p-P(x+s)|\le\cosh(M/2)-1,\qquad
 |e^{F/2}q|\le\sinh(M/2).
$$
On either plateau of sign $a=d$ or $e$ this yields
$$
 a u_y\ge e^{-F/2}(2-e^{M/2})\ge 2e^{-M/2}-1
 \quad\text{if }M\le2\log 2.
$$
For $M(2.6)<2\log2$ both signed records are positive after multiplying by their respective input labels. For $M(2.6)\le\log 2$ and $1\le b\le1.26$, each normalized signed record $a R^2 X/I$ is at least $1200(\sqrt2-1)/1.26>394$ across the full aperture, also after any positive normalized spatial averaging. This is a sufficient deterministic bound.

## 4. An exact late test

Let $f$ vanish outside $[\alpha,\beta]=[0.45,0.65]$ and write $H=\int_\alpha^\beta f$. Consider every event with $2.3\le s\le2.6$, $|x|\le0.1$. The free propagation from $\beta$ back along the $p$ characteristic ends at $x+s-\beta$. Its whole backwards cone down to $\alpha$ sees initial phases
$$
 [x+s-2(\beta-\alpha),x+s]\subset[1.80,2.70].
$$
The corresponding $q$ cone ends at $x-s+\beta$ and sees phases
$$
 [x-s+2\alpha,x-s+2\beta]+2\pi\subset[4.48,5.40].
$$
These are wholly inside the $e$ and $-d$ plateaus. On each cone the exact solution through the mismatch coincides with the spatially constant solution for its own incident value $`P_*`$, namely $`u=e^{-\int_\alpha^s f}P_*`$, $`h=P_*`$. This follows by uniqueness in that cone. Taking the appropriate outgoing component from each and translating to the event gives, with $r=e^{-H}$,
$$
 p_y=(1+r)e/2,\qquad q_y=(1-r)d/2,\qquad p_z=q_z=0 .
$$
There is no small-amplitude approximation. Substitution into (2) gives
$$
 \boxed{\displaystyle
 \frac{T_{00}}{QV^2}=\frac{1+r^2}{2},\quad
 \frac{T_{0x}}{QV^2}=r,\quad
 \frac{T_{zz}-T_{yy}}{QV^2}=(1-r^2)de .}
 \tag{3}
$$
These are the coded field's contributions. With all six fields, subtract a common background or compare the two preparations directly. At fixed $d$ reversing $e$ changes the transverse difference by magnitude $2QV^2|1-r^2|$. It leaves the energy and axial flux unchanged here. For known $H\ne0$ the transverse difference reveals parity. It cannot separate the two preparations with equal parity in this region.

The late electric component is $e$ if $d=e$ and $re$ if $d=-e$. Its sign always equals $e$ for finite $H$. The heat rates in these two cases are $\kappa V^2$ and $\kappa V^2r^2$. For example take $F=H S((s-\alpha)/(\beta-\alpha))$ with the argument clipped to $[0,1]$, $H=\log 2$, $Q=e^{-s/4}$ and $\kappa=Q(1/4+f)$. Then $r=1/2$. The two late heat rates differ by a factor of four. The normalized signed pointer has gain at least $600/1.26>476$ throughout the central region. Equations (1) and (3) predict a zero parity contrast in this region whenever $H=0$, even for some nonzero mismatches.

## 5. An entire stress history detects even a cancelling mismatch

**Claim.** Fix any two distinct label pairs. Their electromagnetic stresses agree at every point on $0\le s\le T$ with $T>0$ if and only if $f\equiv0$ there. It suffices to compare the off-diagonal component $T_{yz}$. This claim uses the smooth polarization ramps. It would fail for a pure global sign flip of all components of a linear field.

**Proof.** Sufficiency follows from (1) and (2). For necessity let $\Delta$ denote the difference between the two preparations and put $L=p_yq_z+p_zq_y$. Under equal stress histories $\Delta L=0$. Differentiating with (1) gives

```math
 \partial_s L=(p_y)_xq_z+(p_z)_xq_y-p_y(q_z)_x-p_z(q_y)_x-f u_yu_z .
```

Suppose $f$ is nonzero somewhere and let $a$ be the infimum of those times. At $a$, $p=P(x+a)$, $q=0$, including if $a=0$. If $e$ changes choose $`x_*=1.795-a`$ modulo $2\pi$. If only $d$ changes take $`x_*=-0.505-a`$. These are first-ramp midpoints with $\theta=\pi/4$, so $|\Delta(u_yu_z)|=1$ at $`(a,x_*)`$. It stays at least $1/2$ there for a short interval to the right. Continuity of $f$ ensures $`a<T`$.

The fields and first spatial derivatives are uniformly bounded on this interval. This follows also from the characteristic series applied to $P$ and $P'$. The second equation of (1), integrated from $a$, now gives

```math
 \|q(s)\|_\infty+\|\partial_x q(s)\|_\infty
 \le C\int_a^s |f(t)|\,dt
```

for both preparations. Subtract the two equations for $\partial_s L$ at $`x_*`$. Since the left side vanishes, every spatial term contains $q$ or its derivative and the coefficient of $f$ is bounded away from zero. Hence $`|f(s)|\le C'\int_a^s|f(t)|\,dt`$. The integral starts at zero and remains zero by Grönwall's inequality. This contradicts the definition of $a$ and proves the claim.

A small mismatch can yield a very small contrast. The theorem assumes full spatial and temporal resolution and gives no lower bound at a specified instrument resolution. It addresses a much stronger observation than (3), which is limited to a specified central region.

## 6. Checks and scope

Run `python -B check.py` with NumPy. The script verifies the two phase inclusions by rational arithmetic using $3.14<\pi<3.15$. It then propagates the original two-component pulses using exact characteristic translations on each backwards cone and symmetric splitting of the source. A source-only substep multiplies $u$ by $\exp(-\Delta F)$ and keeps $h$ unchanged. The check uses no interpolation of the initial phase. The late plateaus reproduce (3) at the tested points.

A second control raises $F$ from zero to $(\log2)/2$ through the same smooth step during the first half of the mismatch interval and retraces it during the second half. One realization is $Q=\exp(F-s/4)$ and $\kappa=Q/4$, keeping both positive. The late plateau contrast vanishes. In the ramp test at $(s,x)=(0.50,1.295)$ with $d=+1$, the computed difference in $T_{yz}/(QV^2)$ for $e=+1$ versus $e=-1$ approaches $-0.2097412$ with refinement. That event lies outside the receiver and has access to the changed pulse. The numerical convergence is a diagnostic. The two proofs above use no discretization.

The geometry and material coefficients are externally prescribed in this test. A common extra stress from the remaining fields cancels in every comparison. A material sector responding differently to the two preparations could change the total stress. Deciding whether gravity itself distinguishes them would require evolving the material, reservoir and metric together. The bounds on the passive classical pointer do not model quantum noise, amplification or readout costs.
