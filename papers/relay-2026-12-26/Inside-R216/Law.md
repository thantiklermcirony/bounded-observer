# When a finite charge budget forces a common wave cone

**Daniel John Murray · The Bounded Observer · R216 · Analytical draft for review**

[Guide](README.md) · [Field equations](Motion.md) · [Numerical example](curve.txt) · [Selected formal steps](Law.lean)

## Main result

Take the **mixed** two-field theory of [Motion](Motion.md) with $\ell=1$, arbitrary positive definite $G_1,G_2$, arbitrary admissible drifts and fixed $0<\gamma<1/2$. This theory allows charge exchange and has just one conserved rotation charge $Q$. Let $U$ be the intersection of the open velocity ellipsoids. Assume it is nonempty. We work in a chart with the lab velocity in $U$. At each $b\in U$ minimize the conserved cost $F_b=E-b\cdot P$ at charge $q>0$. A strict gap relative to the unbound cost means $I_b(q)<\tau(b)q$ in the notation of [Motion](Motion.md).

**The following are equivalent in this model.**

1. The two wave cones are identical.
2. One fixed finite charge $q$ suffices for a strict gap and an orbitally stable family of moving minimizers at **every** $b\in U$.
3. There exists a finite upper bound on the charge needed for an attained positive-charge minimum at every $b\in U$, even allowing the charge to vary with velocity.
4. The large-charge limiting comoving phase rate squared, $\Lambda(b)^2$, is a polynomial of degree at most two in velocity throughout $U$.

This is a criterion for a physical property of a particular class of matter. The finite budget concerns **conserved internal rotation charge**. The energy of moving the body, the precision required to prepare it and the duration or cost of a measurement are not bounded by this statement. These are separate uniform-motion preparations. No acceleration or persistence of an individual body during acceleration is proved. We do not assume that the two ellipsoids are nested or share a centre.

## 1 · Fixed velocity

Let $F_b^\infty$ replace $W$ by $xy/(x+y)$, with value zero at the origin. Let $\Lambda=\inf_{Q>0} F_b^\infty/Q$. Then

$$
 \lim_{q\to\infty} I_b(q)/q=\Lambda,\qquad
 \Lambda\le\omega\le I_b(q)/q
$$

at any positive-charge minimizer with multiplier $\omega$. Indeed $F_b^\infty\le F_b$, and scaling any smooth compact trial to large charge makes the difference per charge vanish since the density difference is at most $\gamma/4$. The velocity and gradient parts are unchanged by the replacement. The multiplier statement follows from $I_b(q)-\omega q=\gamma\int xy/(1+x+y)^2\le F_b-F_b^\infty$. See [Beats §1](Beats.md) for explicit errors in the isotropic example.

Use the Fourier convention with gradient $ik$. Completing the velocity square in $2(F_2-\lambda Q)$ gives the nonnegative square of $\pi_i+w_i\cdot\nabla\phi_i-i\lambda\phi_i$ and a matrix on the two field amplitudes with off-diagonal entries $-1$ and diagonals

$$
 A_i=2-\lambda^2+2\lambda w_i\cdot k+k^T H_i k
 =2-\lambda^2/\tau_i^2+(k+\lambda H_i^{-1}w_i)^T H_i(k+\lambda H_i^{-1}w_i).
$$

Here $\tau_i^2=1-w_i^TG_i^{-1}w_i$, whereas $\tau$ is the linear threshold for the **pair**. At $\lambda=\tau$ the matrix is positive semidefinite everywhere by the infimum definition and localization in Fourier space. Its smallest eigenvalue vanishes at some finite $`k_*`$ by growth at infinity and continuity. At $\lambda=\sqrt{2}\tau_i$ one diagonal vanishes at its own optimum, leaving negative determinant. It follows that

$$
 0<\Lambda<\tau<\sqrt{2}\min_i\tau_i .
$$

For the strict middle inequality take the kernel vector at $`k_*`$. Both entries are nonzero. Multiply its plane wave by a broad, real compact envelope, with the optimizing momentum. The linear excess costs order length and the negative homogeneous attraction gains order volume. The resulting negative action forces positive charge since $F_b^\infty$ is coercive. The same trial using the full attraction works at fixed nonzero amplitude. Thus every fixed interior velocity admits strict binding for all sufficiently large charges. The existence and stability statement in [Motion §3](Motion.md) applies, so the limiting rate is defined without any unique ground profile assumption.

## 2 · Identical cones give exact transport of the constraint

Suppose $G_i=G$ and $\alpha_i=\alpha$. Put $H=G-ww^T$, $\delta=\tau_1^2=\tau_2^2$, $J=\sqrt{\det H}=\sqrt{\det G}\sqrt\delta$. At total mass $M=\int S$ complete both momentum and gradient squares with the **same** multiplier $\omega=\delta q/M$ and the same ramp $k=\omega H^{-1}w$. Explicitly $\phi_i=e^{-ik\cdot X}f_i$ and $\pi_i=i\omega\phi_i-w\cdot\nabla\phi_i$ for real $f_i$, giving $Q=\omega M/\delta=q$. The alignment term is unchanged by the ramp. Taking moduli after its removal can only lower the spatial gradient and alignment costs. Conversely, real profiles with the ramp and minimizing momenta attain those bounds at the required charge. The reduced infimum is therefore over two real nonnegative amplitudes with cost

```math
 \tfrac12\sum_i\int |\nabla\phi_i|_H^2+\int V+\frac{\delta q^2}{2M}.
```

Change variables by $X=H^{1/2}z$. Dividing the cost by $J$ gives precisely the isotropic unit-speed rest problem at charge $q/\sqrt{\det G}$, independent of $b$. Thus the entire binding criterion is independent of velocity. One sufficiently large finite charge works everywhere. In fact the possible minimizing rates at fixed charge are the rest rates in these normalized coordinates multiplied by $\sqrt\delta$.

The homogeneous attraction bound $xy/S\le S/4$ gives $\Lambda^2\ge(1-\gamma/2)\delta$ by square completion. Equal amplitudes with the common optimal ramp approach equality as the envelope broadens. This proves the quadratic law and the finite budget from identical cones.

## 3 · A boundary seen by just one field

If the open ellipsoids differ, a patch of the boundary of one is strictly inside the other. To see this, take an interior point of the intersection and a point interior to one ellipsoid outside the closure of the other, exchanging labels as necessary. A segment between them crosses the required boundary. Work near a compact subpatch, with the first field approaching its front. Let

$$
 a=\tau_1^2\downarrow0,\qquad \tau_2^2\ge\rho_0>0,\quad H_2\ge\kappa I,\quad |w_1|\le B,\qquad B\ge1.
$$

All coordinate bounds in this section are uniform after shrinking the patch. Put $C_0=512B^2/\kappa$. For $`0<a\le\min(\rho_0/16,1/C_0)`$ we claim

$$
 0<2a-\Lambda^2\le C_0 a^2. \tag{1}
$$

The strict side follows from §1. For the other side set $\lambda^2=(2-C_0a)a$ and use $xy/S\le y$. The two diagonal lower bounds in the action are $A=A_1\ge C_0 a$ and

$$
 D=A_2-2\gamma\ge
 \tfrac12\kappa |k|^2+2-2\gamma-\lambda^2(1+2w_2^T H_2^{-1}w_2)
 \ge\tfrac12\kappa |k|^2+\tfrac34 .
$$

Indeed $1+2w_2^T H_2^{-1}w_2=2/\tau_2^2-1$. At $|k|\ge1/(16B\sqrt a)$ we have $D\ge1/(C_0 a)$. At smaller wave numbers $A\ge2-1/8-\sqrt2/8>5/3$. In either range $AD\ge1$, which proves nonnegative action.

Take a short chord with endpoints on the exposed patch, entirely in the neighbourhood, parameterized affinely by $`-1<t<1`$. Then $a(t)=a_0(1-t^2)$. If $\Lambda^2$ were quadratic, $g(t)=2a(t)-\Lambda^2(t)$ would be a quadratic with zeros at both ends and zero derivative at either end by (1). It would vanish everywhere, contradicting strict positivity. Thus condition 4 forces identical cones. This argument does not assert a detectable failure on every prescribed interior subregion.

There is an interior four-point version. For $`0<h\le1/4`$, let $r=1-h,s=1-2h$. Quadratic interpolation at $r,s,-r$ would give

$$
 g(0)=-\frac{s}{2h}g(r)+\frac{r^2}{h(r+s)}g(s)+\frac{s}{2(r+s)}g(-r).
$$

By (1) the absolute right side is at most $19C_0a_0^2 h$ since $1-r^2\le2h$, $1-s^2\le4h$ and $r+s\ge5/4$. It cannot equal the fixed positive left side for sufficiently small $h$. The quadratic $2a$ cancels in this comparison, so one need only compare the rates squared. Near the boundary the interpolation coefficients demand high accuracy.

## 4 · The charge cost at that boundary

Here is the stronger obstruction to condition 3. For all sufficiently small $a$ on this patch, every state of positive charge with $F_b\le\tau q$ satisfies

```math
 q\ \ge\ c\,\gamma^{-3/2}a^{-3}. \tag{2}
```

Conversely charges above $`C\,\gamma^{-3/2}a^{-3}`$ admit strict binding. Positive constants below may depend on the two kinetic forms and the patch. The proof adapts [the explicit isotropic estimate](Limit.md) to arbitrary tilt. We give the details since a simple lower bound on the rate does not control the charge required to attain it.

Use a common fixed spatial change making $G_1=I$, followed by a rotation aligning $w_1$ with the first axis. Absorb the fixed Jacobian in the costs and charges. In these coordinates $H_1=\mathrm{diag}(a,1,1)$, $H_2$ is uniformly elliptic and bounded, and $|w_1|=\sqrt{1-a}$. Use the *linear* threshold $\tau$ in the symbol of §1. By (1), $\tau^2/a\to2$. Put

$$
 k_0=-\tau H_1^{-1}w_1,\quad A=A_1,\quad D=A_2,\quad
 m_0=A-1/D,\quad G=F_2-\tau Q .
$$

Thus $\sqrt a |k_0|\to\sqrt 2$, $D\ge 2-O(a)+c|k|^2$ by completing half the second square, and $`A=2-\tau^2/a+|k-k_0|_{H_1}^2`$.

**Fourier split.** Choose a small fixed $\epsilon_0>0$, for example $1/40$, and split the Fourier variables at $|k|=\epsilon_0/\sqrt a$. Denote the low and high projections by subscripts $l,h$. On the low region $A\ge1.9$ and $D\ge1.99$ for sufficiently small $a$. On the high region $D^{-1}=O(a)$ and its Hessian in $k$ is $O(a^2)$, by differentiating the inverse of a uniformly elliptic quadratic with bounded coefficients. A zero $`k_*`$ of $m_0$ exists by §1, must be high, and satisfies $`|k_*-k_0|_{H_1}^2\le C a`$. In particular $`|k_*-k_0|=O(1)`$ and $`D(k_*)`$ is comparable to $1/a$.

On the ball of radius $1/(2\sqrt a)$ about $k_0$, entirely high for small $a$, the Hessian of $m_0$ dominates $H_1$. Its value and gradient at $`k_*`$ vanish. Outside that ball but still high, $`|k-k_0|_{H_1}^2\ge1/4`$, which absorbs $D^{-1}$ and the small shift of centre. Taylor's formula inside and this estimate outside give

```math
 m_0(k)\ge c |k-k_*|_{H_1}^2\quad\text{on the high region.}
```

**Absorb the attraction.** Set $z=\mathcal F^{-1}(D^{-1}\widehat u_h)$, $w=v_h-z$ and $`K=\int |k-k_*|_{H_1}^2|\widehat u_h|^2`$. The high part of $G$ dominates $cK+\tfrac12\int D|\widehat w|^2$ by completion of the matrix square. Pointwise

$$
 W\le\min(x,1)|v|^2
 \le\tfrac54 |v_l|^2+10 |w|^2+10\min(x,1)|z|^2 .
$$

Multiplying by $\gamma$, the first term is absorbed with a strict margin by the low matrix, since $1.9(1.99-5\gamma/2)>1$. The second is absorbed by the large high diagonal. For the last one use the Sobolev inequality after removing the phase $`e^{ik_*\cdot X}`$ and scaling the first spatial variable by $\sqrt a$. With $M=\int S$ this gives

```math
 \|z\|_6^2\le C a^{-1/3}a^2 K,\qquad
 \int\min(x,1)|z|^2\le M^{2/3}\|z\|_6^2 .
```

The factor $a^2$ comes from squaring $D^{-1}$ and the second inequality uses $\min(x,1)^{3/2}\le x$. Under $F_b\le\tau q$ we have $`M\le C\sqrt a\,q`$ by the potential bound. Thus the final cost is at most $C\gamma a^2 q^{2/3}K$. Unless (2) holds with an appropriate constant, it is strictly absorbed by $cK$. This would give $F_b-\tau q>0$ since the only way all remaining squares vanish is the zero state. A square-integrable high field supported on one Fourier point is zero.

**Attain the same order.** Use the kernel vector $`(1,D(k_*)^{-1})`$, the common carrier $`e^{ik_*\cdot X}`$ and a real unit-height compact tent envelope on scales $(\sqrt a L,L,L)$. Set momenta to annihilate the velocity squares. Per unit scaled volume $\sqrt a L^3$, the linear cost $G$ is $O(L^{-2})$. Indeed the slow gradient uses $H_1$, and the fast one has squared amplitude $O(a^2)$ against a uniformly bounded $H_2$, even in the narrow direction. The carrier contribution is zero and the real envelope has no cross current. The overlap is bounded below by $c a^2$ per unit scaled volume on account of the fixed part of the envelope above half height. Choose $L=C/(a\sqrt\gamma)$ with sufficiently large constant. This yields strict binding. The charge per unit scaled volume is comparable to $a^{-1/2}$ since $`-w_1\cdot k_*`$ is positive of that order and the fast contribution is suppressed by its squared amplitude. Total charge is comparable to $L^3$. Further spatial enlargement at fixed carrier preserves the gain and gives every larger charge.

This proves (2) and its matching order. Any attained minimum costs at most $\tau q$. An exposed patch therefore precludes any finite uniform charge cap, proving that 3 forces 1. Because 2 implies 3, this completes the equivalence.

## 5 · A finite example that excludes every quadratic

Return to speeds one and two without tilt, with $\gamma=1/4$ and one fixed charge $q=10^{12}$. For each specified velocity select **any** minimizing state. Write $R(b)=\omega(b)^2$ for the squared phase rate along its own centre, measured in common lab time. The following intervals are outward bounds.

| Absolute velocity | Lower | Upper |
|---:|---:|---:|
| 0 | 0.87500000 | 0.87536460 |
| 0.35 | 0.83183895 | 0.83219445 |
| 0.70 | 0.69731187 | 0.69763737 |

[The rational calculation](curve.py) uses [Beats §4](Beats.md) at each velocity for the limiting frequency and again at zero attraction for the free threshold. It brackets the stationarity equation by substituting $z=\sqrt{t/(1-t)}$. The certificate there holds throughout the bracket including the quadratic case $\gamma=0$. Its proof of optimality uses only the nonnegative tangent residual and applies when this residual vanishes. The finite-charge rate increment is below $0.000195$ by [Beats §1](Beats.md) with $L=1076$, $\Lambda\le1$ and $\pi<22/7$. The upper bound on $I(q)/q$ stays below the free threshold in every case, proving existence. Velocity reversal gives the same bounds without requiring the same branch of minimizers.

Take $h=0.35$. Every polynomial of degree at most two, including a linear part from a possible tilt, gives zero in the following expression. The table gives instead

$$
 \boxed{3R(2h)-R(-2h)-8R(h)+6R(0)<-0.006.}
$$

The sum of absolute coefficients is 18. Any quadratic fit misses at least one squared rate by more than $1/3000$ in these model units. [Law.lean](Law.lean) checks this implication. In a physical test include the effect of velocity, preparation and rate errors. Common rescaling of time rescales all squared rates and the margin. Independent recalibration at each motion would invalidate this comparison.

A constant spacetime metric acting on the velocity vector $(1,b)$ gives a quadratic squared rate for a clock with fixed conversion factor. The example excludes that interpretation for these particular phase clocks. It does not preclude a metric background with matter-dependent clock effects. Nothing in the construction identifies the model's conserved charge with a particular substance in our universe.

## Removing global minimization

The [local extension](Local.md) gives the same charge obstruction for constrained local minima and even for critical records with finite negative index. This conclusion uses both spatial locality and access to arbitrarily distant perturbations in the unbounded medium.

## What remains

The equivalence joins matter, motion and signal geometry under a precise resource requirement. It leaves open whether an observer must be transportable with fixed charge over the entire common interior, whether readable clocks can be realized by other mechanisms at lower cost, and whether a sampler and a supply of prepared states can be produced by autonomous interactions. The theory still supplies a spacetime chart, evolution law and the criterion for selecting the moving states. Those inputs cannot be concluded from this result.
