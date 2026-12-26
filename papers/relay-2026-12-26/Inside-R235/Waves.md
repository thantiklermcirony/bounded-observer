# The same shrinking ripple, a fixed difference in matter

**Daniel John Murray · The Bounded Observer · R235 · Analytical example**

[Guide](README.md) · [Two clocks](Clocks.md) · [Relay chain](Transport.md) · [Literature](Prior.md) · [Try the model](index.html)

## 1 · The effect is present in exact Einstein histories

Use null coordinates $u=(t-z)/\sqrt2$, $v=(t+z)/\sqrt2$, two transverse coordinates $x$, $0\le u\le1$ and units $8\pi G=1$. Consider

```math
 ds^2=2du\,dv-dx^T H_N(u)dx,\qquad H_N=a^2 M_N,\quad a=\cos u,
```

```math
 M_N=rI+\delta Q,\quad
 Q=\begin{pmatrix}\cos(2Nu)&\sin(2Nu)\\\sin(2Nu)&-\cos(2Nu)\end{pmatrix},
 \qquad \delta=c/N,\quad r=\sqrt{1+\delta^2},\quad 0<c\le1.
```

The background uses $M=I$ with the same $a$. This is the circular geometry of [Cropp and Visser, equations 41–44](https://arxiv.org/pdf/1004.2734#page=8), with signature reversed and the envelope held fixed when matter is present. The metric itself is an established solution family.

Since $Q^2=I$, $\det M=1$ and $M^{-1}=rI-\delta Q$. The only potentially nonzero Ricci component for a Rosen wave is

$$
 R_{uu}=-\tfrac12\mathrm{tr}(H^{-1}H'')+\tfrac14\mathrm{tr}((H^{-1}H')^2)
       =-2a''/a-\tfrac14\mathrm{tr}((M^{-1}M')^2).
$$

In a basis diagonalizing $Q$ the derivative $Q'$ is off-diagonal with entries of magnitude $2N$. Thus $(M^{-1}M')^2=4c^2 I$. The scalar curvature vanishes because $du$ is null. The material source is $`T=G=2(1-c^2)\,du^2`$ and is conserved. For example take a source-free null electromagnetic field $F=du\wedge f_i(u)dx^i$ with $`f=\sqrt{2(1-c^2)}\,H^{1/2}e_1`$. It is closed, has only $v,i$ contravariant components depending only on $u$, and has $T_{uu}=f^T H^{-1}f$ in the electromagnetic normalization of [the endpoint paper](Inversion.md).

At fixed spatial labels the geodesic observer has unit tangent $\partial_t$. Its material energy is $1-c^2$ in the wave and 1 in the background. At $c=1$ every member of the sequence is vacuum. The induced spatial volume factor at fixed $t$ is exactly $a^2$ in both geometries. Thus any nonzero smooth nonnegative window gives an energy gap $`c^2\int w a^2\,d^3x`$ **independent of frequency**. This holds for fixed tubes contained in the region, without taking a weak average. The frame is marked. The presence versus absence of Ricci curvature in the vacuum comparison cannot be removed by a coordinate change.

### Where the hyperbolic geometry occurs

Write a unit-determinant positive transverse matrix as $`M=\cosh X\,I+\sinh X\,Q(\theta)`$ with the angle replacing $2Nu$ in $Q$. Then the invariant squared line element $\mathrm{tr}((M^{-1}dM)^2)/2$ is $`dX^2+\sinh^2 X\,d\theta^2`$. This is a hyperbolic plane of possible distortions. The curve here has radius $\mathrm{arsinh}(c/N)$ and speed $2c$. The radius tends to zero. Its squared speed divided by four is exactly the missing material fraction $c^2$. The first quantity is a displacement in this space. The second is information about the path through it. At small radius an ordinary flat tangent-plane approximation also has this displacement versus speed distinction. This is no measurement of global cosmic spatial curvature.

## 2 · What coarse clocks miss

The metrics converge uniformly at rate $O(1/N)$ and their first derivatives stay bounded. Use [section 3 of the clock proof](Clocks.md) on a sufficiently short common setup. Along a maximizer in either metric both proper-time integrands are bounded away from the light cone. Their difference is $O(1/N)$, giving $|\Delta T|\le C\ell/N$. At the same time $|\Delta C|\le C\ell^2$ by the uniform first derivative bound, so

$$
 \frac{|\Delta C|}{\ell^2 L(\ell)}
 \le C\frac{\min(1,1/(N\ell))}{L(\ell)}.
$$

As soon as $L(\ell)\to\infty$ at short scales the records converge, uniformly even before spatial averaging. For $L=\ell^{-\beta}$ with $0<\beta\le1$ the bound is $O(N^{-\beta})$ on unit-bounded scales. This explains why a finite comparison has to specify **both** the baselines and the precision. In the ideal plane-wave models these clocks are test observers. [The separate device family](Device.md) deals with gravitating timelike carriers.

## 3 · An explicit resolving comparison

One clock takes a straight-label displacement at transverse coordinate velocity $w e_1$ with fixed longitudinal position. The other leg is at rest in the labels. Both legs take coordinate duration $\ell$. Each uses a maximizing timelike geodesic between the indicated endpoints. Let $h=\ell/\sqrt2$ and define

```math
 J_N(u,h)=h^{-1}\int_u^{u+h}H_N(s)^{-1}ds,\qquad
 P_N(u,h)=\sqrt{1-w^2 (J_N^{-1})_{11}} .
```

Choose $w$ sufficiently small for a uniform timelike margin. Then $T_N=\ell P_N$. To see this, along the geodesic the transverse momentum $`p=H\,dx/du`$ is constant and $hJ_Np=\ell w e_1$. The squared proper time is $2\Delta u\Delta v-\Delta x^TJ_N^{-1}\Delta x$ by the norm equation. This is also maximal by minimizing the transverse quadratic integral at fixed displacement and using concavity of the square root. The rest leg has duration $\ell$ in both histories.

If $P_0$ denotes the background value, the comparison of the two stored differences divided by $\ell^2$ is

$$
 R_N=\frac{(P_N-P_0)(u+h,h)-(P_N-P_0)(u,h)}{\ell}.
$$

Take $h=\alpha/N$ with fixed $\alpha>0$. Put $r_0(u)=\sqrt{1-w^2a(u)^2}$ and $\mathrm{sinc}(\alpha)=\sin(\alpha)/\alpha$. In the compact interior, uniformly in starting phase,

```math
 (P_N-P_0)(u,h)=
 -\frac{w^2 a^2 c}{2r_0 N}\,\mathrm{sinc}(\alpha)\cos(2Nu+\alpha)+O(N^{-2}).
```

Indeed $J_0$ is scalar. In $J_N-J_0$, the diagonal offset is $O(N^{-2})$, and replacing $a^{-2}(s)$ by $a^{-2}(u)$ in the oscillatory term costs $O(h/N)$. Averaging the oscillation gives the sinc factor. Linearizing the inverse and square root at $J_0$ gives the formula. Subtracting at the two starts gives

```math
 \boxed{\displaystyle
 R_N=\frac{w^2 c\,a^2}{\sqrt2\,r_0}\,
 \mathrm{sinc}^2(\alpha)\sin(2Nu+2\alpha)+O(N^{-1}) .}
```

For $\alpha\notin\pi\mathbb Z$ the spatial root mean square on a fixed patch has a nonzero limit by periodic averaging of the square. For $\alpha=\pi$ one leg covers a whole period and the leading term disappears. For a particular starting phase a sine zero also hides the leading effect. A set of starting locations or two phase offsets avoids that accidental cancellation when the frequency is known. At the fixed start $u=0$, $w=1/2$, $c=1$ and $\alpha=\pi/4$ the limit is about 0.16546. The **raw** signal is smaller by a factor of $\ell^2$.

[The code](clocks.py) reconstructs the exact endpoint formula by numerical quadrature and compares the finite signal with the asymptotic one. The same calculation checks velocity fan inversion and spatial quadratic error scaling. [The interactive comparison](index.html) uses the integrated metric. The frequency and phase are supplied to this test. Inferring them on an unrestricted unknown profile is a different problem.
