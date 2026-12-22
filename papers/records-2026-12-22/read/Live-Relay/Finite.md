[All studies](../../ORDER.md) · [Original source](../../collection/Live-Relay/Finite.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A finite home for the optimal ball

[Guide](README.md) · [Expansion bound](../Reading-Law/Budget.md) · [Homogeneous data](../Reading-Law/Examples.md) · [Numerical checks](../../collection/Live-Relay/finite.py)

**Any finite ball of the optimal expanding data fits both a closed three-sphere and a complete asymptotically flat slice.** The same local energy cap and the same maximum absolute expansion hold everywhere. Finite proper energy alone forces the integrated *signed* source to vanish for this target under the cap. The exterior therefore consumes at least a fixed multiple of the energy inside. The constructions achieve this order. The mass seen at spatial infinity costs another power of area radius in the monotone spherical construction. Allowing a neck makes that mass arbitrarily small at fixed core size.

## 1. A necessary cost without symmetry

Use $8\pi G_{\rm Newton}=1$, $J=a^3>0$, $w>0$, $s=gJ\ne0$ and the [optimal parameters](../Reading-Law/Budget.md)

```math
 t_*=\min(2\rho_{\rm cap}-3a^2-w^2,\sqrt{3/2}\,|s|)>0,\qquad
 \rho_*=(3a^2+w^2+t_*)/2,\quad
 k=|s|/(2\sqrt{t_*}),\quad v_0^2=\rho_*/3,\quad H^2=k^2+v_0^2 .
```

Take positive roots. Keep the [same material metric and two-form](../Reading-Law/Examples.md) everywhere,

```math
 P=2k/a,\qquad G=dz^2+e^{Pz}(dx^2+dy^2),\qquad
 L=(g/P)e^{Pz}dx\wedge dy,\qquad dL=g\,d{\rm vol}_G .
```

The norm $`|L|_G=|g|/P`$ is bounded globally. Let $j$ be the signed proper Jacobian of the scalar map $\phi$. Then the shifted source is $gj$ and

```math
 |j|\le (2\rho/3)^{3/2},\qquad
 |\phi^*L|\le |L|_G |d\phi|^2/2\le |L|_G\rho .
```

On a complete boundaryless slice of finite proper matter energy $`\int\rho\,dV`$, with $\rho\le\rho_{\rm cap}$, both are integrable. Integrate $`d(\phi^*L)=gj\,dV`$ against distance cutoffs equal to one through radius $D$, zero past $2D$, with weak gradient bounded by $2/D$. The error is at most $`2|L|_G\int\rho\,dV/D`$. Taking $D$ to infinity gives $`\int j\,dV=0`$. The compact case follows by Stokes directly. This argument also allows a closed ordinary magnetic two-form.

In a homogeneous core of proper radius $R$, write
$$
 S(u)=\sinh(ku)/k,\qquad r_R=S(R),\qquad
 V_R=4\pi\int_0^R S(u)^2du=\pi[\sinh(2kR)-2kR]/k^3 .
$$
Here $j=J$, hence

```math
 \boxed{\displaystyle E_{\rm outside}\ge
    \frac{(3/2)^{3/2} J}{\sqrt{\rho_{\rm cap}}}\, V_R .}
```

A regular map of one orientation everywhere is impossible. Even a noncompact end cannot dispose of the source for free. The proof uses the bounded primitive on this particular target.

## 2. Exact fields and gravitational constraints

Let $h=d\ell^2+r(\ell)^2d\Omega^2$, $p=r'$, with primes denoting proper distance derivatives. Into geodesic polar coordinates of $G$ send the angle to itself and the radius to $a f(\ell)$. Because the target curvature is $-k^2/a^2$, set $Z=S(f)/r$. The three stretches are $a(|f'|,Z,Z)$. Set the ordinary field, electric displacement and normal material velocities to zero. The [shifted field law](../Sourced-Room/Target.md) gives

```math
 j=Jf'Z^2,\qquad |\widehat B|^2=|\phi^*L|^2\le t_* Z^2\max(f'^2,Z^2).
```

This is the largest squared two-direction stretch times $`|L|_G^2`$. For $0\le\ell\le R$ set $f=\ell,\ r=S(\ell),\ K=Hh$. The inequality is then equality. Keep the clock spatially constant and choose its normal velocity from the desired radial density,

```math
 w_{\rm loc}=\sqrt{2\rho-a^2(f'^2+2Z^2)-|\phi^*L|^2}.
```

In the core $`\rho=\rho_*`$ and $w_{\rm loc}=w$. Outside, the actual norm can depend on angle, and the normal velocity compensates for it. No gradient of the normal velocity enters the initial energy. Gauss holds and the initial momentum density vanishes. Only the gravitational data, energy and current need spherical symmetry here. At $`\rho=\rho_*`$, the inequalities $|f'|,Z\le1$ guarantee $w_{\rm loc}\ge w$.

Write $v,b_K$ for the angular and radial eigenvalues of $K$. The [two spherical constraints](../Sourced-Room/Geometry.md#2-construct-both-einstein-constraints) give
$$
 v'=\frac p r(b_K-v),\qquad
 \frac{1-p^2-2rp'}{r^2}+v^2+2b_Kv=\rho,\qquad
 \mu=r(1-p^2+r^2v^2),\quad \mu'=\rho r^2p .
$$
For constant $`\rho_*`$ use
$$
 v^2=v_0^2+(p^2-1)/r^2,\qquad
 b_K=v+\frac{p'/r-(p^2-1)/r^2}{v}.
$$
These solve both equations by substitution even where $p=0$, provided $v>0$. In the core $v=b_K=H$.

## 3. The common collar and a closed solution

Fix length units in the profiles below. Use a smooth increasing step $C$ from zero to one on $[0,1]$, constant outside, with $C(x)+C(1-x)=1$. We may enlarge a small prescribed ball to work at sufficiently large $R$. Keep $`\rho=\rho_*`$.

* For one length unit beyond $R$, keep the metric hyperbolic and choose $f'=1-C(\ell-R)$. This ends at $F=R+1/2$. Hold $f=F$ through the rest of the collar. Throughout, $Z,|f'|\le1$.
* Over another fixed length $L_c$, with local distance $u$, set $y=k[1-C(u/L_c)]$, $p=\sqrt{1+r^2y^2}$. Choose $L_c$ large enough that $`|y'|\le\rho_*`$. At the far edge $p=1$ and $r=r_1=\Theta(r_R)$, since $p\le 1+kr$ for a fixed length. Substitution gives
$$
 v=\sqrt{v_0^2+y^2},\qquad
 \theta=b_K+2v=3v+\frac{ryy'}{pv},\qquad 0\le\theta\le3H ,
$$
using $ry\le p$ and $|y'|\le3v_0^2$.

For a closed solution insert a turn of length two with $p=1-2C(u/2)$ and $f=F$. The radius stays above or equal to $r_1$ and returns to it by symmetry. Attach a reflected copy of the collar and core. On the turn $v_0/2\le v\le v_0$ for large $R$. Since $p'\le0$ is bounded,
$$
 0\le \theta=3v+\frac{p'/r+(1-p^2)/r^2}{v}
 \le 2v+v_0^2/v\le 3v_0
$$
for large $R$. The polar data are smooth at both centres, and the profiles join to all orders. This is a smooth $S^3$ with two optimal balls of opposite signed source and a region where $j=0$. The constant density and fixed extra length give total proper matter energy $\Theta(r_R^2)$ as $R\to\infty$.

## 4. A single asymptotically flat end

Instead continue from the common collar with $p=1$, so $r=r_1+u$. The material radius must descend from $aF$ to zero. A constant descent speed over distance of order $F$ could cost order $F r_R^2$ in proper energy. Slow the descent as the tangential stretches become small.

Put $f=F-z$ with
$$
 \epsilon=(1+F)^{-1},\qquad A(z)=\frac{e^{-kz}+\epsilon}{1+\epsilon},\qquad
 \mathcal L=\int_0^F \frac{dz}{A(z)},\qquad
 \frac{dz}{du}=C(u)C(\mathcal L+1-u) A(z),\qquad z(0)=0 .
$$
For large $R$, $\mathcal L>1$ and the product of steps integrates to exactly $\mathcal L$ on $[0,\mathcal L+1]$. Thus $z$ reaches $F$ flat at the endpoint. We have $Z\le S(F-z)/S(F)\le e^{-kz}\le A(z)$. Use

```math
 2\rho=(w^2+a^2)A(z)^2+(2a^2+t_*) e^{-2kz}.
```

The density starts at $`\rho_*`$, decreases, and gives $w_{\rm loc}\ge wA>0$. At the end of this interval $f=0$ and the clock velocity is independent of angle. Taper that velocity to zero with $1-C$ over one further unit. All matter energy then vanishes. Smoothness at the final zero follows by prescribing the velocity itself there.

Since $\mathcal L=O(F^2)$, the entire return occurs at $r=\Theta(r_R)$. Also

```math
 \int_0^{\mathcal L+1} A(z(u))^2du
 \le 2+\int_0^F A(z)\,dz\le 3+1/k .
```

Consequently $E_{\rm outside}=O(r_R^2)$, matching the order of the lower bound in §1. The integrated signed source cancels exactly since $jr^2=J f' S(f)^2$.

Continue $\mu_r=\rho r^2$ from $\mu(r_1)=v_0^2r_1^3$ and set $v=\sqrt{\mu/r^3}$, $b_K=v+rv_r$. Monotonicity of the density gives $`\rho\le3v^2\le\rho_*`$ and $\theta=(\rho+3v^2)/(2v)\le3v_0$. The constant vacuum value satisfies
$$
 \mu_\infty=v_0^2r_1^3+O(r_R^2).
$$
Continue $p=1$ in vacuum to $r_t$ far beyond $\mu_\infty$ and the matter. Use the [vacuum transition](../Sourced-Room/Geometry.md#3-an-asymptotically-flat-completion-with-no-wall)

```math
 \zeta=1-C(r/r_t-1),\qquad
 v=\sqrt{\mu_\infty/r^3}\,\zeta,\qquad
 p=\sqrt{1-\mu_\infty(1-\zeta^2)/r},\qquad b_K=v+rv_r .
```

This keeps $\mu$ fixed and $p>0$. The trace $\sqrt{\mu_\infty/r^3}(3\zeta/2+r\zeta_r)$ has absolute value below $3H$ for sufficiently large $r_t$. The end is exactly time-symmetric Schwarzschild past $2r_t$. It is complete, and
$$
 2G_{\rm Newton} M_{\rm ADM}=\mu_\infty=\Theta(r_R^3).
$$
This order is forced for spherical gravitational data with nondecreasing radius, zero current, nonnegative density and standard asymptotically flat falloff. Indeed $\mu(R)=v_0^2r_R^3$ cannot decrease. This mass comparison uses different hypotheses from the symmetry-free return bound.

## 5. An arbitrarily small mass at infinity if the radius can turn

The monotonicity restriction matters even with **both** local caps enforced. For each sufficiently large fixed core we can give a one-ended asymptotically flat completion with arbitrarily small positive ADM mass. It has a large interior behind a minimal sphere. The proper matter energy is still of order $r_R^2$, uniformly in the final mass parameter.

Start with the closed construction through its turn, where $p$ reaches $-1$. Replace the reflected half as follows. Keep $`\rho=\rho_*`$ for now. Use fresh proper distance $u$ from the end of the turn and set
$$
 f'=-C(u)C(F+1-u),\qquad
 p=-\sqrt{1+r^2y^2},\qquad y_c=k/4 .
$$
The material radius descends from $F$ to zero in length $F+1$ and stays zero. Hold $y=0$ for the first unit, increase it smoothly to $y_c$ over a fixed length, then hold it there until $r$ reaches a fixed large radius $r_b$. Smoothly reduce $y$ to zero over another fixed length and keep $p=-1$ thereafter until the next step. Both ramps can be chosen with

```math
 |y'|\le \min\big(3v_0^2,\,3v_0(H-\sqrt{v_0^2+y_c^2})\big).
```

The trace formula in §3 still holds with $p<0$, so $0\le\theta\le3H$. Choose $r_b$ sufficiently large that the final ramp ends above $1/v_0$, possible since $|p|\le 1+y_c r$ throughout.

To check that $f$ has already reached zero at $r_b$, take $r_b>4/k$. Before reaching it, $|(\log r)'|\le k/2$, whereas $\log r_1=kR+O(1)$. Thus $r$ is still exponentially large at $u=F+1$ for large $R$. On the first unit $r\ge r_1-1>S(F)$, on $1\le u\le F$ the logarithmic derivative of $S(f)$ is at most $-k$, and on the last unit $f\le1$. Hence $Z\le1$ everywhere. The clock prescription works, and the signed source cancels. The extra integral $\int r^2d\ell$ is $O(r_R^2)$ since outside the fixed ramps $|r'|\ge y_c r$ on the long descent and all subsequent matter lies at bounded radius.

With only the clock left, continue inward to $r_a=1/(2v_0)$. Reduce $v$ from $v_0$ to zero according to

```math
 v=v_0 C\big(1+\log(r/r_a)/A_0\big),\qquad
 p=-\sqrt{1-(v_0^2-v^2)r^2},\qquad b_K=v+rv_r
 \quad(0<r\le r_a).
```

This keeps $\mu=v_0^2r^3$ and $|p|\ge\sqrt{3}/2$. Choose the fixed $A_0$ large enough that $rv_r\le3(H-v_0)$, hence $0\le\theta\le3H$. By $r_s=r_a e^{-A_0}$, $K=0$.

Finally choose any $`0<2d<r_s`$. For $r\le2d$ set $`w_{\rm loc}=\sqrt{2\rho_*}\,C((r-d)/d)`$, $\rho=w_{\rm loc}^2/2$ and integrate $\mu_r=\rho r^2$ inward from $\mu(2d)=v_0^2(2d)^3$, with $p=-\sqrt{1-\mu/r}$. Through $d\le r\le 2d$ one has $\mu/r\le8v_0^2d^2<1/2$. The remaining vacuum mass parameter obeys
$$
 v_0^2d^3\le\mu_\infty=\mu(d)\le 8v_0^2d^3 .
$$
Continue the time-symmetric vacuum solution down to $r=\mu_\infty$ and back up to infinity. The equation $r''=\mu_\infty/(2r^2)$ gives a smooth strict minimum there. This single end has $2G_{\rm Newton} M_{\rm ADM}=\mu_\infty\to0$ as $d\to0$. The tangential sectional curvature at the minimum is $1/\mu_\infty^2$. The small mass limit thus loses uniform curvature control despite the fixed local bounds on matter and expansion.

## 6. Limits of the preparation

All three constructions attain $\sup|\theta|/3=H$ because they preserve the optimal core exactly. This makes no assertion that $H$ minimizes expansion over arbitrary finite neutral preparations. The original calibration and positive Jacobian conditions are required only in the core. The scalar and gauge equations remain meaningful at a fold, where material coordinates fail.

The null expansions of core spheres are $2(H\pm p/r)$. At $r>1/v_0$ both are positive. Reversing $K$ gives two negative expansions there. On the asymptotically flat construction with large $R$ there is another marginal sphere at $r=\mu_\infty$ in the vacuum collar. These checks concern initial data. They give neither an event horizon location nor a guarantee that a signal can traverse the ball. By local geometric uniqueness the matched core follows the [homogeneous evolution](../Reading-Law/Dynamics.md) in its domain of dependence, up to gauge and for as long as both smooth developments exist there.

The [numerical check](../../collection/Live-Relay/finite.py) takes $a=w=s=1$ and $`t_*=\sqrt{3/2}`$, checks the clock margin using the least favorable two-form orientation and samples the trace bounds. At $R=20$, doubling the mesh density from 200 to 400 steps per unit reduced the relative signed-volume cancellation error from $9.98\times10^{-7}$ to $2.50\times10^{-7}$. The constructions and order bounds above use the continuous profiles.
