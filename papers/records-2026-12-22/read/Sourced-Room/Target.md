[All studies](../../ORDER.md) · [Original source](../../collection/Sourced-Room/Target.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The geometry of the readings changes the answer

**Main comparison • Bounded Observer • 21 December 2026 • Conditional mathematical result**  
[Guide](README.md) · [Energy bound](Minimum.md) · [Clocks](TwoMeasurements.md) · [Numerical check](../../collection/Sourced-Room/target.txt)

## 1. Two distinct metrics

The [flat-label calculation](Minimum.md) allows the **spatial** geometry to vary, but uses the energy $|d\phi|^2$ of three canonically normalized scalar fields. It treats their possible joint readings as Euclidean. That is an additional choice. The [scalar classification](../Common-Cone/Scalars.md) permits an arbitrary positive field metric $G(\phi)$. At each fixed field value one can normalize it to identity. Doing that at one point does not remove its curvature.

Keep the physical space metric $h$ unknown. In the [covariant action](Dynamics.md) replace the scalar kinetic term by $-\tfrac12 G_{AB}(\phi)\partial_\mu\phi^A\partial^\mu\phi^B$. Let the mixed two-form obey $`dL=g\,d{\rm vol}_G`$. Use the same standardized clock, magnetic shift, Einstein equations and zero cosmological constant. The principal scalar wave operator is unchanged up to the positive field metric. Field-space connection terms enter the forces. This is an allowed change to the coupling law, **not** a relabelling of the same material. A reparametrization preserving $G$ as a tensor would leave the result unchanged.

The invariant scalar reading density is now defined by $`\phi^*d{\rm vol}_G=J\,d{\rm vol}_h`$. Again fix $J=a^3>0$ and $s=gJ\ne0$ on the initial slice. This fixes equal proper volume per unit of calibrated label volume. Comparing equal coordinate increments in an arbitrary uncalibrated chart would give a different experiment.

Use an isotropic target with geodesic distance $f$ from a specified reading and metric

```math
 d\sigma^2=df^2+S(f)^2 d\Omega^2,\qquad
 W(f)=\int_0^f S(x)^2\,dx,\qquad D(f)=W(f)/S(f)^2.
```

We use $S>0$ away from the centre, $S=f+O(f^3)$ with regular odd parity at zero. Take $L=gW(f)\omega$ for unit-sphere area form $\omega$. This is regular at the origin. Use the target ball $0\le f\le F$. The proper volume is $4\pi W(F)/J$. The physical size of a sphere and the proper distance to it have not been prescribed.

## 2. A replacement rule and a sharp threshold

On each level $f$, the coarea mass is now $4\pi S(f)^2/J$ and the shifted magnetic flux is $4\pi g W(f)$. The mean of $ub$ in [Minimum (2)](Minimum.md) is therefore
$$
             \boxed{P=sD(f).}
$$
The two tangent stretches still have product $J/u$. Every step of that inequality remains valid, including the error squares. Thus

```math
 E_{\rm mat}\ge\frac{4\pi}{J}\int_0^F S(f)^2\,[w^2/2+H(sD(f))]\,df .
```

Equality requires, and before imposing gravity is realized by,
$$
 U^4-JU=s^2D^2,\quad U\ge a,\quad H=U^2+J/(2U),\qquad
 d\ell=df/U,\qquad r=S\sqrt{U/J},\qquad
 \widehat B_\ell=gW/r^2=sD/U . \tag{1}
$$
Here $\widehat B_\ell$ is the signed component along the outward proper radial unit vector. The ordinary Maxwell field can be zero. The pullback of $L$ gives the entire shifted magnetic flux. The clock and the triplet have the same initial velocities as before.

At fixed density ceiling $\rho_{\max}>\rho_0$ let $U_c$ solve $w^2/2+U_c^2+J/(2U_c)=\rho_{\max}$. Write $P_c=\sqrt{U_c^4-JU_c}$. The necessary local budget for an entire ball is

```math
            |s|\sup_{0<f\le F}D(f)\le P_c. \tag{2}
```

It becomes sufficient whenever (1) admits the Einstein completion. We give two such cases next. For $\rho_{\max}=\rho_0$ a nonzero $s$ already exceeds the budget on any positive ball.

## 3. Flat versus hyperbolic label space

For the flat target $S=f$, $D=f/3$. Condition (2) gives the finite bound $F\le 3P_c/|s|$. For the complete hyperbolic target of curvature $-b^2$, $b>0$, one has

```math
 S=\sinh(bf)/b,\qquad
 D=\frac{\coth(bf)-bf\,\mathrm{csch}^2(bf)}{2b}.
```

Here $D$ starts as $f/3$ and increases strictly to $1/(2b)$. Its derivative is $\mathrm{csch}^2(bf)(bf\coth(bf)-1)>0$, by differentiating $x\cosh x-\sinh x$ for $x>0$. Hence for these data the **entire label space fits a finite local density budget** exactly when
$$
 \boxed{ b\ge b_{\min}=\frac{|s|}{2P_c}.} \tag{3}
$$
The sufficiency includes the gravitational check below. For $`0<b<b_{\min}`$ the family instead has a unique finite limiting label radius prescribed by (2). Equality in (3) reaches the cap only asymptotically. A positive-curvature round target has $S=\sin(\sqrt\kappa f)/\sqrt\kappa$ up to the antipode. Its $D$ diverges approaching the antipode. A globally smooth $L$ with $`dL=g\,d{\rm vol}_G`$ on a whole closed target would also violate Stokes' theorem for nonzero $g$.

## 4. Does the hyperbolic example solve gravity with bounded expansion?

Write $U_f$ for $dU/df$. The area derivative and logarithmic derivative are
$$
 p=dr/d\ell=\frac{U^{3/2}}{\sqrt J}\left(S'+\frac{SU_f}{2U}\right),
 \qquad \frac{p}{r}=U\frac{S'}S+\frac12 U_f.
$$
Here $S'$ is the derivative with respect to $f$. For either flat or hyperbolic labels $p\ge1$ by $S'\ge1$, $U\ge a$ and $U_f\ge0$. Equation (4) of [Geometry](Geometry.md) therefore supplies real smooth $v$ and $b_K$ satisfying the momentum and Hamiltonian constraints. The near-centre expansion for any constant target sectional curvature $\kappa$ is
$$
 S=f-\kappa f^3/6+O(f^5),\quad D=f/3+O(f^3),\quad
 p=1+\frac{5s^2 f^2}{54a^4}-\frac{\kappa f^2}{2}+O(f^4),\qquad
 k_c=\kappa a^2-\frac{5s^2}{27a^2}. \tag{4}
$$
This is regular and gives positive central $v^2$ in the two cases. For positive target curvature we make no general sufficiency claim.

For a hyperbolic target let
$$
 U_\infty^4-JU_\infty=s^2/(4b^2),\qquad
 \rho_\infty=w^2/2+U_\infty^2+J/(2U_\infty).
$$
The asymptotic density is finite. The stretches $U,\sqrt{J/U}$ and $\widehat B_\ell$ stay bounded. Since $U\le U_\infty$, proper distance to the end is infinite. The metric has a regular centre, positive $r$ on the end and compact spherical sections. It is a complete spatial initial metric. Differentiation of the explicit $D$ and the regular root shows $U_f,U_{ff}\to0$. Thus $p/r\to b U_\infty$ and its proper derivative tends to zero. The two physical spatial sectional curvatures tend to the **same negative value** $-b^2 U_\infty^2$.

In the mass equation $\mu/r^3\to \rho_\infty/3$ by integrating the density. Moreover $`r\,d(\mu/r^3)/dr=\rho-3\mu/r^3\to0`$. The same logarithmic derivative of $(p^2-1)/r^2$ tends to zero by the preceding limits and $p/r\to bU_\infty>0$. It follows that
$$
 v,\ b_K\longrightarrow \pm\sqrt{b^2U_\infty^2+\rho_\infty/3}.
$$
All these functions are continuous on finite intervals, so the two extrinsic eigenvalues are globally bounded. The construction of the spherical matter equations in [Dynamics](Dynamics.md) uses only that the shifted two-form is a multiple of sphere area. Here that multiple is $gW(f)$. The regular field metric adds the usual wave-map connection terms. A local development on compact interior regions follows by the same hyperbolic formulation. No uniform global existence time has been shown.

**The conclusion concerns a complete initial slice.** It has infinite total energy and volume. Since $\mu/r\ge\rho_0r^2/3$, an observer at the centre does not thereby gain unlimited two-way access. The marginal-sphere calculation of [Geometry §4](Geometry.md) still applies. Bounded local density, finite total resources and causal access are three separate conditions.

## 5. A shape-independent necessity test in label space

The ratio in (2) has a formulation independent of concentric spheres. On any calibrated target domain covered once let $Y$ be the target vector whose contraction with target volume is the pushforward of the shifted magnetic two-form. With $A=d\phi$ the oriented linear map between orthonormal frames,

```math
            \mathrm{div}_G Y=g,\qquad A\widehat B=JY .
```

At each point choose the unit target covector along $Y$ when $Y\ne0$ and any unit covector otherwise. The pulled-back covector has length $u>0$. Project $\widehat B$ onto its unit normal to get $b_{\rm loc}$. Then $u b_{\rm loc}=J|Y|$. The two tangent stretches have product $J/u$ regardless of whether that covector field comes from a global radial coordinate. [Minimum (2)](Minimum.md) with $P=J|Y|$ proves
$$
                  \rho\ge w^2/2+H(J|Y|).
$$
In particular the density cap forces $|Y|\le P_c/J$. Integrate the target divergence over *any* smooth compact subdomain $D_0$ to obtain

```math
        |s|\,\mathrm{Vol}_G D_0\le P_c\,\mathrm{Area}_G\partial D_0 .
```

Equivalently the infimum of area divided by volume must be at least $|s|/P_c$. Flat space fails on large balls. Hyperbolic three-space has infimum $2b$ here. Large balls give the upper bound from the limit of $1/D$. For the other direction use the regular radial vector $D(f)\partial_f$ of divergence one and norm at most $1/(2b)$, then integrate over every such domain. This proves the same threshold from the two sides. The connection with continuous flow and cut bounds is described in [Context](Context.md).

We claim sufficiency including gravity only where a construction has been given. The argument does not classify all possible target metrics. In particular it cannot select hyperbolic space uniquely from boundedness. The [two-measurement comparison](TwoMeasurements.md) gives a local way to distinguish the two curvatures in this model.
