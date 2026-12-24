[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R109/Stability/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A stored sign can drift through the opposite value

[R109](../README.md) · [Check](../../../../papers/observation-2026-12-24/Inside-R109/Stability/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R109/Stability/results.txt)

**An exact persistence limit.** After the write, perturb only velocities on a finite interval and solve the full reduced Einstein equations. The change can have arbitrarily small integrated quadratic energy. The record passes through the opposite target value in finite proper time. With a rotation of the initial velocity the entire central domain keeps exactly the original stress and geometry. A second construction adds strictly positive matter energy and allows the geometry to respond.

This rules out a uniform energy threshold protecting the sign forever. It concerns a stored field value without restoring forces or active correction. The field passes through the other value with nonzero velocity. It need not settle there.

## 1. Cauchy data including gravity

Take the target map $Q=(\phi,X,Y)$ with norm from

$$
 d\phi^2+e^{-a\phi}(dX^2+e^{X^3/3}dY^2),\qquad a=\sqrt{2\kappa/3},\quad \kappa=8\pi G .
$$

Use $T>0$, $x\in\mathbb R$ and transverse torus coordinates $y,z$ of coordinate area $\mathcal A$. All fields depend only on $T,x$. Write

$$
 ds^2=e^{2B}(-dT^2+dx^2)+(T/T_0)(dy^2+dz^2).
$$

The exact equations are

$$
 D_T Q_T-D_x Q_x=-Q_T/T,\quad
 B_T=\frac{\kappa T}{2}(|Q_T|^2+|Q_x|^2)-\frac1{4T},\quad
 B_x=\kappa T\langle Q_T,Q_x\rangle.
$$

Here $D$ is the target covariant derivative. The wave equation follows from the transverse area being proportional to $T$. The Ricci components have sum $`\mathrm{Ric}_{TT}+\mathrm{Ric}_{xx}=2B_T/T+1/(2T^2)`$, cross component $`\mathrm{Ric}_{Tx}=B_x/T`$ and $`\mathrm{Ric}_{xx}=B_{TT}-B_{xx}+B_T/T`$. The transverse components vanish. The wave equation ensures compatibility of both first derivatives of $B$ and gives $B_{TT}-B_{xx}=\kappa(|Q_x|^2-|Q_T|^2)/2+1/(4T^2)$. Thus $`\mathrm{Ric}_{ij}=\kappa\langle Q_i,Q_j\rangle`$.

On the slice $`T=T_*`$ choose a patch wholly in the wake of a right-moving write pulse. In the wake

```math
 \phi=\log(T/T_0)/a,\quad X=+1,\quad Y=0,\quad
 B=\tfrac12\log(T/T_0)+\Lambda_* ,
```

for constant $`\Lambda_*`$. The other sign reverses the kick. Set $`s=\log(T/T_*)`$, $`y_*=\sqrt{T_*/T_0}`$. Choose a smooth cutoff $\chi=1$ on $|x-x_c|\le W$, zero outside $|x-x_c|<2W$, between zero and one. Keep **all field values unchanged** initially. Set $X_s=-d\chi$, $Y_s=0$ on the patch with $d>0$. Two choices for the remaining velocity are

1. **Rotate** by choosing $`\phi_s=\sqrt{1-(ad\chi/y_*)^2}/a`$, requiring $`ad<y_*`$. This keeps the pointwise speed and all initial stress unchanged.
2. **Add** by keeping $\phi_s=1/a$. This increases the energy density wherever $\chi>0$.

Outside the patch leave the write solution untouched on the slice. Since $Q_x=0$ in the patch, $B_x$ is initially unchanged everywhere. Keep the initial $B$ and determine $B_T$ by the equation above. Only the second option changes $B_T$.

With $n=e^{-B}\partial_T$ the initial unit normal and $d\Sigma$ the physical volume element,

```math
 E_\Delta=\tfrac12\int|\Delta Q_n|^2 d\Sigma
 \le \frac{4\mathcal A e^{-\Lambda_*}W d^2}{y_* T_*^2}.
```

Indeed $`|\Delta Q_s|^2\le2d^2\chi^2/y_*^2`$ by $1-\sqrt{1-z}\le z$. For addition the bound halves and $E_\Delta$ equals the positive increase in slice matter energy. For rotation it measures the velocity change even though the net matter energy change is zero.

These data extend beyond the uniform patch. Along null rays $(D_T\mp D_x)(Q_T\pm Q_x)=-(Q_T+Q_x)/(2T)$. Integration bounds the supremum of the two null derivative norms by its initial value times $`T/T_*`$. Over any finite interval this bounds $\phi$, then $X$, then $Y$ by integration. The target coefficients remain smooth on the resulting compact range. The characteristic system is semilinear with locally Lipschitz coefficients there. Iteration on short strips gives unique continuation and differentiated equations bound higher derivatives successively. Integrating the compatible equations for $B$ finishes the solution. This also gives finite propagation in $x$.

## 2. Exact motion before edge effects

Within $`|x-x_c|+T-T_*<W`$ the data give homogeneous motion. In logarithmic time $D_s Q_s=0$. The plane $Y=0$ is totally geodesic. For rotation put $\nu=1$, for addition put $`\nu=\sqrt{1+(ad/y_*)^2}`$. Define

```math
 d_0=d/\nu,\quad h=\sqrt{1-(ad_0/y_*)^2},\quad
 c=(1-h)/2,\quad L=(T/T_*)^\nu-1.
```

The geodesic and metric are

```math
 X=1-\frac{d_0 L}{1+c L},\quad
 e^{a\phi/2}=y_*\,\frac{\sqrt{1+L}}{1+cL},\quad
 B=B_*+\left(\tfrac12+\tfrac34(\nu^2-1)\right)s .
```

Substitution gives $`e^{-a\phi}X_s=-d/y_*^2`$ and $|Q_s|^2=\nu^2/a^2$. The last formula follows from $B_T$ above. Rotation preserves the wake geometry exactly throughout this domain. The scalar clock still increases while $`cL<h`$ since $a\phi_s=\nu(h-cL)/(1+cL)$. The opposite landmark $X=-1,Y=0$ is reached at $L=2/(d_0-2c)$ if the denominator is positive and the event precedes the edge.

## 3. Two small-error limits

* **The same reader, later disturbances.** Fix $x_c$ and allow the write to pass it. Take $`T_*\to\infty`$, $`W=T_*/3`$, $d=8$. Even the outer cutoff lies behind the pulse eventually, since its trailing edge advances at unit coordinate speed. In both options $\nu\to1$, $c\to0$ and the opposite landmark arrives at $`T/T_*\to1.25`$, before the edge at $4/3$. The initial perturbation energy is $`O(T_*^{-3/2})`$. With added energy the metric change in $B$ up to crossing is $`O(T_*^{-1})`$. The wrong-sign interval can have arbitrarily large proper duration since $d\tau=e^B dT$ at the centre.
* **The same initial slice, deeper in the wake.** Fix $`T_*`$ and let $d\downarrow0$, $`W=3T_*/d`$, moving $x_c$ sufficiently far into the constant half-line. The crossing has $`T/T_*-1\sim2/d`$ and the energy is $O(d)$. The scalar clock still increases through crossing since $cL=O(d)$. This version uses an unbounded wake on the chosen slice.

The perturbed interval grows in both examples. Neither proves instability at fixed support, fixed starting time and fixed reader simultaneously. The examples compare nearby admissible Cauchy data. An autonomous physical mechanism supplying the disturbance remains unspecified. The arithmetic checks use $a=T_0=\mathcal A=1$ and divide out the common factor $`e^{-\Lambda_*}`$.
