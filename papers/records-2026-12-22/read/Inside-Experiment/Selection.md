[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Experiment/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which gravitational response is consistent with moving records?

[Guide](README.md) · [Evolution](Evolution.md) · [The exchange](Exchange.md) · [Tests](Checks.md)

## Result and scope

In a plane-symmetric sector with freely falling material carriers and freely moving light, ask for a local response law that treats the same total stress identically regardless of how an observer decomposes it. Specify the regularity, source freedom and vacuum assumptions below. Propagating the spatial constraints then forces a mass balance and leaves **one function of the transverse sectional curvature**. An independent rule about how two beams combine in the longitudinal tidal acceleration selects the Einstein equations in this sector, with two constants left undetermined. Without that extra rule, a nonlinear family carries the same signed record through a complete exchange.

The balance is related to the generalized Misner–Sharp mass and Kodama current of [Maeda and Nozawa](https://arxiv.org/abs/0709.1199). Here we work backwards from stress response and compatibility of the reduced equations. The nonlinear examples are laws on this symmetry class. They have no asserted generally covariant extension in four spacetime dimensions. In particular, formal reduced curvature polynomials do not settle the issues raised by [Arrechea, Delhom and Jiménez-Cano](https://arxiv.org/abs/2004.12998).

## 1. What is supplied

1. A Lorentzian two-dimensional base with transverse flat symmetry orbits, metric $ds^2=g_{ab}dx^a dx^b+r^2(dx_1^2+dx_2^2)$, $r>0$. A torus can make the area finite. Plane symmetry and two transverse dimensions are restrictions on the test problem. No background Euclidean metric for the full spatial slice is imposed.
2. A conserved geodesic dust congruence and two separately conserved radial null streams. In the orthonormal frame $(u,n)$ of the dust their base stress is

```math
 T_{ab}=\begin{pmatrix} B+Q&-J\\-J&Q\end{pmatrix},\quad
 B>0,\quad Q=P_++P_-,\quad J=P_+-P_- .
```

Both $P_\pm$ may be varied independently and positively. The transverse stresses vanish. The laws extend continuously to zero densities. The internal exchange considered here preserves each stream's energy and momentum. Its special interaction is described in [Action](Action.md).
3. In this class the symmetric Hessian $S_{ab}=\nabla_a\nabla_b r$ and the scalar base curvature are smooth **algebraic** functions of the metric, $r$, its first derivatives and the total stress at the point. No extra propagating field, preferred frame, separate species labels, orientation dependence or stress gradients enter these responses. Require ordinary tensor covariance on the base and invariance under constant changes of transverse coordinate normalization. Assume a connected regular branch, with dependence on the gradient through the usual smooth Lorentz invariants. These are substantial hypotheses about locality and gravity.
4. In vacuum $S_{ab}\ell^a\ell^b=0$ for both base null directions. This says an affine radial null tangent sees zero second derivative of $r$ in the empty plane-symmetric sector. It excludes an extra source of vacuum focusing. Assume nonvanishing attractive response to radial null stress. These two conditions are physical inputs.
5. The equations must accommodate arbitrary smooth local density profiles with freely specifiable first spatial derivatives in the interior of the matter cone, and keep the constraints consistent for all such data. No global periodicity is required for this local argument. The periodic numerical examples separately obey a zero net momentum condition.

We do **not** assume linear dependence on stress in the following derivation. We use a separate, explicitly identified additivity test in §5.

## 2. Why the Hessian response is linear in stress

In a local synchronous comoving chart let $g=-dt^2+a^2dz^2$, $D=a^{-1}\partial_z$, $H=\dot a/a$, $U=\dot r$, $V=Dr$ and $K=U^2-V^2$. Then
$$
 \dot U=S_{uu},\quad \dot V=S_{un},\quad
 DU-HV=S_{un},\quad DV-HU=S_{nn},\quad
 [\partial_t,D]=-HD.
$$
The only matter time derivatives containing spatial gradients come from null transport and involve $D P_\pm$. In particular $\dot B=-(H+2U/r)B$ contains no $DB$. Differentiate the last two spatial constraints in time. The coefficients of the freely variable $DB$ are exactly the partial derivatives of $S_{uu}$ and $S_{un}$ with respect to $B$ at fixed frame, geometry and other densities. The right sides' time derivatives have no such term by algebraic response. Thus both coefficients vanish.

At fixed total stress and geometry let $L$ be the derivative of the Hessian response with respect to the symmetric tensor $T$. A variation of $B$ alone is the covariant tensor $u^\flat\otimes u^\flat$. The result says $L(u^\flat\otimes u^\flat)$ has only a spatial component in this frame. This holds for an **open set of boosted frames at the same $T$**. Indeed $`B=-\mathrm{tr}_g T`$ is fixed, and after subtracting dust in any sufficiently nearby frame the traceless remainder still has two strictly positive null coefficients. Universality of the response means the derivative is the same linear map in all these comparisons.

The involution $`\mathcal R(X)=X-g\mathrm{tr}_g X`$ maps the unit timelike dyad to the orthogonal spacelike dyad. Hence $\mathcal R L$ sends every timelike dyad in an open arc to a multiple of itself. In a fixed basis the projective curve is $(1,s,s^2)$, after removing the common normalization. For a linear map preserving each such line, the first output is a quadratic $p(s)$ and the next two are $s p(s),s^2p(s)$. Degrees force $p$ to be constant. Thus $\mathcal R L$ is scalar on all three independent components.

The scalar is independent of stress. In tensor coordinates the Jacobian of $\mathcal R S$ is a scalar times the identity. Equality of mixed partials in different coordinate directions makes every derivative of that scalar zero. Integrate on the connected interior of the stress cone and take the vacuum limit. The vacuum hypothesis forces a multiple of the base metric because the quadratic form vanishes on both null lines. Consequently there are scalar functions $F$ and $`g_*`$ with $`g_*>0`$ for which

```math
 \boxed{ S_{ab}=F(r,K)g_{ab}-g_*(r,K)
                  (T_{ab}-g_{ab}\mathrm{tr}_g T) . } \tag{1}
```

In particular $`\dot U=-F-g_*Q`$, $`\dot V=g_*J`$, $`DV=HU+F-g_*(B+Q)`$. Distinguishing the metric $g$ from the coupling $`g_*`$ matters. From here on write $`b=g_*`$.

## 3. Energy balance follows from consistency

Define
$$
 L_1=V(B+Q)+U J,\qquad L_0=UQ+VJ .
$$
Use the transport equations from [Evolution](Evolution.md) and (1). Differentiation gives
$$
 (\partial_t+H)(r^2 L_1)+ D(r^2 L_0)=0.
$$
For a check, after using the matter equations the surviving terms in $(\partial_t+H)L_1$ are $(bB-F)J-H(VQ+UJ)-V DJ-U DQ-2UL_1/r-2VL_0/r$. In $DL_0$ the terms from $DU,DV$ and from the density gradients cancel the first four terms. Differentiating $r^2$ cancels the rest. This is an integrability identity, including the work of pressure and the flow of momentum.

The closed one-form is

```math
 \omega=-r^2 L_0\,dt+a r^2 L_1\,dz
       =\frac{r^2}{2b}(dK+2F\,dr).
```

The last equality uses the two derivatives of $K$ from (1). Since local data permit $dr\wedge dK\ne0$, the form on the right must be closed as a function of the independent variables $r,K$. For example the determinant is proportional to $UV(B+2Q)+(U^2+V^2)J$, which can be made nonzero for a nonzero radius gradient. Continue across degenerate points by smoothness. Thus locally there is a function $\mu$ with
$$
 \mu_K=r^2/(2b),\qquad \mu_r=2F\mu_K,\quad
 b_r-2F b_K+2b F_K=2b/r . \tag{2}
$$
The mass here is per coordinate cell. No assumption that energy is globally conserved in an expanding universe was used.

Changing the transverse coordinate normalization sends $r\mapsto c r,\ K\mapsto c^2K$ and $F,b\mapsto cF,cb$ with local stress unchanged. The scalar $X=K/r^2$ is the transverse spacetime sectional curvature of a flat symmetry orbit. Write $b=r h(X)$ and $F=r f(X)$. Then (2) reads $2h f'-2(X+f)h'=h$. Equivalently
$$
 \boxed{\mu=r^3 m(X),\qquad h=\frac{1}{2m'},\qquad
                 f=3hm-X,\qquad m'>0 .} \tag{3}
$$
To see the integration constant explicitly, set $m=(X+f)/(3h)$. Differentiating gives $m'=1/(2h)$. This also verifies the converse. An irrelevant additive constant in $\mu$ is suppressed. The freedom in $m$ is real.

## 4. The remaining tide

In the dust frame put $G=\ddot a/a$. This is a signed longitudinal relative acceleration, not Newton's constant. Taking one time derivative of $DU-HV-bJ$ and $DV-HU-F+b(B+Q)$, reducing with the constraints and using (2), leaves $`V(G_*-G)`$ and $`U(G_*-G)`$ respectively, where

```math
 \boxed{G_*=-f+2(X+f)f'-2h f' B
       -2h h'\left[(B+Q)Q-J^2\right].} \tag{4}
```

Thus $`G=G_*`$ wherever the radius gradient is nonzero, and elsewhere by continuation. The bracket is the determinant of the base stress in an orthonormal frame. For a check before applying (2), the first residual is
$$
 V[-G-F_r+2FF_K-2bF_K(B+Q)-(b_r-2Fb_K)Q
       +2bQ/r-2bb_K((B+Q)Q-J^2)]
 +UJ[2b/r-2bF_K-b_r+2Fb_K].
$$
The second residual follows by the same differentiation. The evolution system in [Evolution](Evolution.md) gives sufficiency and a numerical constraint test. An arbitrary mass law coupled to a tide chosen independently will generally fail.

## 5. One additional condition that selects the Einstein branch

Compare four local preparations at fixed transverse curvature $X$ and fixed dust density $B$. The two counterpropagating intensities can be set to $0$ or $P_+$ and $0$ or $P_-$. Other first derivatives may have to change to meet the constraints. Define the mixed finite difference
$$
 \Delta G=G(P_+,P_-)-G(P_+,0)-G(0,P_-)+G(0,0).
$$
Then exactly
$$
 \boxed{\Delta G=-8h(X)h'(X)P_+P_- .} \tag{5}
$$
This uses $(B+Q)Q-J^2=B(P_++P_-)+4P_+P_-$. It concerns the instantaneous tide at matched curvature. Later tidal histories can interact even when (5) vanishes.

**Extra postulate.** Require this mixed difference to vanish for independent test beams at every curvature in the branch. It follows from (5) and attractive coupling that $h'=0$. Conversely constant $h$ gives zero difference. Writing $h=\kappa/2$ with $\kappa>0$ leaves
$$
 m(X)=(X-\Lambda/3)/\kappa,\qquad
 f=(X-\Lambda)/2,\qquad G=X-\kappa B/2 .
$$
These are precisely the plane-symmetric Einstein equations with cosmological constant $\Lambda$ for the given matter. This can be checked directly against the curvature components in [Evolution](Evolution.md). The argument does not pick $\Lambda$ or $\kappa$.

For $m=X+\alpha X^2-\Lambda/3$ the mixed difference is $4\alpha P_+P_-/(1+2\alpha X)^3$. On its regular branch both record exchange and constraint propagation work. The constant $\alpha$ has dimensions of inverse curvature. At $X=0.0025$, $\alpha=50$, $P_+=P_-=0.005$ in the chosen units, the difference is $0.00256$ against zero at $\alpha=0$. These are prospective model values, not a measurement of departures from Einstein gravity.

The existence of an observer does **not** supply the extra postulate here. What has been reduced is the choice of a gravitational law in a restricted sector to a measurable property of intersecting streams. Boundary data or one null beam alone can miss the mixed response. To remove the postulate one would need an independently justified restriction, for example a consistency theorem for additional orientations or gravitational degrees of freedom beyond this sector.
