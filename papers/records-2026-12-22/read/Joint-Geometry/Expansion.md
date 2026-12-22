[All studies](../../ORDER.md) · [Original source](../../collection/Joint-Geometry/Expansion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One clock, three positions and the cost of expansion

**Bounded Observer · 21 December 2026 · [D] Conditional prediction for review**  
[Guide](README.md) · [Four fields](Four.md) · [Sky comparison](Distances.md) · [Energy theorem](../../collection/Joint-Geometry/Minimum.lean) · [Selected algebra](../../collection/Joint-Geometry/Expansion.lean) · [Checks](../../collection/Joint-Geometry/expansion.py)

## 1. What survives without choosing one material

The four-field experiment allows different matter laws. If the fields extend across a flat expanding universe, the laws nevertheless agree on a minimum of the energy density multiplied by the fourth power of the scale factor. They agree on **when** the minimum occurs for the same charges and weak response. They can disagree on **how sharply** it occurs. These are statements about the energy in the references. The total energy need not have the same minimum.

We use the [gravitational representative](Curvature.md) with $\beta=1$, $\gamma>0$, and the [four identical additive marks](Four.md) satisfying
$$h_qh_W=q,\qquad b=h_W>0,\qquad b_0=b(0,0)=1/a,\qquad h(0,0)=0.$$
The constant part of the energy is in $c$. Take $h$ smooth up to weak load. The reference law must hold on the full load region used, including the paths specified below. This extrapolation is an explicit premise. A material mark confined to a laboratory need not fill the sky.

Choose the expanding spatially flat branch with metric $-dt^2+A(t)^2d\mathbf x^2$ and unit light speed. Flatness is a special cosmological example, not a deduction. Use an infinite flat slice or a region admitting the fields and their shifts. Put
$$\phi_i=T(t)+\mathbf k_i\cdot\mathbf x,\qquad
|\mathbf k_i|=\kappa>0,\qquad
\sum\mathbf k_i=0,\qquad \sum\mathbf k_i\mathbf k_i^T=\frac{4\kappa^2}{3}I.$$
Use the tetrahedral directions. Shift symmetry and the spatially constant individual currents conserve each common comoving momentum $P\ne0$. The momentum constraint holds by cancellation. The quadratic sum gives isotropic spatial stress. At each time
$$q=P/A^3,\qquad W=\kappa^2/(2A^2),\quad
\dot T=q/b,\qquad \rho=4h,\quad
p=4(qh_q-h+2Wb/3).$$
For example, the pressure follows by differentiating $4A^3h$ with respect to volume at fixed comoving momenta and gradients and changing sign. One also has $\dot\rho=-3H(\rho+p)$ for $H=\dot A/A$. The unit-lapse gravitational equation gives $X=-2\gamma H I$ in mixed indices. Its scalar constraint gives $6\gamma H^2=\rho+c$ if these are the only sources. All energy and pressure equations below refer to the marks unless specified otherwise. Prior work on cosmological scalar gradients and material coordinates is listed in [Context](Context.md).

## 2. A common minimum

Set $g=\sqrt{2W}$. Integrate $h$ along $(tq,t^2 W)$, $t$ from zero to one. With $b_t=b(tq,t^2W)$,

```math
h-|q|g=\int_0^1\frac{t}{b_t}(|q|-g b_t)^2\,dt\ge0.
```

Consequently
$$\boxed{A^4\rho\ \ge\ 4|P|\kappa.}$$
A simultaneous time and position reference requires both factors. The product is invariant under a constant rescaling of all four fields with the reciprocal momentum rescaling. It is not a universal nonzero constant, since one can reduce the loads.

Equality requires $b_t=|q|/g$ along the whole ray. In particular $|q|=b_0 g$. Conversely the flux identity implies $b_q=-q b_W/b^2$. Along the characteristic $dW/dq=q/b^2$ the value of $b$ is constant. The characteristic through the origin is therefore $W=q^2/(2b_0^2)$, as long as the path lies in the smooth positive domain. Equivalently integrate the ordinary differential equation for $b$ along this parabola with the constant solution $b_0$ and use uniqueness. Hence equality really occurs there.

If the expansion traverses this point, the rescaled density has its unique global minimum at

```math
\boxed{A_*^2=a|P|/\kappa,\qquad \rho_*A_*^4=4|P|\kappa.}
```

Here $`|\dot T_*|=\kappa/A_*`$, so each individual field gradient is null in spacetime. The average gradient is purely temporal and still nonzero. We get $`p_*=\rho_*/3`$ at the minimum. A momentary radiation-like equation of state does not imply a gas of photons or a whole radiation era.

## 3. A number distinguishing laws that agree at the minimum

Set $D=d/d\log A$, $L=A^4\rho$, and $B_0=h_{WW}(0,0)$. Differentiate the equation for $b$ in $W$. Along the origin characteristic it gives $d b_W/dq=2q b_W^2/b_0^3$. Thus $`b_{W*}=B_0/(1-q_*^2 B_0/b_0^3)`$. The denominator stays positive on the assumed regular segment. A zero indicates a loss of smoothness. On the expanding history $Db=(3q^2/b^2-2W)b_W$, giving $`Db|_*=4W_* b_{W*}`$. Substitution in $Dh=-3q^2/b-2Wb$ yields

```math
\boxed{\left.\frac{D^2 L}{L}\right|_*=4+8W_* b_{W*}/b_0
=\frac{4}{1-q_*^2 B_0/b_0^3}.}
```

For the free scalar it is 4. For $h=\sqrt{(1+q^2)(1+2W)}-1$ it is $`4/(1+q_*^2)`$. The material coefficient is also accessible in principle in the weak gradient response at zero momentum. In the frozen frame the squared longitudinal to transverse speed ratio at $q=0$ is $1+2W b_W/b$, by [the wave equation](Rods.md) and $h_{qW}=0$ there. Thus its initial slope fixes $2B_0/b_0$. **Independent knowledge of the same material, its charges and the other cosmic sources is essential** for a cross-check. Without that identification, this is a relation between observables in a model.

### A direct local measurement of the same number

There is a shorter and potentially more useful identity. Use the phase convention of [the rod calculation](Rods.md) and let $s_\perp$ be the speed of a wave whose **wavevector** is perpendicular to the spatial gradient of one mark. This is the speed of its wavefront in the frozen frame. In units of the weak speed the result at the minimum is

```math
\boxed{\left.\frac{D^2 (A^4\rho)}{A^4\rho}\right|_*=4s_{\perp *}^2.}
```

For a separate proof choose the sign of the momentum variable so $q>0$, transforming the energy accordingly. Write $F(q,g)=h(q,g^2/2)-qg$. The flux law gives $F_g=-b F_q$. At the crossing $F=F_q=F_g=0$. Differentiate that identity in each argument. Symmetry of the Hessian then gives

```math
\nabla^2F=h_{qq}
\begin{pmatrix}1&-b\\-b&b^2\end{pmatrix}.
```

Now $(Dq,Dg)=(-3q,-g)$, so the Hessian in this direction is $h_{qq}(-3q+bg)^2=4q^2h_{qq}$. Since $A^4 qg$ is constant, at the crossing the required normalized curvature is $4q^2 h_{qq}/(qg)=4b h_{qq}$. Independently the local wave equation gives $s_\perp^2=b h_{qq}$. This proof only needs the local derivatives and the crossing conditions.

There is also an angular test. Put $`w=s_{\perp *}^2`$, and let $\mu$ be the cosine of the wavevector angle to the gradient for the positive momentum convention. The Hessian entries give $g h_{qW}=1-w$ and $g^2 h_{WW}/b=w-1$. Hence
$$(s-(w-1)\mu)^2=w[1+(w-1)\mu^2].$$
Along the gradient the signed speeds are $-1$ and $2w-1$. Reversing the convention reverses the corresponding direction. For weak normalization $a=1$ and $`|q_*|=1`$, the free case has $s_\perp^2=1$ and normalized curvature 4. The nonlinear example has $s_\perp^2=1/2$, normalized curvature 2 and one stationary longitudinal phase root. This comparison assumes that a short wave of the specified mark can be isolated on the same background, with the metric held fixed in the principal part. It makes no assertion about a measured photon or the full coupled gravity spectrum.

[Lean algebra](../../collection/Joint-Geometry/Waves.lean) checks the Hessian contraction and angular polynomials. [Independent numerical derivatives](../../collection/Joint-Geometry/expansion.py) compare the density curve with the momentum response of the mark. The numerical check uses $h_\lambda=(\sqrt{(1+\lambda a q^2)(1+2\lambda W/a)}-1)/\lambda$ including its free limit. Negative $\lambda$ is sampled only in a regular local range. It is a mathematical test and does not impose a causal speed bound. The identity is a common consequence. of the assumed dynamics. It would become a test of nature if both quantities could be measured independently for the same sector.

## 4. What expansion does to a clock reading

For the free scalar $h=aq^2/2+W/a$, $\rho=2aP^2/A^6+2\kappa^2/(aA^2)$. If $c=0$ and there are no other sources, integrate $|dT/dA|=a|P|/(A^4 H)$ to obtain the exact remaining range
$$\boxed{|T_\infty-T(A)|=\frac{\sqrt{3\gamma a}}{2}
\mathrm{asinh}\left(\frac{a|P|}{\kappa A^2}\right).}$$
With $\kappa=0$ instead, the same free clock alone has logarithmically unbounded excursion and the three position labels disappear. The spatial gradients add energy, change the expansion and limit the range of this clock.

For a nonlinear law suppose $`0<m\le b\le M`$ on the rectangle from $(0,0)$ to $(q,W)$ at the current epoch, including the future path. Integrate first in $W$ at $q=0$, then in $q$ at fixed $W$. This gives
$$m W+q^2/(2M)\le h\le M W+q^2/(2m).$$
Use the corresponding upper and lower $H$ and $|\dot T|=|q|/b$. With $Z=\mathrm{asinh}(|P|/(\kappa A^2\sqrt{mM}))$, integration to unlimited expansion gives
$$\frac{\sqrt{3\gamma m}}{2M} Z\le |T_\infty-T(A)|
 \le\frac{\sqrt{3\gamma M}}{2m}Z.$$
The bounds coincide for constant $b$. The upper bound alone persists for extra nonnegative energy, including $c\ge0$, on a branch expanding to arbitrarily large $A$. This is a finite excursion of a specified field. Proper time can be infinite. Counting distinguishable readings requires a resolution assumption and a rule for resets, and other clocks can behave differently.

## 5. A test that does not require seeing the minimum

Differentiate $6\gamma H^2=4h+c$. Write $v=\dot T$. With only the marks and constant present,
$$-\gamma\dot H=\frac{q^2}{b}+\frac{2W b}{3},\qquad
v^2+\frac{\gamma\dot H}{q}v+\frac{\kappa^2}{3A^2}=0.$$
The two rate roots show why an expansion measurement generally cannot identify the clock speed uniquely. Positivity of $b$ gives
$$-\gamma\dot H\ \ge\ \frac{2|P|\kappa}{\sqrt3 A^4}.$$
This inequality also holds with separately conserved extra matter satisfying $\rho_{\rm extra}+p_{\rm extra}\ge0$, since its contribution is $(\rho_{\rm extra}+p_{\rm extra})/4$. The equality condition for this bound is different from the energy minimum. It is $v^2=\kappa^2/(3 A^2)$. [Distances](Distances.md) applies the integrated inequality to published sky summaries without estimating a derivative from neighbouring bins.
