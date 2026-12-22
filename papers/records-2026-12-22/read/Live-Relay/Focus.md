[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Focus.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite gravitational cost for writing a field record

[Guide](README.md) · [Equations](Equations.md) · [Numerical comparison](../../collection/Live-Relay/focus.txt) · [Quantum input](Quantum.md)

Here the two null edges have length $L$ and affine gauge $E=1$ there. The proof permits arbitrary smooth profiles and includes their backreaction through the actual geometry. It does not rely on a small-pulse expansion. Use one channel or the four channels together, with the same mass and coupling as in [Equations](Equations.md). Assume zero incident $\chi$ and no initial transverse shear.

## 1. What gravity charges

On each edge let $`I_i=\int\sum(X_i^2+Y_i^2)\,di`$ for $i=u,v$. The part of the loss of the radius slope attributable to the incident light in the exact constraint is

```math
 D_i=\int\frac{\sum(X_i^2+Y_i^2)}{2r}\,di
   =r_i(0)-r_i(L)-\frac12\int r(T_i^2+z_i^2)\,di .
```

This decomposition uses the actual radius and first derivatives. It differs from subtracting a separate experiment with no incident pulses. For $`0<r_-\le r\le r_+`$ we have $I_i\le 2r_+D_i$. The loss includes all reference and signal beams. A source of noise cannot be removed from the gravitational load by calling it a reference.

Put $S=r^2$. The field equations imply $S_{uv}=Er^2W/2\ge0$. Define $`M=\int\!\int S_{uv}=S(L,L)-S(0,L)-S(L,0)+S(0,0)`$. Write $b$ for the maximum of $|r_i|$ along its own incident segment, and $E_+$ for an upper bound on $E$. Set
$$
 \alpha=\frac{2Lr_+b+M}{2r_-^2},\quad
 \eta=\alpha+\frac{m^2 E_+ r_+ L^2}{4r_-},\qquad
 q=\frac{M}{2r_-^2}+\alpha^2+\frac{m^2 E_+L^2}{4}.
$$
Assume $\eta,q<1$. These are sufficient conditions. They hold in small regular diamonds with uniformly bounded slopes and potentials. Since $S_u(u,v)=S_u(u,0)+\int_0^v S_{uv}$,

```math
 \int_0^L\sup_v |r_u/r|\,du\le\alpha
```

and the exchanged inequality also holds. Using $r_{uv}/r=S_{uv}/(2r^2)-r_u r_v/r^2$ gives $`\int\!\int |r_{uv}/r-Em^2/4|\le q`$.

## 2. Arbitrary shape bound

For one channel let $`F=\int_0^L\sup_v |P_u|\,du`$, $`G=\int_0^L\sup_u |P_v|\,dv`$, using the three-component vector of [Equations §3](Equations.md). Taking the derivative of its length removes the cross product exactly. At zero use absolute continuity or a regularized norm. Integrate along the other null direction and take the supremum. Since $|\chi|\le G/r_-$ by integrating from $v=0$, the result and its counterpart are
$$
 F\le\sqrt{L I_u}+\eta G,\qquad G\le\sqrt{L I_v}+\eta F .
$$
The incident norms can use the energy of this channel alone. The larger total energies also give valid bounds. Thus
$$
 FG\le\tfrac14(F+G)^2\le
 \frac{L(I_u+I_v)}{2(1-\eta)^2}.
$$
For $\psi=r\chi$, integrate its mixed equation over every subrectangle with the incident origin. The integral of $|X_uY_v-X_vY_u|$ is at most $FG$. Taking a supremum yields

```math
 (1-q)\|\psi\|_\infty\le |h|FG/(2r_-).
```

Combining,

```math
 \boxed{\|\chi\|_\infty\le
   \frac{|h|L r_+(D_u+D_v)}
   {2r_-^2(1-\eta)^2(1-q)} .}
```

**Interpretation.** At fixed coupling and noncollapsing, bounded radii with uniform slack in $\eta,q$, any single field value of magnitude at least $\epsilon>0$ requires $D_u+D_v$ of order at least $1/L$. This rules out arbitrarily short writes of fixed absolute contrast with bounded incident focusing, for every pulse shape in these conditions. Alternatively the regularity or response assumptions must fail. With bounded incident flux density the field value is at most order $L^2$. None of these inequalities imposes an absolute threshold on the readout by itself.

In the [grid comparison](../../collection/Live-Relay/focus.py) at $L=0.05$, unit amplitude, the largest observed final record is about 0.000243 and the estimated bound is 0.00193. The code uses sampled extrema and finite differences. The analytic proof applies to true bounds. A simulation using sampled extrema cannot certify them.

## 3. Optimal use of a closed pulse at leading order

In one closed/open arm with affine width $L$, $\int c=0$, the leading curvature-sensitive term at $r_0=1$ is $`-(h/2)a\int u c\,du\,\int g\,dv`$. Cauchy–Schwarz applied after subtracting the midpoint gives

```math
 \left|\int u c\right|\le\sqrt{L^3/12}\,\|c\|_2,\qquad
 \left|\int g\right|\le\sqrt L\,\|g\|_2 .
```

The absolute leading signal is bounded by $|ha|L^2(I_u+I_v)/(4\sqrt{12})$. A linear ramp through zero and a constant opposite beam with equal energies attain this coefficient if endpoint jumps are allowed. Smooth compact pulses approximate it by symmetric truncation and smoothing. This is a leading-order statement for scaled profiles. The arbitrary-shape bound above remains applicable when the perturbation calculation ceases to be uniform.
